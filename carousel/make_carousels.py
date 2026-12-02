"""Render Instagram carousels (1080x1350) from week1-posts.md.

Usage:
    python3 make_carousels.py [--handle @yourhandle] [--posts ../week1-posts.md]

Put Seedream/Higgsfield cover images in ./covers/ named post1.png, post2.jpg, ...
Output goes to ./output/postN-slug/ (01.png = cover, 02-05 = prompts, 06 = CTA)
and ./output/postN-slug/caption.txt.
"""
import argparse
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1350
HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"

BG = (18, 18, 18)
WINDOW = (28, 28, 28)
WINDOW_BORDER = (48, 48, 48)
GOLD = (222, 178, 74)
CREAM = (243, 233, 210)
TEXT = (222, 222, 222)
MUTED = (140, 140, 140)

HASHTAGS = ("#freelancing #fiverr #upwork #freelancerbangladesh #claudeai "
            "#aiprompts #freelancertips #ফ্রিল্যান্সিং")


def font(name, size, weight=None):
    f = ImageFont.truetype(str(FONTS / name), size)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight] if "Inter" not in name else [14, weight])
        except Exception:
            pass
    return f


# ---------- parsing ----------

def slugify(s):
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.lower()).strip("-")
    return re.sub(r"-+", "-", s)


def parse_posts(md_path):
    text = Path(md_path).read_text(encoding="utf-8")
    chunks = re.split(r"^## POST (\d+): (.+)$", text, flags=re.M)
    posts = []
    for i in range(1, len(chunks), 3):
        num, title, body = int(chunks[i]), chunks[i + 1].strip(), chunks[i + 2]
        body = re.split(r"^## (?!POST)", body, flags=re.M)[0]
        keyword = re.search(r"\*\*Keyword:\*\*\s*`([^`]+)`", body).group(1)
        cover = re.search(r"### Cover text\s*\n\s*(.+)", body).group(1).strip().strip("*").strip()
        prompts = re.findall(r"### Prompt (\d) of 4: (.+?)\n```\n(.*?)```", body, flags=re.S)
        caption = re.search(r"### Caption\s*\n(.*?)(?:\n---|\Z)", body, flags=re.S).group(1)
        posts.append({
            "num": num,
            "title": title,
            "slug": slugify(title),
            "keyword": keyword,
            "cover": cover,
            "prompts": [(int(n), t.strip(), p.strip("\n")) for n, t, p in prompts],
            "caption": clean_caption(caption),
        })
    return posts


def clean_caption(raw):
    raw = raw.replace("**EN:**\n", "").replace("**BN:**\n", "")
    raw = raw.replace("**", "")
    return re.sub(r"\n{3,}", "\n\n", raw).strip() + "\n\n" + HASHTAGS + "\n"


# ---------- drawing helpers ----------

def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def corner_stripes(img):
    d = ImageDraw.Draw(img)
    for k in range(3):
        off = 40 + k * 34
        d.polygon([(W - off, 0), (W - off + 18, 0), (W, off - 18), (W, off)], fill=GOLD)


def page_dots(img, active, total=6):
    d = ImageDraw.Draw(img)
    r, gap = 7, 26
    x0 = W // 2 - (total - 1) * gap // 2
    for i in range(total):
        c = (235, 235, 235) if i == active else (95, 95, 95)
        d.ellipse([x0 + i * gap - r, H - 40 - r, x0 + i * gap + r, H - 40 + r], fill=c)


