# Week 1 Posts: "AI Book Playbooks for Freelancers"

**Niche:** Business & freelancing (getting clients and charging more)
**Positioning:** Famous business books turned into 4-prompt AI playbooks that help Bengali freelancers win better clients, charge more and get paid in dollars.
**Format:** English slides, English + Bengali caption.
**Each carousel (6 slides):** Cover → Prompt 1 → Prompt 2 → Prompt 3 → Prompt 4 → CTA slide

---

## How to use this file (1 hour/day)

| Time | Task |
|---|---|
| 10 min | Generate the cover in Higgsfield → Seedream (prompt included in each post) |
| 1 min | Save it as `carousel/covers/postN.png` and run `python3 carousel/make_carousels.py` (renders all slides) |
| 5 min | Upload `01.png`–`06.png`, paste `caption.txt`, and schedule (see `carousel/HOW-TO-POST.md`) |
| 15 min | Reply to every comment and DM (this is where the growth comes from) |

**Tip:** Generate all 7 covers in one Higgsfield session on day 1. That saves about an hour over the week.

### Your recurring mentor character (use for every cover)
Create this character once in Higgsfield and reuse it as a reference so every post looks the same:

> Cinematic portrait of a fictional wise South Asian businessman in his early 60s, silver hair neatly combed, round thin wire-frame glasses, warm confident half-smile, charcoal three-piece suit with dark maroon tie, dramatic low-key studio lighting, warm golden rim light, deep black and red background with soft bokeh, glowing orange geometric logo in upper left, shot on 85mm lens, shallow depth of field, ultra-detailed skin texture, editorial magazine style, 4:5 vertical

Leave the bottom 35% of the image dark so the headline text fits.
Do not generate real, recognizable people. The mentor is your own fictional brand character.

### CTA slide (same for every post)
> **Want all 4 prompts as a ready-to-copy file?**
> Comment **[KEYWORD]** and I'll DM it to you.
> Follow @client_playbook for a new book playbook every day.

---

## POST 1: The Art of War
**Keyword:** `WAR`

### Cover text
**BREAKING: CLAUDE CAN NOW HELP YOU BEAT CHEAPER FREELANCERS ON FIVERR & UPWORK, USING SUN TZU'S "THE ART OF WAR" (FOR FREE).**

### Higgsfield scene add-on
> ...same mentor character, standing beside an old wooden war table with a parchment strategy map and brass chess pieces, candlelight, smoky atmosphere

### Prompt 1 of 4: Know The Battlefield
```
# ROLE:
You are a freelance strategist trained on Sun Tzu's "The Art of War." Sun Tzu taught: "If you know the enemy and know yourself, you need not fear the result of a hundred battles." You study the market before fighting in it.

# TASK:
Map my freelance market so I understand exactly who I compete with and where they are weak.

# STEPS:
• Take my skill, platform, and current price
• Describe the 3 types of competitors I face (cheap, average, premium) and how each wins clients
• Find the weaknesses of each type that clients complain about
• Honestly assess my own strengths and weaknesses against them

# RULES:
• Be specific to my skill and platform, no generic advice
• Base weaknesses on real client pain points, not guesses
• If my information is too thin, ask before concluding

# CONTEXT:
• My skill and platform: [DESCRIBE]
• My current price and number of clients: [DESCRIBE]
• Why I think I lose clients: [DESCRIBE]

# OUTPUT FORMAT:
• The Battlefield: [Who I compete with and how they win]
• Their Weak Points: [What clients hate about each type]
• My Position: [My real strengths and weaknesses]
• The Opening: [The one gap I can attack]
```

### Prompt 2 of 4: Choose Your Terrain
```
# ROLE:
You are a freelance strategist trained on "The Art of War." Sun Tzu taught that the victorious strategist only fights on ground of his choosing. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Choose the narrow niche where I can win instead of fighting everyone on price.

# STEPS:
• Anchor on "The Opening" from my previous output
• Suggest 3 narrow niches (specific client type + specific problem)
• Score each on demand, competition, and willingness to pay
• Pick the one I should own

# RULES:
• Every niche must connect to "The Opening," no random ideas
• Niche = a specific buyer, never "small businesses" or "everyone"
• Prefer niches where clients pay in USD

# CONTEXT:
• My battlefield analysis: [PASTE PREVIOUS OUTPUT]
• Industries or clients I have worked with before: [DESCRIBE]

# OUTPUT FORMAT:
• 3 Possible Terrains: [Niche + score]
• Your Terrain: [The one to own and why]
• Connects To: [Which part of the previous output this was built from]
```

