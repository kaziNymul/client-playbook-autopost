# How to post and schedule (Week 1)

Everything except the 7 cover images is already made.
Each `output/postN-.../` folder has:

- `01.png`: cover (placeholder until you add your Seedream image)
- `02.png`–`05.png`: the 4 prompt slides
- `06.png`: "Comment KEYWORD" slide
- `caption.txt`: English + Bengali caption with hashtags, ready to paste
- `prompts-for-dm.txt`: the full prompts, to send to people who comment

## Step 1: Instagram account ✅ DONE
Created **@client_playbook** (Creator account, category Education, bio and Seedream profile photo added; profile-level AI label off by choice).

Still to do in the mobile app:
- Add the link in bio (Website/Links can only be edited in the app) once your free prompt page exists.
- Add a phone number for account recovery and turn on two-factor authentication.

## Step 2: Make the 7 covers in Higgsfield → Seedream (free with Unlimited)
1. Open higgsfield.ai/ai/image?model=seedream_v5_lite (the browser window must be wide).
2. Set the aspect ratio to **3:4**, turn the **Unlimited** toggle on (the button changes from "Generate 1" to "Unlimited"), and generate. Post 1 cost 0 credits this way.
   - The Higgsfield MCP in VS Code can't use Unlimited. It only works in Claude chat, Claude Cowork and ChatGPT. Through MCP the same image costs 0.5–2.5 credits.
2. Paste the **mentor character prompt** from `week1-posts.md` and add each post's **scene add-on**.
3. Generate the first one. Then, for posts 2–7, add that image as the **reference image** so the face stays the same.
4. Do **not** ask Seedream to write the headline. The script adds the text.
5. Save the images into `carousel/covers/` as:
   `post1.png`, `post2.png` … `post7.png` (jpg/webp also work)

## Step 3: Generate the final slides (~1 min)
```bash
cd /mnt/f/rich/carousel
python3 make_carousels.py --handle @client_playbook
```
The cover slides now use your images with the headline on top.

## Step 4: Schedule all 7 posts (~15 min, once)
**Time:** 9:00 PM Bangladesh time (= 5:00 PM in UTC+2). Evening is when Bangladesh and West Bengal audiences are most active, and Friday is the weekend in Bangladesh.

| Post | Date | Folder | Comment keyword |
|---|---|---|---|
| 1 | Fri 4 Dec 2026 | post1-the-art-of-war | WAR |
| 2 | Sat 5 Dec | post2-how-to-win-friends-and-influence-people | REPLY |
| 3 | Sun 6 Dec | post3-never-split-the-difference | RATE |
| 4 | Mon 7 Dec | post4-100m-offers | OFFER |
| 5 | Tue 8 Dec | post5-building-a-storybrand | PROFILE |
| 6 | Wed 9 Dec | post6-the-richest-man-in-babylon | GOLD |
| 7 | Thu 10 Dec | post7-influence | TRUST |

**Option A: Instagram app (simplest, no Facebook needed)**
1. Tap **+ → Post**, tap the multi-select icon, and pick `01.png`→`06.png` **in order**.
2. Paste `caption.txt`.
3. Tap **More options / Advanced settings → Schedule this post**, then set the date and time from the table.
4. Repeat for all 7 posts. Check them under Profile → ☰ → **Scheduled content**.

**Option B: Meta Business Suite on PC (faster for bulk uploads)**
1. Connect Instagram to a Facebook Page (Instagram settings → Accounts Center).
2. Go to business.facebook.com → **Planner → Create post**, select Instagram, upload the 6 images and paste the caption.
3. Click **Schedule** and set the date and time.

## Step 5: Auto-DM the prompts (ManyChat, ~20 min, once)
1. Paste each `prompts-for-dm.txt` into its own public **Google Doc** or **Notion page** (view-only link).
2. Sign up at manychat.com and connect Instagram. The free plan works.
3. For each post, create the automation **"User comments on your post → keyword WAR"** with these actions:
   - Reply to the comment: "Sent! Check your DMs 📩"
   - Send a DM: "Here are your 4 prompts 👉 [doc link]. Follow @client_playbook for a new book playbook every day!"
4. Repeat for REPLY, RATE, OFFER, PROFILE, GOLD, TRUST.

Instagram DMs have a text limit, so send the doc link instead of pasting the full prompts.

## Daily (15 min)
- Within the first hour after each post goes live: reply to every comment.
- Write down saves, shares and follows for each post. After day 7, make more posts like your top 2.
