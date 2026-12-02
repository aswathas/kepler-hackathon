# Kepler National Hackathon - Design

**Date:** 2026-12-02
**Event:** "Build using Kepler" - online, India-only, national
**Organiser:** AiCharge Labs (Kepler / KeplerCrew)
**Winners announced:** Friday, 1 January 2027

---

## 1. Intent and the why

Kepler is an SDLC automation engine that runs locally on the participant's machine. The engine drives the participant's **own** AI agent subscription (Claude, Codex) as a subprocess - no token cap, no metered inference on our side, and no model cost to us while the participant is building.

That mechanic is the entire event. A hackathon where participants bring their own agent subscription is the cheapest possible way to put 10,000 real developers inside the product for three weeks, and it produces something a marketing campaign never can: a public portfolio of 500-800 working builds with their GitHub repos attached.

The business goal follows from the mechanic, not the other way round. Every participant leaves with a public artefact that says "I shipped this with Kepler". That artefact is the sales surface. The showcase site built from those 500 builds becomes a permanent proof page for prospective customers - for companies evaluating whether an agentic SDLC engine is real.

**Why now:** the licence is live, the engine already exposes the Claude and Codex paths, and the event is 4 weeks from 2 Dec 2026. Nothing else needs to be true for this to work except the event itself.

---

## 2. Goals, non-goals, anti-goals

### Goals

1. **11,000 registrations** (Rs 1 paid) - the reach number.
2. **3,000 first Kepler runs** - the activation number, and the leading indicator that matters.
3. **1,200 Kepler-marked PRs** and **800+ published builds** on the showcase site.
4. **A Rs 10,00,000 prize pool funded entirely by third parties.** The organizer contributes **no cash at all**, so every rupee announced belongs to a named sponsor. This is a harder target than Rs 6L of sponsor money plus Rs 2L of organizer cash, and it is why the tier table asks for more (6.3), why sponsor-funded tracks are the mechanism rather than a tactic (6.4), and why the fallback is a cashless prize pool (6.7).
5. **A sponsor/participant list** that is itself worth more than the prize pool: 11,000 student developers who already pay for AI coding agents, with GitHub profiles and consent email addresses.
6. **A showcase site** that survives after the event and doubles as a Kepler sales surface.

### Non-goals

- Global participation. India only, INR only, Indian students, Indian payment rails.
- Judging by public vote.
- Collecting or validating Instagram reels. We instruct participants to post; we do not verify, collect, or parse anything.
- Any feature work on Kepler beyond the hackathon build: the BYOM auth path for Windows, the PR marker, and the hackathon licence.
- A public benchmark or a performance claim about Kepler.

### Anti-goals (what would make this a failure even if it "worked")

- **A big registration number with no runs.** 11,000 signups and 300 builds is a failure dressed as a success. The daily metric that governs every decision is **first Kepler run**, not registrations.
- **A prize pool we cannot pay.** Announcing Rs 10L and raising Rs 4L is worse than announcing Rs 6L and raising Rs 6L. Sponsorships are committed money or they are not counted.
- **A showcase of projects Kepler never built.** The whole claim of the event rests on provenance. If the proof is a plain repo URL, the event is theatre.
- **Buying engagement with money we do not have.** Ambassador payouts and prize money are committed before the marketing spend that earns them.

---

## 3. Constraints

| Constraint | Source |
|---|---|
| India-only, national, engineering students | Sponsor decision, 2 Dec |
| Participants bring their own agent subscription (Claude, Codex) | Premise of the event |
| Rs 1 registration fee = commitment device | Sponsor decision |
| Dedicated Kepler build + dedicated hackathon site | Sponsor decision |
| Winners on 1 January 2027 | Sponsor decision |
| 4 weeks: 1 week planning, 2 weeks marketing, then build/submission | Sponsor decision |
| Kepler licence: 1 seat, per machine, per month, INR, prepaid, GST-inclusive | Live licence terms |
| No free, trial, or hackathon licence tier exists today | Live product state |
| `kepler-claude-auth.sh` is Linux-only; reads `$CLAUDE_CONFIG_DIR/.credentials.json` | Shipped script |
| 5 stages Discover->Deliver; Autopilot and Copilot modes; local execution | Product shape |
| Engine API on 127.0.0.1:8890 exposes `/api/quality-summary`, `/api/skill-metrics`, `/api/losses`, `/api/cycle-stats` | Engine surface |
| Agent support: Claude confirmed (`claude_sdk_adapter`), Codex confirmed (`codex_proxy`), **Antigravity unverified** (one string in the backend binary only) | Binary inspection, 2 Dec |