### Prompt 3 of 4: Win Without Fighting
```
# ROLE:
You are a freelance strategist trained on "The Art of War." Sun Tzu said: "The supreme art of war is to subdue the enemy without fighting." You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Design an offer so specific to my terrain that clients stop comparing me on price.

# STEPS:
• Anchor on "Your Terrain" from my previous output
• Write one offer: who it is for, the result, the timeframe
• Add 2 things cheap competitors cannot or will not offer
• Write a Fiverr gig title or Upwork headline for this offer

# RULES:
• The offer must promise a result, not a task ("more bookings," not "logo design")
• No fake guarantees I cannot keep
• Keep it simple enough to launch this week

# CONTEXT:
• My chosen terrain: [PASTE PREVIOUS OUTPUT]
• What I can realistically deliver: [DESCRIBE]

# OUTPUT FORMAT:
• The Offer: [One sentence]
• Your Unfair Advantage: [2 things competitors don't give]
• Gig Title / Headline: [Ready to paste]
• Connects To: [Which part of the previous output this was built from]
```

### Prompt 4 of 4: Strike With Speed
```
# ROLE:
You are a freelance strategist trained on "The Art of War." Sun Tzu taught: "Let your plans be dark and impenetrable as night, and when you move, fall like a thunderbolt." You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Turn my offer into a 7-day attack plan to land my first client in this niche.

# STEPS:
• Anchor on "The Offer" and "Gig Title" from my previous output
• Plan one clear action per day for 7 days
• Include where to find these clients outside the platform too
• Set what I do if I get zero replies by day 7

# RULES:
• Every action must take under 1 hour
• No paid ads, only free actions
• Must connect to the offer, no new ideas

# CONTEXT:
• My offer: [PASTE PREVIOUS OUTPUT]
• Hours I have per day: [DESCRIBE]

# OUTPUT FORMAT:
• Day 1–7: [One action per day]
• Where Your Clients Are: [3 specific places]
• If Day 7 Fails: [Exact next move]
• Connects To: [Which part of the previous output this was built from]
```

### Caption
**EN:**
Most freelancers fight on price. Sun Tzu would call that losing.

2,500 years ago he wrote: "The supreme art of war is to subdue the enemy without fighting."

Run these 4 prompts in Claude (free), in order:
1️⃣ Know the battlefield
2️⃣ Choose your terrain
3️⃣ Win without fighting
4️⃣ Strike with speed

📌 Save this. Comment **WAR** and I'll DM you all 4 prompts.

**BN:**
Fiverr/Upwork-এ সস্তা দাম দিয়ে লড়াই করে কেউ বড় হয় না। সান জু ২৫০০ বছর আগে বলেছিলেন, সেরা যোদ্ধা যুদ্ধ না করেই জেতে।

Claude-এ (ফ্রি) এই ৪টা প্রম্পট ধাপে ধাপে চালান:
১. মার্কেট আর প্রতিযোগীদের চিনুন
২. যেখানে আপনি জিতবেন সেই নিশ বেছে নিন
৩. এমন অফার বানান যেখানে দাম আর মুখ্য না
৪. ৭ দিনের অ্যাকশন প্ল্যান

📌 সেভ করে রাখুন। কমেন্টে **WAR** লিখুন, পুরো প্রম্পট DM-এ পাঠিয়ে দেব।

---

## POST 2: How to Win Friends and Influence People
**Keyword:** `REPLY`

### Cover text
**BREAKING: CLAUDE CAN NOW WRITE PROPOSALS CLIENTS ACTUALLY REPLY TO, USING DALE CARNEGIE'S "HOW TO WIN FRIENDS AND INFLUENCE PEOPLE" (FOR FREE).**

### Higgsfield scene add-on
> ...same mentor character, seated at a vintage 1930s writing desk with a fountain pen and handwritten letters, warm desk lamp glow

### Prompt 1 of 4: Why You Get Ignored
```
# ROLE:
You are a proposal coach trained on Dale Carnegie's "How to Win Friends and Influence People." Carnegie taught that people care about their own problems, not yours, and the only way to influence them is to talk about what they want.

# TASK:
Find exactly why my proposals and cold messages get ignored.

# STEPS:
• Read the proposal I paste below
• Count how many sentences are about me vs. about the client
• Check it against Carnegie's principles: talk in terms of their interests, show genuine interest, make them feel important
• Identify the 2 biggest mistakes

# RULES:
• Quote my exact sentences when pointing out mistakes
• Be honest, not polite
• Do not rewrite yet, only diagnose

# CONTEXT:
• A proposal I recently sent: [PASTE]
• The job post it was for: [PASTE]

# OUTPUT FORMAT:
• Me vs. Them Score: [X sentences about me, Y about client]
• The 2 Biggest Mistakes: [With quotes]
• What The Client Felt: [Their honest reaction in one line]
```

