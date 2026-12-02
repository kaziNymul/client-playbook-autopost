# Automatic posting

A GitHub Actions job ([publish.yml](.github/workflows/publish.yml)) runs every day at **15:00 UTC (9 PM Bangladesh)**. It publishes the next due post from [schedule.json](schedule.json) through the Instagram API, then marks that post `published`. It works even when your PC is off.

## One-time setup (about 15 min)

### 1. Create the Meta app and get a token
1. Go to **developers.facebook.com** and click **My Apps → Create app**. Choose **"Manage messaging & content on Instagram"** and connect a business portfolio.
2. Go to **Use cases → Customize → API setup with Unified login → Create new configuration**. Pick a **System-user access token** (never expires), select the Instagram account `client_playbook`, and keep the `instagram_basic` and `instagram_content_publish` permissions.
3. Generate the token and note the **Instagram account ID**.

### 2. Save the secrets in GitHub (don't paste them in chat)
Open https://github.com/kaziNymul/client-playbook-autopost/settings/secrets/actions and add:
- `IG_ACCESS_TOKEN`: the token
- `IG_USER_ID`: the Instagram account ID. If you don't know it, run the workflow once and the error message lists the accounts it can see.

### 3. Token renewal
System-user tokens never expire, so there's nothing to do. Only if you use an Instagram-login token (starts with `IGAA`) instead: add a `GH_PAT` secret (a fine-grained token with Secrets read/write for this repo) so the token refreshes every Sunday.

### 4. Test
Go to **Actions → Publish Instagram carousel → Run workflow**. The log should say `Token OK for @client_playbook`. It only publishes a post if one is due.

## Adding more posts
1. Add a post to `week1-posts.md` (or a new file) and put its cover in `carousel/covers/postN.png`.
2. Run `python3 carousel/make_carousels.py --handle @client_playbook`.
3. Add an entry to `schedule.json`, then commit and push.

The workflow shows a warning when 2 or fewer posts are left in the schedule.

## Limits
- Posts made through the API can't set Instagram's **AI label**. Add it in the app afterwards if you want it: post → ••• → Edit → AI info.
- GitHub cron runs can start 5–30 minutes late.
- Covers: Seedream **Unlimited** only works on the Higgsfield website, so covers are made in batches there (free), not inside the job.