**The Antigravity constraint matters.** We do not put Antigravity in the public supported-agent matrix. We have not verified it works, and a broken auth path on Day 1 is the worst possible thing to advertise to 11,000 students. The matrix says Claude and Codex. If Antigravity is verified during W0, it gets added then.

---

## 4. Approaches considered

Three growth engines were considered for how 10,000 participants get reached.

| | Approach | Trades off |
|---|---|---|
| **A** | **Ambassador-led.** 100 campus ambassadors paid per verified signup, college leaderboard, small paid ads. | Cheapest path to 6,000-7,000 signups. Weak public credibility, weak sponsor appeal, and it depends entirely on recruiting 100 people in 7 days. |
| **B** | **Platform-and-influencer-led.** Big Unstop listing, Rs 10L sponsor-farmed pool, 10-15 paid Indian AI creators, press push. | Highest reach and the strongest pool and sponsor roster. Costs real money, and needs a sponsor closed before W1 or the pool is thin and the marketing cannot start. |
| **C** | **Split. Unstop listing + 50 ambassadors in W1, then use proven registration numbers and the ambassador leaderboard to recruit 50 more and pitch sponsors with real numbers in W2.** *(Chosen.)* | Front-loads nothing, closes sponsors mid-flight, costs least. Risk: if sponsors do not land, we end up with a thin pool and must fund it ourselves. |

**Chosen: C.** Reason: sponsor decisions are easier to make when you can show registrations, and registrations are easier to get when the prize pool is credible - but the pool is only credible once sponsors are in. C breaks that knot by letting the first sponsor cash and the early registration numbers do the persuading, and by deferring the pool announcement to the moment it is real. The risk in C is mitigated by section 9: the organiser contributes **zero** cash to the pool, so the pool is only ever what is signed, and the fallback (a Rs 20,000 pool with two cash winners plus a full non-cash prize table) is agreed in advance rather than improvised.

---

## 5. The plan

### 5.1 Calendar

The original plan had 2 weeks of marketing followed by a build phase. **This design changes one thing: the build window opens on day one of marketing.** Parking 11,000 registered students for two weeks with nothing to do is the largest single drop-off risk in the plan, and 23-30 Dec collides with university exams, Christmas travel, and year-end. Build and marketing run in parallel instead.

| Week | Dates | Job | Exit condition |
|---|---|---|---|
| **W0** | Dec 2-8 | Build hackathon assets | Site live, Rs 1 payment working, Kepler PR marker shipped, ambassador kit ready, sponsor prospectus out |
| **W1** | Dec 9-15 | Launch. **Build window opens Dec 9.** | 500 registrations, 30 ambassadors live, 3 sponsors signed |
| **W2** | Dec 16-22 | Peak push. Sponsors close, Unstop feature, influencers, press | 5,000 registrations, 1,200 runs, 8 sponsors signed, full pool announced |
| **W3** | Dec 23-30 | Sprint, office hours, judging prep. Submissions close Dec 30 | 11,000 registrations, 3,000 runs, 800 submissions |
| - | Dec 31 | Panel judging | Scores locked |
| - | **Jan 1** | **Winners + showcase site live** | - |

### 5.2 Funnel

10,000 is reachable for **signups**. It is not reachable for **builders**. The chain that gets there:

| Step | Target | Where it comes from | Conversion |
|---|---:|---|---|
| Reach | 300,000 | Unstop featured, IG, ambassadors, press, YouTube | |
| Registration form starts | 12,000 | | 4% of reach |
| Rs 1 paid | 11,000 | | 92% of starts (payment drop-off) |
| Kepler installed | 6,000 | | 55% of paid |
| BYOM authed (Claude/Codex) | 4,500 | | 75% of installed |
| **First Kepler run** | **3,000** | | 67% of authed |
| Kepler-marked PR opened | 1,200 | | 40% of ran |
| Submitted + published | 800 | | 67% of PRs |

**The killer step is BYOM auth.** A participant must already pay for Claude or Codex. That halves the funnel and it is the one thing marketing cannot fix. Mitigations: (a) Claude Code and Codex both have free or cheap entry tiers that students can sign up for during the event; (b) the W0 Windows BYOM path is the highest-risk item in the plan and is treated as a blocker, not a task.

**On the 10,000 target:** 11,000 registrations is the plan. 10,000 *builders* is not reachable in a 3-week window and should never be quoted. The public number is registrations; the internal number that governs decisions is runs.

### 5.3 Channel mix

| Channel | What it buys | Cost | Notes |
|---|---|---|---|
| **Unstop listing** | the registration rail | free to low | Indian students live here. A Rs 10L pool gets featured. Side benefit: a recruiting pool of participants who already pay for AI coding agents. **Launch Dec 9**, refresh prize copy each week as sponsors sign |
| **Campus ambassadors** | **the multiplier** | Rs 500 to 1,000 per verified signup | 100 ambassadors x 60 signups = 6,000. Highest-leverage line in the plan. Kit: one link, one code, poster, ready-made reels, a 2-minute install video |
| **Instagram** | reach | free + creator fees | Kepler's own account is small. Participant and ambassador content does the work. Reels are "60 minutes, my own Claude subscription, here is what I built" |
| **Discord + WhatsApp** | retention | free | The Kepler community on keplercrew.com says "Coming soon" - build it in W0. WhatsApp for announcements, Discord for build support. Support is the activation lever: an unanswered auth question loses a participant permanently |
| **YouTube** | credibility + tutorial | founder time | One flagship "ship in 60 minutes with Kepler and your own Claude" video, republished as 8 Shorts |
| **LinkedIn** | judges, sponsors, enterprise leads | free | This is where the sales-lead goal lands, not where students are |
| **Devpost** | international credibility + free gallery | low | Parallel listing. Portfolio value |
| **Press** (YourStory, Inc42) | legitimacy | free | "AiChargeLabs hosts the national Kepler hackathon" |
| **Sponsors** | **Rs 7L cash + Rs 3L in-kind face** | see section 6 | The participant list is the thing being sold. With zero organizer cash, this row **is** the prize pool |

### 5.4 Instagram and the reel

The reel is **optional**. Entry is: a Kepler-marked PR link plus the form. That is all.

- Meta promotion rules bar requiring participants to share, repost, or tag to enter. If the reel were part of the submission criteria, the promotion breaks and Instagram can restrict the account. So it is not.
- Reels feed a separate **Community Reel Prize** judged on content. Post it and you can win it; skip it and you lose nothing.
- We do not pay anyone per post. Paid ambassadors must disclose branded content, which drags the event into giveaway rules. We pay **per verified signup** - the behaviour we want, no policy exposure.
- Rs 1 entry plus a prize pool makes this a paid contest. Official rules and T&C go on the hackathon site. Devpost has a template. Prize terms are explicit: eligibility, judging criteria, timeline, tie-break, dispute resolution, and "subject to TDS as applicable".

### 5.5 Prize pool and incentives

**Announced pool: Rs 10,00,000.** Funded by **Rs 7,00,000 of sponsor cash and Rs 3,00,000 of sponsor in-kind credits, with zero organizer cash.** Every number in the pool is a named sponsor committed number, and **no headline pool is announced until it is funded** (6.4, 6.7).

Cash, Rs 7,00,000 - **every rupee named to a sponsor**:

| Slot | Count | Each | Funded by |
|---|---:|---:|---|
| Grand prize | 1 | Rs 2,00,000 | Title sponsor |
| Runner-up | 2 | Rs 75,000 | 2 Gold sponsors |
| Track prizes | 10 | Rs 25,000 | Silver x4, Gold x2, Title x1, 3 more sponsor-funded tracks |
| Merit | 20 | Rs 5,000 | Title and Gold sponsor remainder |
| | | **Rs 7,00,000** | plus Rs 3,00,000 in-kind from 6 partners = **Rs 10,00,000 announced** |

Non-cash, near-zero marginal cost because BYOM means we pay no tokens:

- **Free Kepler licence for the finalists.** Zero cash cost, but the licence is a supply without consideration, so **18% GST is payable on its fair value** - a 12-month licence at the live Rs 20,000/month is Rs 43,200 of GST per recipient, so this is **not** a near-zero-cost prize. Offer **1 month to the top 50** (Rs 3,600 GST each, Rs 1,80,000 total) and **12 months to the top 3**. It sits outside the announced cash pool, presented as a benefit rather than as prize money.
- **Internship and direct-mentorship track at AiCharge Labs.** The real prize for us.
- Certificate, showcase placement, "Kepler Certified" badge.

Incentives for the other ~9,950, which is what actually drives 11,000 registrations:

- **College leaderboard.** Beats an individual leaderboard for ambassador behaviour.
- **Rs 50 per verified signup** to the referring ambassador.
- **Free licence for the first 100 submissions.** Immediate, cheap, drives Day-1 speed.
- **Early-bird tier** for the first 500 registered.
- Track prizes named after sponsors - the sponsor's own API or tool gets a named track, which is the thing they actually pay for.

**Judging:** judged on merit by a panel - three tracks plus one community-content prize. No public voting: it invites manipulation, and a vote-collecting mechanism runs straight into the Instagram rules in 5.4.

### 5.6 Submission and provenance

**A GitHub link proves nothing about Kepler.** A repo shows code, not provenance. A student can hand-write it, copy a tutorial, or submit a repo Kepler never touched. If that is our proof, the showcase features projects Kepler never built and the event's entire claim rests on something no judge or script can check.

Kepler does leave evidence - the PR it opens, the run record, cycle metrics, the local API surface. The question is whether any of it reaches us without the student doing extra work.

**Fix: the Kepler-created PR is the required field, not the repo URL.**

1. The hackathon Kepler build **marks every PR it creates** with a trailer or label carrying the run id, for example `Kepler-Hackathon: <run-id>`.
2. Repositories must be **public**, or the verification script cannot fetch them.
3. Verification is **one API call** - `GET /repos/{owner}/{repo}/pulls` - then match the marker. A small script, and the only proof that scales to 500.
4. **Forks and tutorial clones are deduped** before "500" means 500.
5. The submission form asks for the repo URL. The script fetches the PRs, confirms the marker, and only then admits the submission.

This same script produces the daily PR count, which is why the PR count is trustworthy enough to govern spend.

---

## 6. Sponsorships - raising the whole Rs 10L with zero organizer cash

**The organizer contributes no cash.** Every rupee in the announced pool is third-party money. That makes sponsorship not a revenue line but the pool itself, and it changes three things in this section: the tier table asks for more (6.3), sponsor-funded tracks stop being a tactic and become the mechanism (6.4), and there is no reserve to fall back on - so the fallback has to be a cashless prize pool (6.7).

The asset being sold is not the logo on the banner. **It is 11,000 student developers who already pay for AI coding agents, with consent email addresses and public GitHub profiles.**

### 6.1 Why sponsors will pay for this event specifically

Three reasons, in descending order of how well they close:

1. **A pre-qualified AI-engineering pipeline.** Every participant is already paying for an AI coding agent and will have a public repo proving they shipped with one. A campus hire through a typical agency costs roughly Rs 1 to 3 lakh in fees. Rs 1 to 1.5 lakh for access to 11,000 such leads is cheap by that benchmark. This is the anchor for pricing.
2. **Real API adoption numbers.** Kepler's engine telemetry lets us report exactly how many participants built with a given sponsor's tool inside Kepler. No other hackathon in India can produce that number, because no other hackathon has a telemetry layer. Infra and tools sponsors pay a premium for it.
3. **Branding and content.** Logo, a named prize track, a judge or mentor slot, social posts, a place on the showcase site forever.
4. **The fastest-closing reason, and the one to lead with: the sponsor gets a ready-made prize.** A hiring-track company that runs its own hackathon spends months and lakhs on the same prize money. Funding ours writes the prize cheque in one email, with the recruiting pipeline attached - and the money reaches students as a named prize rather than a line item.

### 6.2 A structural warning: BYOM changes who can sponsor what

Because participants bring their **own** Claude or Codex subscription, a model-API sponsor's model is **never called**. Selling "credits for Groq, Together, or Replicate" into a BYOM event is selling something that will not be used - unless Kepler can route to that provider.

So the sponsor list splits cleanly:

- **Can sponsor with model credits:** only providers Kepler can actually proxy (open-weight or self-host routes such as Ollama).
- **Can sponsor with cash or hiring access:** everyone else - AI infrastructure, databases, deployment, auth, payments, observability, developer tools, and companies hiring.
- **The sharpest fit:** infrastructure and tools sponsors whose credits students will use *in the apps they build* (Postgres, hosting, auth, messaging, design, payments). Their credits get consumed because participants build real things.

### 6.3 The tier table

| Tier | Cash | Slots | Total | What they get |
|---|---:|---:|---:|---|
| **Title** | Rs 3,00,000 | 1 | Rs 3,00,000 | Logo on the hackathon site and the showcase site permanently. Title naming. A named prize track with their prize. 10-minute judge or mentor slot. Full participant list (consent-based). Hiring booth. 4 Instagram and LinkedIn collab posts. Logo on certificates. |
| **Gold** | Rs 1,50,000 | 2 | Rs 3,00,000 | Logo, their own named track, participant list, 2 social posts, hiring booth |
| **Silver** | Rs 25,000 | 4 | Rs 1,00,000 | Logo, participant list, 1 social post |
| **Infra / Tool partner** | Rs 0 cash (in-kind) | 6 | Rs 3,00,000 face | Free credits for **all** participants, their own challenge track, logo, 1 social post, a demo slot. Priced at face for the pool announcement; cost to us near zero |
| | | | **Rs 7,00,000 cash + Rs 3,00,000 in-kind face** | |

Minimum to announce the full pool: **Title + 2 Gold + 4 Silver signed (Rs 7,00,000) and 6 in-kind partners at Rs 50,000 face each (Rs 3,00,000).** Seven cash sponsors and six in-kind from a 60-name prospect list. **If only 4 of the 7 cash sponsors close, the announced pool is Rs 4,50,000 and the listing says exactly that.**

### 6.4 Sponsor-funded tracks: the mechanism that makes zero organizer cash work

With no organizer reserve, a track prize funded by a sponsor is not an add-on - it **is** the pool. Ask every cash sponsor to **put their own money as the prize for their own track**, on top of the sponsorship fee.

- A sponsor paying Rs 1,50,000 and putting Rs 50,000 of their own prize money into a track named after them books **Rs 2,00,000 of announced pool** at a cash cost to the organizer of **zero**.
- Across Title + 2 Gold + 4 Silver that is **Rs 3,00,000 of announced prize money funded entirely by sponsors**, with no organizer cash behind it.
- **Payment routing:** sponsor prize money goes from the sponsor directly to the winner, or into a ring-fenced prize account - never through the organizer operating account. The organizer then never owes a prize it has not already been paid for.

Nothing here is hidden: the pool is announced, the sponsor is named, and the money is committed. We publish the pool we have actually funded, and every prize carries the name of the sponsor who funded it.

### 6.5 Outreach mechanics