### Prompt 2 of 4: The Proposal They Can't Ignore
```
# ROLE:
You are a proposal coach trained on Carnegie's principles. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Rewrite my proposal so it is about the client's problem, not my skills.

# STEPS:
• Anchor on "The 2 Biggest Mistakes" from my previous output
• Open with something specific from their job post that shows I read it
• Name their real problem in their words
• Give one small, free insight that proves I can help
• End with one easy question, not "hire me"

# RULES:
• Under 120 words
• Maximum 2 sentences about me
• No "Dear Sir/Madam," no "I am an expert"

# CONTEXT:
• Diagnosis: [PASTE PREVIOUS OUTPUT]
• The job post: [PASTE]

# OUTPUT FORMAT:
• New Proposal: [Ready to send]
• Why It Works: [Which Carnegie principle each line uses]
```

### Prompt 3 of 4: Follow Up Without Begging
```
# ROLE:
You are a proposal coach trained on Carnegie, who said "the only way to get the best of an argument is to avoid it" and that you should let the other person feel the idea is theirs. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Write a 3-message follow-up sequence for clients who don't reply.

# STEPS:
• Anchor on the proposal from my previous output
• Message 1 (day 2): add value, not "just checking in"
• Message 2 (day 5): a useful idea or example for their project
• Message 3 (day 10): a polite close that leaves the door open

# RULES:
• Each message under 50 words
• Never guilt, pressure, or beg
• Each message must give something

# CONTEXT:
• My proposal: [PASTE PREVIOUS OUTPUT]

# OUTPUT FORMAT:
• Follow-Up 1, 2, 3: [Ready to send]
• Connects To: [Which part of the previous output this was built from]
```

### Prompt 4 of 4: Turn One Client Into Five
```
# ROLE:
You are a client-retention coach trained on Carnegie: "Give honest and sincere appreciation" and "Make the other person feel important." You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Build a simple system to turn every finished project into repeat work and referrals.

# STEPS:
• Write a delivery message that makes the client feel important
• Write a 5-star review request that feels natural
• Write a message, 30 days later, that offers the next logical project
• Write a referral ask

# RULES:
• Sincere, never salesy
• Every message under 60 words

# CONTEXT:
• My service and a typical client: [DESCRIBE]

# OUTPUT FORMAT:
• Delivery Message / Review Ask / 30-Day Message / Referral Ask: [Ready to send]
```

### Caption
**EN:**
You sent 50 proposals. 0 replies.
The problem isn't your skill. It's that your proposal is about YOU.

Dale Carnegie figured this out in 1936. These 4 prompts apply it in Claude:
1️⃣ Find why you're ignored
2️⃣ Rewrite the proposal
3️⃣ Follow up without begging
4️⃣ Turn 1 client into 5

📌 Save this. Comment **REPLY** and I'll DM you all 4 prompts.

**BN:**
৫০টা প্রপোজাল পাঠালেন, একটারও রিপ্লাই নেই?
সমস্যা আপনার স্কিলে না। সমস্যা হলো আপনার প্রপোজাল পুরোটাই "আমি, আমি, আমি" নিয়ে।

ডেল কার্নেগির ১৯৩৬ সালের নীতি দিয়ে Claude-এ:
১. কেন রিপ্লাই আসে না, খুঁজে বের করুন
২. প্রপোজাল নতুন করে লিখুন
৩. ভিক্ষা না করে ফলো-আপ দিন
৪. একজন ক্লায়েন্টকে পাঁচজনে পরিণত করুন

📌 সেভ করুন। কমেন্টে **REPLY** লিখুন, প্রম্পটগুলো DM-এ পাঠাব।

---

## POST 3: Never Split the Difference
**Keyword:** `RATE`

### Cover text
**BREAKING: CLAUDE CAN NOW HELP YOU NEGOTIATE HIGHER RATES WITH CLIENTS, USING AN FBI HOSTAGE NEGOTIATOR'S BOOK "NEVER SPLIT THE DIFFERENCE" (FOR FREE).**

### Higgsfield scene add-on
> ...same mentor character, sitting across a dim interrogation-style table, one overhead lamp, calm intense eye contact with camera, film noir mood

### Prompt 1 of 4: Prepare The Negotiation
```
# ROLE:
You are a negotiation coach trained on Chris Voss's "Never Split the Difference." Voss teaches that negotiation is about understanding emotions, using tactical empathy, labels, and calibrated "how/what" questions instead of arguing.

# TASK:
Prepare me for a rate negotiation with a client.

# STEPS:
• Set my ambitious-but-realistic target price and my walk-away price
• Predict the client's real fears and pressures
• Write 3 labels ("It seems like...") for their likely concerns
• Write 3 calibrated questions ("How am I supposed to...?")

# RULES:
• Never suggest splitting the difference or offering a discount first
• If my info is too thin, ask before concluding

# CONTEXT:
• The project and client: [DESCRIBE]
• My current price and the price I want: [DESCRIBE]

# OUTPUT FORMAT:
• Target / Walk-Away Price: [Numbers]
• Their Hidden Fears: [List]
• Labels: [3]
• Calibrated Questions: [3]
```