def handle_tag(img, handle, y=H - 82):
    d = ImageDraw.Draw(img)
    f = font("Inter.ttf", 24, 600)
    d.text((W // 2, y), handle, font=f, fill=MUTED, anchor="mm")


def wrap_words(draw, words, f, max_w):
    lines, cur = [], []
    for w in words:
        trial = cur + [w]
        if cur and text_w(draw, " ".join(x[0] for x in trial), f) > max_w:
            lines.append(cur)
            cur = [w]
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


# ---------- cover ----------

def color_cover_words(cover):
    """White for 'BREAKING: CLAUDE CAN NOW' and '(FOR FREE).', gold for the promise + book."""
    words = cover.replace("(FOR FREE)", "(FOR\u00a0FREE)").split(" ")
    colored, state = [], "white"
    for idx, w in enumerate(words):
        if w.startswith("(FOR"):
            state = "white"
        colored.append((w, (255, 255, 255) if state == "white" else GOLD))
        if idx > 0 and words[idx - 1] == "CAN" and w == "NOW":
            state = "gold"
    return colored


def find_cover_image(num):
    for ext in ("png", "jpg", "jpeg", "webp"):
        p = HERE / "covers" / f"post{num}.{ext}"
        if p.exists():
            return p
    return None


def fit_cover(path):
    im = Image.open(path).convert("RGB")
    scale = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    left, top = (im.width - W) // 2, max(0, int((im.height - H) * 0.1))
    return im.crop((left, top, left + W, top + H))


def placeholder_cover():
    img = Image.new("RGB", (W, H), (12, 8, 8))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse([W - 360, 200, W + 200, 900], fill=(140, 20, 20))
    g.ellipse([60, 60, 300, 300], outline=(255, 120, 30), width=14)
    glow = glow.filter(ImageFilter.GaussianBlur(60))
    img = Image.blend(img, glow, 0.8)
    d = ImageDraw.Draw(img)
    d.ellipse([90, 90, 270, 270], outline=(255, 140, 50), width=8)
    d.text((W // 2, 420), "PLACEHOLDER: add covers/postN.png", font=font("Inter.ttf", 30, 600),
           fill=(120, 120, 120), anchor="mm")
    return img


def render_cover(post, handle):
    src = find_cover_image(post["num"])
    img = fit_cover(src) if src else placeholder_cover()

    shade = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(shade)
    start = int(H * 0.42)
    for y in range(start, H):
        sd.line([(0, y), (W, y)], fill=int(252 * ((y - start) / (H - start)) ** 0.6))
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, shade)

    d = ImageDraw.Draw(img)
    words = color_cover_words(post["cover"])
    max_w, max_h, bottom = W - 90, int(H * 0.40), H - 95
    for size in range(78, 34, -2):
        f = font("Anton-Regular.ttf", size)
        lines = wrap_words(d, words, f, max_w)
        lh = int(size * 1.18)
        if lh * len(lines) <= max_h:
            break
    y = bottom - lh * len(lines)
    space = text_w(d, " ", f)
    for line in lines:
        lw = text_w(d, " ".join(w for w, _ in line), f)
        x = (W - lw) / 2
        for w, c in line:
            d.text((x + 2, y + 3), w, font=f, fill=(0, 0, 0))
            d.text((x, y), w, font=f, fill=c)
            x += text_w(d, w, f) + space
        y += lh

    # swipe hint
    cx, cy = W - 46, H // 2
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(235, 235, 235))
    d.line([(cx - 6, cy - 12), (cx + 6, cy), (cx - 6, cy + 12)], fill=(40, 40, 40), width=5)
    handle_tag(img, handle, y=H - 52)
    return img, bool(src)


# ---------- prompt slide ----------

TOKEN_RE = re.compile(r"(\[[^\]]+\])")


def layout_prompt(draw, body, f, max_w):
    """Return list of (segments, indent_px, is_gap); segments = [(text, color)]."""
    out = []
    cw = text_w(draw, "M", f)
    for raw in body.split("\n"):
        if not raw.strip():
            out.append(([], 0, True))
            continue
        if raw.startswith("#"):
            out.append(([(raw, GOLD)], 0, False))
            continue
        indent_str = "• " if raw.startswith("•") else ""
        hang = int(cw * len(indent_str))
        parts = [p for p in TOKEN_RE.split(raw) if p]
        words = []
        for p in parts:
            color = GOLD if TOKEN_RE.fullmatch(p) else TEXT
            if p[0].isspace() and words:
                words[-1] = (words[-1][0] + " ", words[-1][1])
            for w in re.findall(r"\S+\s*", p):
                words.append((w, color))
        line, line_w, first = [], 0, True
        for w, c in words:
            ww = text_w(draw, w, f)
            limit = max_w - (0 if first else hang)
            if line and line_w + text_w(draw, w.rstrip(), f) > limit:
                out.append((line, 0 if first else hang, False))
                line, line_w, first = [], 0, False
            line.append((w, c))
            line_w += ww
        if line:
            out.append((line, 0 if first else hang, False))
    return out


def render_prompt(post, n, title, body, handle):
    img = Image.new("RGB", (W, H), BG)
    corner_stripes(img)
    d = ImageDraw.Draw(img)

    label = f"PROMPT {n} OF 4"
    fl = font("JetBrainsMono.ttf", 26, 700)
    x = 70
    for ch in label:
        d.text((x, 70), ch, font=fl, fill=GOLD)
        x += text_w(d, ch, fl) + 4

    ft = font("PlayfairDisplay.ttf", 66, 700)
    tlines = wrap_words(d, [(w, CREAM) for w in title.split()], ft, W - 160)
    y = 118
    for line in tlines[:2]:
        d.text((70, y), " ".join(w for w, _ in line), font=ft, fill=CREAM)
        y += 80

    top, left, right, bottom = y + 30, 50, W - 50, H - 80
    d.rounded_rectangle([left, top, right, bottom], radius=18, fill=WINDOW, outline=WINDOW_BORDER, width=2)
    d.line([(left, top + 64), (right, top + 64)], fill=WINDOW_BORDER, width=2)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        cx = left + 36 + i * 30
        d.ellipse([cx - 9, top + 23, cx + 9, top + 41], fill=c)
    fb = font("Inter.ttf", 22, 500)
    bw = text_w(d, "Copy prompt", fb) + 36
    fm = font("JetBrainsMono.ttf", 22, 400)
    fname = f"{post['slug']}/0{n}-{slugify(title)}.md"
    max_fw = (right - 24 - bw - 20) - (left + 140)
    base = fname[:-3]
    while text_w(d, fname, fm) > max_fw:
        base = base[:-1]
        fname = base + "….md"
    d.text((left + 140, top + 32), fname, font=fm, fill=MUTED, anchor="lm")
    d.rounded_rectangle([right - 24 - bw, top + 14, right - 24, top + 50], radius=18, outline=GOLD, width=2)
    d.text((right - 24 - bw / 2, top + 32), "Copy prompt", font=fb, fill=GOLD, anchor="mm")

    pad = 34
    box_w = right - left - 2 * pad
    box_h = bottom - (top + 64) - 2 * pad + 10
    for size in range(24, 13, -1):
        f = font("JetBrainsMono.ttf", size, 400)
        fbold = font("JetBrainsMono.ttf", size, 700)
        lines = layout_prompt(d, body, f, box_w)
        lh = int(size * 1.45)
        total = sum(lh // 2 if gap else lh for _, _, gap in lines)
        if total <= box_h:
            break
    y = top + 64 + pad
    for segs, indent, gap in lines:
        if gap:
            y += lh // 2
            continue
        x = left + pad + indent
        for s, c in segs:
            ff = fbold if c == GOLD and s.startswith("#") else f
            d.text((x, y), s, font=ff, fill=c)
            x += text_w(d, s, ff)
        y += lh

    page_dots(img, n)
    return img


# ---------- CTA ----------

def render_cta(post, handle):
    img = Image.new("RGB", (W, H), BG)
    corner_stripes(img)
    d = ImageDraw.Draw(img)
    fh = font("PlayfairDisplay.ttf", 76, 700)
    y = 300
    for line in ["Want all 4 prompts", "as a ready-to-copy", "file?"]:
        d.text((W // 2, y), line, font=fh, fill=CREAM, anchor="mm")
        y += 96

    y += 70
    fk = font("Anton-Regular.ttf", 120)
    kw = post["keyword"]
    label = font("Inter.ttf", 40, 600)
    d.text((W // 2, y), "Comment", font=label, fill=TEXT, anchor="mm")
    y += 120
    bw = text_w(d, kw, fk) + 110
    d.rounded_rectangle([W // 2 - bw / 2, y - 85, W // 2 + bw / 2, y + 85], radius=28, outline=GOLD, width=5)
    d.text((W // 2, y), kw, font=fk, fill=GOLD, anchor="mm")
    y += 150
    d.text((W // 2, y), "and I'll DM it to you instantly.", font=label, fill=TEXT, anchor="mm")

    y += 150
    fs = font("Inter.ttf", 32, 500)
    d.text((W // 2, y), "SAVE this post  ·  SHARE it with a freelancer friend", font=fs, fill=MUTED, anchor="mm")
    y += 60
    d.text((W // 2, y), f"Follow {handle} for a new book playbook every day", font=fs, fill=MUTED, anchor="mm")
    page_dots(img, 5)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--handle", default="@client_playbook")
    ap.add_argument("--posts", default=str(HERE.parent / "week1-posts.md"))
    args = ap.parse_args()

    (HERE / "covers").mkdir(exist_ok=True)
    posts = parse_posts(args.posts)
    for post in posts:
        out = HERE / "output" / f"post{post['num']}-{post['slug']}"
        out.mkdir(parents=True, exist_ok=True)
        cover, has_img = render_cover(post, args.handle)
        slides = [cover] + [render_prompt(post, n, t, b, args.handle) for n, t, b in post["prompts"]]
        slides.append(render_cta(post, args.handle))
        for i, img in enumerate(slides, 1):
            img.save(out / f"{i:02d}.png")
            # The Instagram publishing API only accepts JPEG
            img.convert("RGB").save(out / f"{i:02d}.jpg", quality=93)
        (out / "caption.txt").write_text(post["caption"], encoding="utf-8")
        prompts_txt = f"{post['title']}: 4 AI prompts for freelancers\n" \
                      f"Run them in order in Claude or ChatGPT. Paste each output into the next prompt.\n\n"
        prompts_txt += "\n\n".join(f"===== PROMPT {n} OF 4: {t} =====\n\n{b}" for n, t, b in post["prompts"])
        (out / "prompts-for-dm.txt").write_text(prompts_txt + "\n", encoding="utf-8")
        warn = "" if has_img else "  (placeholder cover: add covers/post%d.png and re-run)" % post["num"]
        print(f"post{post['num']} {post['title']}: {len(post['prompts'])} prompts, "
              f"caption {len(post['caption'])} chars{warn}")


if __name__ == "__main__":
    main()