| When | What |
|---|---|
| Dec 3 | Prospectus PDF - one page, plus a data-schedule page showing the exact participant-data schema they will receive - a sponsor interest form, and a sponsor landing page on the hackathon site |
| Dec 3 | Build the 60-name prospect list across three groups: hiring-track (Razorpay, Zoho, Freshworks, Chargebee, Postman, BrowserStack, Hasura, Sarvam, Krutrim, Perfios, Turing, Naukri, Apna, and 20 more), infrastructure and tools (Supabase, Neon, MongoDB Atlas, Cloudflare, Vercel, Railway, DigitalOcean, Twilio, Figma, Linear, Raycast, Warp, Docker, Sentry, PostHog, Resend, Clerk, Algolia, Stripe India, WorkOS, and 20 more), and credits-for-builds (Ollama-route providers plus any infra credits the API-credit sponsors offer) |
| Dec 4-6 | Personalised email to all 60. Founder-signed. Three lines on why this event, the participant profile, one screenshot of the sponsor landing page. No mass mail |
| Dec 4-6 | Contact routing: **head of developer relations or community, or the founder** - never a generic info address. Named person, one email, one LinkedIn follow-up |
| Dec 7-8 | **Pilot ask to the first 5:** Rs 25,000 for the participant list and one social post only. Low commitment, quick close, and it produces 3 to 5 real logos for the full prospectus. **Ask the pilot to also fund one Rs 10,000 track prize** - that is their money, not ours, and it proves the model before the bigger asks |
| Dec 9-12 | Follow-up on every open prospect. Full proposals to anyone who engaged. Send the **Unstop listing stats** - live registrations - because a sponsor who sees 2,000 signups in week one closes much faster than one reading a pitch |
| Dec 13-16 | Close. Sign sponsorship agreements, collect logo files, get the participant-data commitment in writing |
| Dec 17 | Confirm and announce the pool with sponsor logos on the Unstop listing. **Publish a running count of prizes locked so far, not a target number.** Each sponsor named prize goes live the day it is signed. This is a marketing beat - announce when it is real |
| Dec 18+ | Keep selling. Unstop has a sponsorship product and a "Sponsor the Biggest National Hackathon" package (Rs 50,000 to Rs 5,00,000 tiers) - their own sales team is a live pipeline for cash not counted in the plan |

**Also ask Unstop for Rs 0:** a featured homepage slot for a listing that delivers 11,000 student registrations. Unstop monetises through hiring and recruiting, so a large free student pipeline is worth real money to them. This is the single highest-leverage non-cash ask in the plan.

### 6.6 Sponsorship money: GST and TDS

- Sponsorship fees are a **supply of service** (brand promotion). **18% GST applies** and we must issue a GST invoice. Rs 6,00,000 of sponsorship bills as Rs 7,08,000 to the sponsor. Say this in the proposal so nobody is surprised by the invoice.
- Sponsorship **received** by us is revenue, not a benefit conferred, so no TDS is deducted on receipt.
- **In-kind credits given away as prizes are a supply without consideration** - GST applies on the fair value. Rs 3,00,000 of in-kind in the pool carries GST. Price it in.
- **Free Kepler licences** awarded as prizes are a supply without consideration - **18% GST on fair value**, which on a 12-month licence at the live Rs 20,000/month is Rs 43,200 per recipient. That is real cash, and it is why the licence benefit is scoped to 1 month for the top 50 and 12 months for the top 3. Whether **194R TDS at 10%** also applies to benefits above Rs 20,000 per recipient per year depends on the skill-competition carve-out - confirm with the CA before publishing. This is the one prize line with a tax question attached.

### 6.7 Fallback if sponsors under-deliver

There is no reserve, so the fallback is not a smaller version of the same plan - it is a different plan.