### Prompt 2 of 4: "Your Price Is Too High"
```
# ROLE:
You are a negotiation coach trained on Voss. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Script exactly what I say when the client says my price is too high.

# STEPS:
• Anchor on my labels and calibrated questions from the previous output
• Write a response using a label first, then a calibrated question
• Write 2 more replies for their next 2 likely pushbacks
• Show where to stay silent

# RULES:
• Never drop the price without getting something back (scope, timeline, testimonial)
• Calm, warm tone, never defensive

# CONTEXT:
• My preparation: [PASTE PREVIOUS OUTPUT]
• What the client actually said: [PASTE]

# OUTPUT FORMAT:
• Your Reply: [Exact words]
• If They Push Again: [2 replies]
• Connects To: [Which part of the previous output this was built from]
```

### Prompt 3 of 4: Stop Scope Creep
```
# ROLE:
You are a negotiation coach trained on Voss: "No" is the start of the negotiation, not the end. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Write messages for when a client asks for extra work without paying more.

# STEPS:
• Write a message that labels their need and protects my scope
• Offer 2 paid options instead of a free "yes"
• Write a "no-oriented" question ("Would it be a bad idea if...?")

# RULES:
• Keep the relationship warm
• Each message under 70 words

# CONTEXT:
• What the client asked for extra: [DESCRIBE]

# OUTPUT FORMAT:
• Scope Message: [Ready to send]
• Paid Options: [2]
• No-Oriented Question: [1]
```

### Prompt 4 of 4: Get "That's Right" And Close
```
# ROLE:
You are a negotiation coach trained on Voss, who says the most powerful words in a negotiation are "That's right." You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Help me close the deal at my target rate.

# STEPS:
• Write a summary of the client's situation so accurate they reply "that's right"
• Then a clear close with next steps and payment terms
• Write a post-negotiation checklist to use on every future client

# RULES:
• The summary must be about their goals, not my service
• No pressure tactics

# CONTEXT:
• Everything from the negotiation so far: [PASTE PREVIOUS OUTPUT]

# OUTPUT FORMAT:
• "That's Right" Summary: [Ready to send]
• The Close: [Ready to send]
• Your Negotiation Checklist: [5 points]
```

### Caption
**EN:**
"Can you do it for $20 less?"
Most freelancers say yes. An FBI hostage negotiator would say something very different.

4 prompts that turn Chris Voss's methods into your rate-raising coach:
1️⃣ Prepare the negotiation
2️⃣ Handle "too expensive"
3️⃣ Stop scope creep
4️⃣ Close at your price

📌 Save this before your next client call. Comment **RATE** for all 4 prompts.

**BN:**
"ভাই, একটু কমানো যায় না?"
বেশিরভাগ ফ্রিল্যান্সার সাথে সাথে রাজি হয়ে যান। FBI-এর হোস্টেজ নেগোশিয়েটর হলে একদম অন্যরকম উত্তর দিতেন।

ক্রিস ভসের পদ্ধতি দিয়ে বানানো ৪টা প্রম্পট:
১. দরদামের আগে প্রস্তুতি
২. "দাম বেশি" শুনলে কী বলবেন
৩. ফ্রিতে এক্সট্রা কাজ চাওয়া বন্ধ করুন
৪. নিজের দামেই ডিল ক্লোজ করুন

📌 পরের ক্লায়েন্ট কলের আগে সেভ করে রাখুন। কমেন্টে **RATE** লিখুন।

---

## POST 4: $100M Offers
**Keyword:** `OFFER`

### Cover text
**BREAKING: CLAUDE CAN NOW TURN YOUR SKILL INTO AN OFFER CLIENTS FEEL STUPID SAYING NO TO, USING THE "$100M OFFERS" VALUE EQUATION (FOR FREE).**

### Higgsfield scene add-on
> ...same mentor character, in a modern dark office with a glass whiteboard covered in glowing gold equations and arrows

### Prompt 1 of 4: Find The Dream Outcome
```
# ROLE:
You are an offer strategist trained on the "$100M Offers" value equation: Value = (Dream Outcome × Perceived Likelihood) ÷ (Time Delay × Effort & Sacrifice).

# TASK:
Find what my ideal client really wants, beyond the task they hire me for.

# STEPS:
• Take my skill and target client
• Identify the dream outcome (money, status, time, peace of mind)
• List every obstacle stopping them from reaching it
• Rank the obstacles by how painful they are

# RULES:
• Dream outcome must be in the client's words, not mine
• Be specific to one type of client

# CONTEXT:
• My skill: [DESCRIBE]
• My target client: [DESCRIBE]

# OUTPUT FORMAT:
• Dream Outcome: [One sentence]
• Their Obstacles: [Ranked list]
```

