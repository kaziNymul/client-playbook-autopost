"""Publish the next due carousel from schedule.json to Instagram.

Runs in GitHub Actions. Needs env:
  IG_ACCESS_TOKEN  Instagram Login token (starts with IGAA) or a Meta system-user token
  IG_USER_ID       Instagram account ID; required for system-user tokens (graph.facebook.com)
  GITHUB_REPOSITORY, BRANCH (default main)  used to build public raw image URLs

Publishes at most one post per run, then marks it "published" in schedule.json.
"""
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

TOKEN = os.environ.get("IG_ACCESS_TOKEN", "").strip()
# Instagram Login tokens use graph.instagram.com; Facebook/system-user tokens use graph.facebook.com
GRAPH = "https://graph.instagram.com/v21.0" if TOKEN.startswith("IG") else "https://graph.facebook.com/v21.0"
ROOT = Path(__file__).resolve().parent.parent
SCHEDULE = ROOT / "schedule.json"


def api(method, path, **params):
    params["access_token"] = TOKEN
    r = requests.request(method, f"{GRAPH}/{path}", data=params if method == "POST" else None,
                         params=params if method == "GET" else None, timeout=60)
    if r.status_code >= 400:
        sys.exit(f"Instagram API error on {path}: {r.status_code} {r.text}")
    return r.json()


def wait_ready(container_id):
    for _ in range(30):
        status = api("GET", container_id, fields="status_code").get("status_code")
        if status == "FINISHED":
            return
        if status in ("ERROR", "EXPIRED"):
            sys.exit(f"Container {container_id} failed: {status}")
        time.sleep(5)
    sys.exit(f"Container {container_id} not ready in time")


def publish(post, user_id):
    folder = ROOT / post["folder"]
    repo = os.environ["GITHUB_REPOSITORY"]
    branch = os.environ.get("BRANCH", "main")
    base_url = f"https://raw.githubusercontent.com/{repo}/{branch}/{post['folder']}"
    images = sorted(p.name for p in folder.glob("[0-9][0-9].jpg"))
    if not 2 <= len(images) <= 10:
        sys.exit(f"{post['folder']}: need 2-10 JPG slides, found {len(images)}")

    children = []
    for name in images:
        c = api("POST", f"{user_id}/media", image_url=f"{base_url}/{name}", is_carousel_item="true")
        children.append(c["id"])
    for cid in children:
        wait_ready(cid)

    caption = (folder / "caption.txt").read_text(encoding="utf-8").strip()
    carousel = api("POST", f"{user_id}/media", media_type="CAROUSEL",
                   children=",".join(children), caption=caption)
    wait_ready(carousel["id"])
    if os.environ.get("DRY_RUN") == "true":
        print(f"DRY RUN OK: carousel container {carousel['id']} with {len(children)} slides is ready (not published)")
        return None
    return api("POST", f"{user_id}/media_publish", creation_id=carousel["id"])["id"]


def soft_get(path, **params):
    params["access_token"] = TOKEN
    try:
        r = requests.get(f"{GRAPH}/{path}", params=params, timeout=60)
        return r.json() if r.ok else {}
    except requests.RequestException:
        return {}


def discover_ig_ids():
    """Find Instagram account IDs reachable with this token (pages or business portfolios)."""
    ids = {}
    for p in soft_get("me/accounts", fields="instagram_business_account{id,username}").get("data", []):
        if p.get("instagram_business_account"):
            ids[p["instagram_business_account"]["id"]] = p["instagram_business_account"].get("username")
    for b in soft_get("me/businesses", fields="id,name").get("data", []):
        for edge in ("owned_instagram_accounts", "instagram_accounts", "client_instagram_assets"):
            for a in soft_get(f"{b['id']}/{edge}", fields="id,username").get("data", []):
                ids[a["id"]] = a.get("username")
    for s in soft_get("debug_token", input_token=TOKEN).get("data", {}).get("granular_scopes", []):
        if s.get("scope", "").startswith("instagram"):
            for t in s.get("target_ids", []):
                ids.setdefault(t, None)
    print(f"Discovered Instagram accounts: {ids or 'none'}")
    return list(ids)


def whoami():
    """Return (ig_user_id, username) for the account the token publishes to."""
    if not TOKEN:
        sys.exit("IG_ACCESS_TOKEN secret is missing.")
    if "graph.instagram.com" in GRAPH:
        me = api("GET", "me", fields="user_id,username")
        return me["user_id"], me["username"]
    ig_id = os.environ.get("IG_USER_ID", "").strip()
    if not ig_id:
        found = discover_ig_ids()
        if len(found) != 1:
            sys.exit(f"Set the IG_USER_ID secret. Instagram account IDs visible to this token: {found or 'none'}")
        ig_id = found[0]
        print(f"Using Instagram account ID {ig_id} from the token")
    me = api("GET", ig_id, fields="username")
    return ig_id, me["username"]


def main():
    data = json.loads(SCHEDULE.read_text(encoding="utf-8"))
    now = datetime.now(timezone.utc)
    user_id, username = whoami()
    print(f"Token OK for @{username}")
    pending = [p for p in data["posts"] if p["status"] == "pending"]
    if not pending:
        sys.exit("No pending posts left in schedule.json. Add new posts.")
    if os.environ.get("DRY_RUN") == "true":
        publish(pending[0], user_id)
        return
    due = [p for p in pending if datetime.fromisoformat(p["publish_at"].replace("Z", "+00:00")) <= now]
    if not due:
        print(f"Nothing due. Next: {pending[0]['folder']} at {pending[0]['publish_at']}")
        return

    post = due[0]
    media_id = publish(post, user_id)
    post.update(status="published", media_id=media_id, published_at=now.isoformat(timespec="seconds"))
    SCHEDULE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Published {post['folder']} as media {media_id}")
    if len(pending) <= 3:
        print(f"::warning::Only {len(pending) - 1} posts left in the schedule. Add more.")


if __name__ == "__main__":
    main()