1. **No headline number until it is funded.** The listing shows a live count of prizes locked so far, with sponsor names, never a target figure.
2. **Per-track prize model.** Each sponsor named prize is announced the day it is signed - "Rs 1,00,000 prize, powered by X, for the best fintech app" on the Unstop listing. A single live prize beats one aggregate number, because a student sees a real prize attached to a real company, right now.
3. **If cash sponsors reach only Rs 4,00,000 by Dec 17, announce Rs 4,00,000** and put the remaining track slots up as open - a sponsor can still claim a slot after launch and the listing updates.
4. **Cashless fallback: a prize pool with no cash in it.** Kepler licences for finalists, an internship and direct-mentorship track at AiCharge Labs, mentor slots, "Kepler Certified" badges, showcase placement, and a live count of participants who shipped with Kepler. For Indian engineering students a credible internship is worth more than a cash prize, so this is a real pool - but it must be **named as cashless**, not dressed up as cash. If this is where the event lands, say so on day one rather than in week three.
5. **The Rs 1 registration fee is not pool money.** At 11,000 registrations it is Rs 11,000 gross and net-negative after gateway fees. It buys filtering. It cannot be counted toward the pool.

---

## 7. Registration, submission, and the Rs 1 fee

**Registration:** dedicated hackathon page, Rs 1 via Razorpay (the same gateway the licence uses), then the Google Form. The Rs 1 is a commitment device, not revenue - at 11,000 registrations it is Rs 11,000 gross, and the per-transaction gateway fee makes it net-negative. It buys filtering, nothing else. The registration gate also proves payment intent, which matters for the participant list.

**Submission:** the form asks for repo URL, project name, one-paragraph description, and the track. The verification script checks the repo for the Kepler PR marker. Only marked submissions are eligible. **Repos must be public.**

**Submission window:** Dec 9 to Dec 30. Judging Dec 31. Winners Jan 1.

---

## 8. Tax, legal, and platform compliance

For the CA, in one place:

| Item | Position |
|---|---|
| Cash prize from a skill competition | Not a lottery, so **no 194B TDS**. The prize is taxable in the winner's hands. Collect optional PAN for anything above Rs 50,000 |
| Merit prizes | Keep at or below Rs 20,000 to avoid 194R 10% TDS on business benefits |
| Free licence as a prize | Supply without consideration, so 18% GST on fair value; 194R TDS may apply above Rs 20,000 per recipient per year. Confirm before publishing |
| Sponsorship received | 18% GST on the fee, GST invoice to the sponsor. No TDS on receipt |
| In-kind credits as prizes | Supply without consideration, so 18% GST on fair value |
| Rs 1 entry plus prize pool | A paid contest. Official rules and T&C required on the site, including "subject to TDS as applicable" |
| Instagram promotion | Must not require or incentivise sharing, reposting, or tagging. Reel is optional; entry is the PR link plus the form |
| Paid partnerships | If a paid ambassador posts about the event, branded content disclosure applies. We avoid this by paying per signup, not per post |

---

## 9. Instrumentation

Watch these daily from Dec 9. The first three rows are the ones that decide whether to keep spending.

| Metric | Source | Dec 15 | Dec 22 | Dec 30 |
|---|---|---:|---:|---:|
| Registrations / Rs 1 paid | Unstop + Razorpay | 500 | 5,000 | 11,000 |
| Kepler installed | licence activation | 300 | 1,800 | 6,000 |
| **First Kepler run** | engine telemetry (`/api/cycle-stats`, `/api/quality-summary`) | 120 | 1,000 | 3,000 |
| Kepler-marked PR opened | GitHub API on marked PRs | 40 | 400 | 1,200 |
| Submissions | form + GitHub API | 20 | 250 | 800 |
| Ambassador signups | referral codes | 800 | 3,000 | 6,000 |
| Sponsor cash committed | agreements | Rs 1,50,000 | Rs 4,00,000 | Rs 7,00,000 |
| Sponsor in-kind committed | agreements | Rs 50,000 | Rs 1,50,000 | Rs 3,00,000 |

**First Kepler run is the leading indicator.** Signups lie; a run does not. Any channel producing registrations without installs gets cut.

---