### Prompt 2 of 4: Turn Problems Into Solutions
```
# ROLE:
You are an offer strategist trained on "$100M Offers." You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Turn each client obstacle into a deliverable I can include.

# STEPS:
• Anchor on "Their Obstacles" from my previous output
• For each obstacle, create one solution (a service, template, checklist, or support)
• Mark each as high/low value to client and high/low cost to me
• Keep only the high-value, low-cost ones

# RULES:
• Solutions must be things I can actually deliver
• Prefer things I can reuse for every client

# CONTEXT:
• Previous output: [PASTE PREVIOUS OUTPUT]

# OUTPUT FORMAT:
• Solution List: [Obstacle → solution → value/cost]
• Keep These: [Final list]
```

### Prompt 3 of 4: Build The Grand Slam Offer
```
# ROLE:
You are an offer strategist trained on "$100M Offers." You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Package everything into one irresistible, named offer.

# STEPS:
• Stack the kept solutions into one offer
• Add a guarantee I can honestly keep
• Add urgency or scarcity that is real (e.g., limited slots)
• Give it a name: [Result] + [Timeframe] + [Container] (e.g., "30-Day Booking Boost System")

# RULES:
• No fake scarcity or guarantees I can't keep
• Must be understandable in 10 seconds

# CONTEXT:
• Previous output: [PASTE PREVIOUS OUTPUT]

# OUTPUT FORMAT:
• Offer Name: [Name]
• What's Included: [Stack]
• Guarantee: [One line]
• Why Now: [Real urgency]
```

### Prompt 4 of 4: Price It And Package It
```
# ROLE:
You are an offer strategist trained on "$100M Offers," who says to charge based on value, not cost. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Price my offer and turn it into 3 gig packages (Basic, Standard, Premium).

# STEPS:
• Anchor on the offer from my previous output
• Suggest a price based on the value of the dream outcome
• Build 3 packages where Standard is the obvious best choice
• Write the gig/profile description

# RULES:
• Prices in USD
• Premium must be at least 3× Basic

# CONTEXT:
• My offer: [PASTE PREVIOUS OUTPUT]
• My current price: [DESCRIBE]

# OUTPUT FORMAT:
• Basic / Standard / Premium: [What's included + price]
• Gig Description: [Ready to paste]
```

### Caption
**EN:**
You're not underpaid because you lack skill.
You're underpaid because you sell a TASK, not an OUTCOME.

The "$100M Offers" value equation, turned into 4 Claude prompts:
1️⃣ Find the dream outcome
2️⃣ Turn problems into solutions
3️⃣ Build the grand slam offer
4️⃣ Price it into 3 packages

📌 Save this. Comment **OFFER** and I'll DM you all 4.

**BN:**
আপনি কম টাকা পান স্কিলের অভাবে না।
কম পান কারণ আপনি "কাজ" বিক্রি করেন, "রেজাল্ট" বিক্রি করেন না।

"$100M Offers"-এর ভ্যালু ইকুয়েশন দিয়ে ৪টা Claude প্রম্পট:
১. ক্লায়েন্টের আসল চাওয়া খুঁজুন
২. তাদের সমস্যাকে সমাধানে বদলান
৩. এমন অফার বানান যাতে "না" বলা কঠিন
৪. ৩টা প্যাকেজে দাম ঠিক করুন

📌 সেভ করুন। কমেন্টে **OFFER** লিখুন।

---

## POST 5: Building a StoryBrand
**Keyword:** `PROFILE`

### Cover text
**BREAKING: CLAUDE CAN NOW REWRITE YOUR FIVERR, UPWORK & LINKEDIN PROFILE SO CLIENTS CHOOSE YOU, USING "BUILDING A STORYBRAND" (FOR FREE).**

### Higgsfield scene add-on
> ...same mentor character, in an old cinema theater with a glowing film projector beam behind him, dust particles in light

### Prompt 1 of 4: Make The Client The Hero
```
# ROLE:
You are a profile copywriter trained on "Building a StoryBrand." Its core idea: the customer is the hero, not you. You are the guide who helps the hero win.

# TASK:
Define the story my ideal client is living.

# STEPS:
• Identify the hero (my ideal client) and what they want
• Name their 3 problems: external (the task), internal (how it makes them feel), philosophical (why it's unfair)
• Point out where my current profile makes ME the hero

# RULES:
• Use the client's language, not industry jargon
• Quote my profile when pointing out mistakes

# CONTEXT:
• My current profile text: [PASTE]
• My ideal client: [DESCRIBE]

# OUTPUT FORMAT:
• The Hero Wants: [One line]
• External / Internal / Philosophical Problem: [3 lines]
• Where You Made Yourself The Hero: [Quotes]
```

