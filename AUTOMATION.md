# Automatic posting

A GitHub Actions job ([publish.yml](.github/workflows/publish.yml)) runs every day at **15:00 UTC (9 PM Bangladesh)**. It publishes the next due post from [schedule.json](schedule.json) through the Instagram API, then marks that post `published`. It works even when your PC is off.

## One-time setup (about 15 min)

### 1. Create the Meta app and get a token
1. Go to **developers.facebook.com**, log in with Facebook, and click **My Apps → Create app**.
2. Choose the use case **"Manage messaging & content on Instagram"** and finish creating the app.
3. In the app, open **Instagram → API setup with Instagram login**.
4. Under **App roles → Roles → Instagram Testers**, add `client_playbook`. Then, in the Instagram app, go to **Settings → Apps and websites → Tester invites** and accept the invite.
5. Back in **API setup**, click **Add account**, log in as `client_playbook`, and allow the content publishing permission.
6. Click **Generate token** and copy it. It's a long-lived token that lasts 60 days.

### 2. Save the token in GitHub (don't paste it in chat)
Open https://github.com/kaziNymul/client-playbook-autopost/settings/secrets/actions, click **New repository secret**, and name it `IG_ACCESS_TOKEN`.

### 3. Optional: keep the token alive automatically
Create a fine-grained personal access token at github.com/settings/tokens for **only this repo**, with **Secrets: Read and write**. Save it as the secret `GH_PAT`. The workflow then refreshes the Instagram token every Sunday. Without it, you'll need to replace the token every 60 days.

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