## 10. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| **Windows BYOM auth does not work.** The auth script is Linux-only and reads the runtime user's credentials file | Catastrophic - most Indian students are on Windows | W0 blocker, not a task. Ship a Windows path or restrict the matrix to working paths before Dec 9. If unresolved by Dec 8, launch with a "verified on macOS and Linux, Windows in beta" matrix rather than a broken promise |
| **Sponsors do not land** | No pool, no hook - and there is no organizer reserve to fall back on | Announce per-track prizes as they sign, never a target number; a Dec 8 go/no-go gate on committed cash (6.7); the cashless fallback pool (6.7.4) lets the event still launch with a real prize on the listing |
| **Build window collides with exams and Christmas** | Late drop-off in W3 | Build window opens Dec 9, giving 21 days instead of 7. W3 is positioned as sprint-and-submit, not build-from-scratch |
| **Registration to run conversion collapses at BYOM auth** | Funnel halves | Discord office hours staffed during W1 and W2 evenings; a "no own subscription yet" starter path if Kepler can route to an open-weight model |
| **Support load overwhelms the team** | Participants abandon mid-build | Discord and WhatsApp with published response times; office hours; 50 ambassadors briefed to answer the first 10 questions |
| **Submission quality collapses** (tutorial clones) | Showcase is worthless, which kills the sales goal | PR marker plus dedupe (5.6) plus a per-repo authenticity review on the top 100 |
| **Prize payment friction** | Winners unhappy, disputes | Collect bank details and PAN with the submission, not after the announcement. Decide TDS treatment before the rules page goes live |

---

## 11. What the builder still has to decide

Resolved since this design was written. The operational detail lives in
`2026-12-02-kepler-hackathon-master-plan.md`; this is the status list.

| # | Decision | Status |
|---|---|---|
| 1 | **Windows BYOM auth mechanism** | **Open - the only real blocker.** Options: port `kepler-claude-auth.sh` (2 days), documented manual path (0.5 day), WSL. Recommend the documented manual path by Day 5 as the floor, port in parallel. Owner ENG, Day 5 |
| 2 | **The PR marker format** | Draft agreed: `<!-- kepler:hackathon v=1 run=<id> -->` in the PR body plus a `kepler-hackathon` label. Owner ENG, Day 8 |
| 3 | **Hackathon licence bulk issuance** | Open. A signed token the local engine verifies offline avoids 11,000 activations and a phone-home. Owner ENG, Day 9 |
| 4 | **One form or two** | **Decided: one form.** Form -> Razorpay Rs 1 -> webhook issues the licence and emails it. No Google Form in the loop |
| 5 | **Judging panel** | Structure designed (5 judges, weighted rubric, 3 hard gates, top-20 live Q&A, tie-break by build quality then submission time). Names not chosen. Owner FOUNDER, Day 20 |
| 6 | **Showcase lead capture** | Open. Owner FOUNDER + ENG, Day 26 |
| 7 | **Dec 8 sponsor go/no-go gate** | **Decided.** Day 7 evening, three yes/no questions, two "no" means registration opens Day 10 instead of Day 8. Founder decides |

Additional decisions taken after this design was written:

- **India-only, national, engineering students who already hold an AI
  subscription.** 10,000 target participants.
- **Zero organiser cash into the prize pool.** Every rupee comes from a third
  party. The fallback is a Rs 20,000 pool with two cash winners.
- **Instagram reels are not collected or validated.** We ask participants to
  post and tag; we do not gate submission on it.
- **Provenance is the Kepler-created PR**, not the repo link. One GitHub API
  call verifies it.
- **Winners announced 1 January 2027.** Build window opens 9 December.
- **Platforms:** Unstop main, own site, Devfolio, plus LinkedIn, Discord and
  Telegram as channels. Instagram is a new hackathon account; the Kepler
  account reshares.

---

## 12. Handoff

**Consumed by:** the implementation plan (`superpowers:writing-plans`), then the hackathon build - dedicated Kepler build, hackathon site, verification script, sponsor prospectus, and the marketing assets.