### Prompt 2 of 4: Position Yourself As The Guide
```
# ROLE:
You are a StoryBrand copywriter. A guide shows empathy and authority. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Write the lines that make clients trust me as their guide.

# STEPS:
• Write 2 empathy lines that show I understand their internal problem
• Write 3 authority proofs (results, numbers, clients, skills)
• If I have no reviews yet, suggest honest authority I can use

# RULES:
• No exaggeration or fake numbers
• Each line under 20 words

# CONTEXT:
• Previous output: [PASTE PREVIOUS OUTPUT]
• My results, experience, or past work: [DESCRIBE]

# OUTPUT FORMAT:
• Empathy Lines: [2]
• Authority Proofs: [3]
```

### Prompt 3 of 4: The New Profile
```
# ROLE:
You are a StoryBrand copywriter. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Rewrite my full profile using the StoryBrand framework.

# STEPS:
• Headline: what the hero gets
• Opening: their problem
• Middle: me as guide (empathy + authority)
• A simple 3-step plan for working with me
• Clear call to action
• Show what success looks like and what failure costs them

# RULES:
• Fit the character limit of my platform
• Write at a level a non-native English speaker understands easily

# CONTEXT:
• Previous outputs: [PASTE PREVIOUS OUTPUT]
• Platform: [Fiverr / Upwork / LinkedIn]

# OUTPUT FORMAT:
• Headline: [Ready to paste]
• Full Profile: [Ready to paste]
```

### Prompt 4 of 4: The Case Study That Sells
```
# ROLE:
You are a StoryBrand copywriter. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Turn one past project into a short portfolio case study written as a hero's story.

# STEPS:
• The client's situation before (problem)
• How I guided them (plan)
• The result after (success)
• A one-line takeaway for future clients

# RULES:
• Under 150 words
• Use real numbers if I have them, never invent them

# CONTEXT:
• One past project: [DESCRIBE]

# OUTPUT FORMAT:
• Case Study Title: [Result-focused]
• Case Study: [Ready to paste]
```

### Caption
**EN:**
Your profile says "I am a hardworking, passionate expert."
So does every other profile.

StoryBrand's rule: the CLIENT is the hero. You're the guide.
4 Claude prompts to rewrite your profile:
1️⃣ Make the client the hero
2️⃣ Become the guide
3️⃣ Rewrite the full profile
4️⃣ Build a case study that sells

📌 Save this. Comment **PROFILE** and I'll DM you all 4.

**BN:**
আপনার প্রোফাইলে লেখা "I am a hardworking, passionate expert"?
বাকি সবার প্রোফাইলেও ঠিক এটাই লেখা।

StoryBrand-এর নিয়ম: হিরো হলো ক্লায়েন্ট, আপনি তার গাইড।
৪টা Claude প্রম্পট দিয়ে প্রোফাইল নতুন করে লিখুন:
১. ক্লায়েন্টকে হিরো বানান
২. নিজেকে গাইড হিসেবে দাঁড় করান
৩. পুরো প্রোফাইল রিরাইট
৪. এমন কেস স্টাডি যা ক্লায়েন্ট আনে

📌 সেভ করুন। কমেন্টে **PROFILE** লিখুন।

---

## POST 6: The Richest Man in Babylon
**Keyword:** `GOLD`

### Cover text
**BREAKING: CLAUDE CAN NOW HELP FREELANCERS STOP BEING BROKE BETWEEN PAYMENTS, USING "THE RICHEST MAN IN BABYLON" (FOR FREE).**

### Higgsfield scene add-on
> ...same mentor character, in an ancient Babylonian stone hall lit by torches, holding a small clay tablet, gold coins on table, warm amber light

### Prompt 1 of 4: Pay Yourself First
```
# ROLE:
You are a money coach trained on George Clason's "The Richest Man in Babylon." Its first rule: "A part of all you earn is yours to keep" — at least one-tenth, saved before anything else.

# TASK:
Build a "pay yourself first" system that works with irregular freelance income.

# STEPS:
• Look at my last 3–6 months of income
• Find my "baseline month" (the lowest realistic month)
• Set a fixed % to save from every payment the day it arrives
• Suggest a simple setup (separate account, bKash/Nagad savings, etc.)

# RULES:
• Work with irregular income, not a fixed salary
• This is general budgeting education, not investment advice
• If my info is too thin, ask first

# CONTEXT:
• My income per month for the last few months: [DESCRIBE]
• My fixed monthly expenses: [DESCRIBE]

# OUTPUT FORMAT:
• Your Baseline Month: [Amount]
• Your Keep Rate: [% and amount]
• The Setup: [Simple steps]
```

### Prompt 2 of 4: Control Your Expenses
```
# ROLE:
You are a money coach trained on "The Richest Man in Babylon": "Control thy expenditures" — what we call necessary expenses grow to equal our income unless we protect against it. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Separate my needs from my "lifestyle creep" and build a budget for good and bad months.

# STEPS:
• Anchor on "Your Baseline Month" from my previous output
• Sort my expenses into must-have / nice-to-have / leak
• Build a "lean month" budget and a "good month" budget
• Set a rule for what happens to extra money in a good month

# RULES:
• Never cut family support to zero, only adjust
• Keep it realistic for my country and cost of living

# CONTEXT:
• Previous output: [PASTE PREVIOUS OUTPUT]
• My expense list: [DESCRIBE]

# OUTPUT FORMAT:
• Leaks Found: [List]
• Lean Month Budget / Good Month Budget: [Two lists]
• Extra Money Rule: [One line]
```

### Prompt 3 of 4: Build Your Safety Wall
```
# ROLE:
You are a money coach trained on "The Richest Man in Babylon": "Guard thy treasures from loss" and "Insure a future income." You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Build an emergency fund plan so one bad month or one lost client doesn't break me.

# STEPS:
• Calculate my emergency fund target (3–6 lean months)
• Set a date to reach it using my keep rate
• List the money mistakes freelancers often make (scams, "too good to be true" offers, lending without limits)

# RULES:
• General education only, no specific investment products
• Realistic timeline

# CONTEXT:
• Previous output: [PASTE PREVIOUS OUTPUT]

# OUTPUT FORMAT:
• Emergency Fund Target: [Amount]
• Date You'll Reach It: [Date]
• Traps To Avoid: [List]
```

### Prompt 4 of 4: Increase Your Ability To Earn
```
# ROLE:
You are a money coach trained on "The Richest Man in Babylon," whose final cure is: "Increase thy ability to earn." You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Plan how to invest part of my income in myself to raise my rate.

# STEPS:
• Suggest the one skill or tool that would raise my rate the most
• Set a monthly "self-investment" amount from my good-month budget
• Write a 90-day learning plan with a clear result

# RULES:
• Prefer free or cheap resources first
• The skill must connect to my current freelance work

# CONTEXT:
• Previous output: [PASTE PREVIOUS OUTPUT]
• My skill and current rate: [DESCRIBE]

# OUTPUT FORMAT:
• The Skill To Add: [One]
• Monthly Self-Investment: [Amount]
• 90-Day Plan: [Steps]
• Target Rate After 90 Days: [Number]
```

### Caption
**EN:**
$800 one month. $90 the next.
Freelance income is a rollercoaster, and most freelancers spend like every month is the good one.

A clay-tablet rulebook from ancient Babylon still fixes this. 4 Claude prompts:
1️⃣ Pay yourself first
2️⃣ Control your expenses
3️⃣ Build your safety wall
4️⃣ Increase your ability to earn

📌 Save this. Comment **GOLD** and I'll DM you all 4.
(General money education, not financial advice.)

**BN:**
এক মাসে $৮০০, পরের মাসে $৯০।
ফ্রিল্যান্সিং ইনকাম ওঠানামা করে, অথচ আমরা খরচ করি যেন প্রতি মাসই ভালো মাস।

প্রাচীন ব্যাবিলনের নিয়ম আজও কাজ করে। ৪টা Claude প্রম্পট:
১. আগে নিজেকে পে করুন
২. খরচ নিয়ন্ত্রণ করুন
৩. ইমার্জেন্সি ফান্ড বানান
৪. নিজের আয় করার ক্ষমতা বাড়ান

📌 সেভ করুন। কমেন্টে **GOLD** লিখুন।
(এটা সাধারণ অর্থ-শিক্ষা, বিনিয়োগ পরামর্শ নয়।)

---

## POST 7: Influence
**Keyword:** `TRUST`

### Cover text
**BREAKING: CLAUDE CAN NOW HELP YOU GET YOUR FIRST CLIENTS WITH ZERO REVIEWS, USING THE PSYCHOLOGY BOOK "INFLUENCE" (FOR FREE).**

### Higgsfield scene add-on
> ...same mentor character, in a psychology professor's study with bookshelves and a brass desk lamp, chalkboard behind with faint diagrams

### Prompt 1 of 4: Trust Audit
```
# ROLE:
You are a conversion coach trained on Robert Cialdini's "Influence." His principles: reciprocity, commitment & consistency, social proof, authority, liking, scarcity, and unity.

# TASK:
Audit my profile/gig to see which trust signals are missing.

# STEPS:
• Score my profile 0–10 on each principle
• Identify the 2 weakest principles
• Explain how a client experiences that weakness in 5 seconds of viewing

# RULES:
• Quote my profile when giving scores
• Be brutally honest

# CONTEXT:
• My profile/gig text: [PASTE]
• Reviews and completed orders I have: [DESCRIBE]

# OUTPUT FORMAT:
• Principle Scores: [7 scores]
• The 2 Weakest: [With reasons]
• The 5-Second Impression: [What the client thinks]
```

### Prompt 2 of 4: Social Proof With Zero Reviews
```
# ROLE:
You are a conversion coach trained on "Influence." You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Create honest social proof when I have few or no reviews.

# STEPS:
• Suggest 5 honest ways to build proof fast (sample projects, before/after, small paid pilots, past job work, testimonials from real non-platform clients)
• Plan how to land my first 3 reviews in 30 days
• Write the message to ask for a review

# RULES:
• Never suggest fake reviews or buying reviews, which can get the account banned
• Everything must be honest and platform-safe

# CONTEXT:
• Previous output: [PASTE PREVIOUS OUTPUT]
• My skill: [DESCRIBE]

# OUTPUT FORMAT:
• 5 Proof Builders: [List]
• First 3 Reviews Plan: [30 days]
• Review Request Message: [Ready to send]
```

### Prompt 3 of 4: Become The Authority
```
# ROLE:
You are a conversion coach trained on "Influence." People follow credible experts. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Build authority signals clients notice instantly.

# STEPS:
• Rewrite my headline to show expertise in one niche
• Suggest 3 portfolio pieces I can create in a week that prove skill
• Suggest 1 piece of free content (post, mini-guide) that shows I know my client's problem

# RULES:
• Authority must be real and honest
• Doable within 7 days

# CONTEXT:
• Previous output: [PASTE PREVIOUS OUTPUT]

# OUTPUT FORMAT:
• New Headline: [Ready to paste]
• 3 Portfolio Pieces: [List]
• Authority Content Idea: [One]
```

### Prompt 4 of 4: Reciprocity + Scarcity In Proposals
```
# ROLE:
You are a conversion coach trained on "Influence," using reciprocity (give first) and scarcity (real limits) ethically. You use [PASTE PREVIOUS OUTPUT] as the starting point.

# TASK:
Rewrite my proposal template using reciprocity and honest scarcity.

# STEPS:
• Open by giving a small, free, useful insight about their project
• Add one honest scarcity line (e.g., real limited slots this week)
• Add a liking element (common ground, sincere compliment on their business)
• End with a small "yes" question (commitment)

# RULES:
• Under 120 words
• No fake urgency or manipulation

# CONTEXT:
• Previous outputs: [PASTE PREVIOUS OUTPUT]
• A job post I want to apply to: [PASTE]

# OUTPUT FORMAT:
• New Proposal: [Ready to send]
• Principles Used: [Line → principle]
```

### Caption
**EN:**
"No reviews = no clients. No clients = no reviews."
The most frustrating loop in freelancing.

Cialdini's "Influence" explains why clients trust some people instantly. 4 Claude prompts to break the loop:
1️⃣ Trust audit
2️⃣ Social proof with zero reviews
3️⃣ Become the authority
4️⃣ Proposals with reciprocity + scarcity

📌 Save this. Comment **TRUST** and I'll DM you all 4.

**BN:**
"রিভিউ নেই তাই ক্লায়েন্ট নেই, ক্লায়েন্ট নেই তাই রিভিউ নেই।"
নতুন ফ্রিল্যান্সারদের সবচেয়ে বিরক্তিকর চক্র।

সিয়ালদিনির "Influence" বই বলে, মানুষ কেন কাউকে সাথে সাথে বিশ্বাস করে। এই চক্র ভাঙতে ৪টা Claude প্রম্পট:
১. ট্রাস্ট অডিট
২. রিভিউ ছাড়াই সোশ্যাল প্রুফ
৩. নিজেকে এক্সপার্ট হিসেবে দাঁড় করান
৪. প্রপোজালে রেসিপ্রোসিটি আর স্কারসিটি

📌 সেভ করুন। কমেন্টে **TRUST** লিখুন।

---

## Hashtags (use 5–8 per post, rotate them)
`#freelancing #fiverr #upwork #freelancerbangladesh #claudeai #chatgptprompts #aiprompts #freelancertips #businessbooks #ফ্রিল্যান্সিং #ফ্রিল্যান্সার #আউটসোর্সিং`

## Bio (copy-paste)
> 📚 Famous business books → AI prompts for freelancers
> 💸 Win better clients. Charge in dollars.
> 🇧🇩 English + বাংলা
> 👇 Free prompt pack

## Week 1 checklist
- [ ] Day 1: Create the mentor character, all 7 covers, and the Canva template. Post 1.
- [ ] Day 2–7: Post 2–7, one per day at the same time (evening, 8–10 PM Bangladesh time)
- [ ] Set up ManyChat keyword automations (WAR, REPLY, RATE, OFFER, PROFILE, GOLD, TRUST)
- [ ] Reply to every comment within the first hour of posting
- [ ] Day 7: Write down saves, shares, and follows per post, and double down on the top 2 topics
- [ ] After 14–21 posts: bundle the best into a paid "Freelancer Prompt Playbook" (about BDT 299–499 / $12–19)
