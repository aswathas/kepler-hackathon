# Kepler Hackathon — Growth and Launch Spec

Status: Draft for user review
Date: 2026-12-08
Repo: `aswathas/kepler-hackathon`

## 1. Problem & user

AiCharge Labs is running **"Build using Kepler — First Orbit"**, a national online
hackathon that closes **29 Dec 2026, 23:59 IST**, with winners announced **1 Jan 2027**.
The event is live but effectively undiscovered: the payment API reports **3 registered
builders**, the event is absent from every discovery platform, and there are **no
posters, no reels and no ambassador pipeline**.

The person this serves is **Aswath**, the organiser, working with **Bharath** and
**Krish (Hari)** as co-organisers. The job to be done: turn a live-but-empty
hackathon into a filled one in **21 days**, using a repo three people can work from
without stepping on each other, and a WhatsApp channel that keeps them in sync.

Gain when this is done: a credible number of paid builders, a submission pool big
enough to judge, and a reusable asset kit and playbook that outlive this event.

## 2. Scope — in / out

**In**

1. **Canonical facts sheet** — one file that every poster, caption, listing and
   message reads its numbers from. Ends the repo-vs-live contradiction.
2. **Listing sprint** — Unstop (primary), Devfolio, HackerEarth. Copy, prize table,
   rules, T&C, judging criteria, eligibility, submission fields.
3. **Asset kit (reproducible)** — static posters for Instagram, LinkedIn, X and
   WhatsApp, plus animated variants and reel segments, all rendered from HTML
   committed to the repo.
4. **Channel plan with a dated calendar** — Instagram, LinkedIn, X, WhatsApp
   communities, Reddit, college clubs.
5. **Ambassador and college-club programme** — the recruitment pack, tiers, the
   referral mechanics, and the leaderboard.
6. **Team operating model** — WhatsApp group as the daily comms channel, a daily
   brief format, lane ownership, and branch rules so three people can work in one repo.
7. **Measurement** — the handful of numbers that decide whether to keep spending.

**Out**

- Any change to Kepler product code, the payment service, or the hackathon site.
- Changing the fee, prize amounts, close date or track names. Those are fixed by
  the live site and are inputs here, not decisions.
- Sponsorship outreach. The prize is self-funded by AiCharge Labs, so there is no
  sponsor pipeline in this spec.
- Paid media. There is no ad budget; every channel here is organic or unpaid.
- Judging execution. This spec covers filling the funnel, not scoring submissions.
- Automating Instagram posting. Reels and posters are produced and handed over for
  a human to post.

## 3. Success criteria (measurable)

| # | Criterion | Target | Verified by |
|---|---|---:|---|
| 1 | Paid registrations | **1,500** (floor 800) | `GET https://pay.aichargelabs.com/hackathon/info` → `registered` |
| 2 | Live listings | **3** published and searchable | Public URL for each platform |
| 3 | Poster set rendered | **18** static + **6** animated + **4** reel segments | Files present in `assets/` and matching the size table |
| 4 | College clubs signed as co-hosts | **25** | `tracker/clubs.md` with contact + confirmation |
| 5 | Ambassadors active | **15** with ≥1 attributed signup | Referral code attribution in the tracker |
| 6 | Valid submissions | **150** (floor 80) | Submission form rows passing validation |
| 7 | Daily briefs sent to the team channel | **21 of 21 days** | Message history in the group |
| 8 | Facts-sheet drift | **0** contradicting numbers | Every asset and listing cites `FACTS.md`; audited before publish |

Criterion 1 is deliberately far below the 11,000 figure in the existing master plan.
That number was written for a 31-day plan starting 2 Dec with a sponsored ₹10L pool
and a ₹1 fee. This event starts marketing on **8 Dec with 21 days left, a ₹49 fee,
a self-funded prize and 3 registrations**. 11,000 is not reachable from here, and
quoting it internally would corrupt every downstream decision. **1,500 paid is the
plan; 800 is the floor we can still call a success.**

## 4. Constraints & environment

| Constraint | Value | Source |
|---|---|---|
| Registration fee | **₹49** (`price_minor: 4900`) | Live `/hackathon/info` |
| Registration closes | **2026-12-29 23:59:59 IST** (`2026-12-29T18:29:59Z`) | Live `/hackathon/info` |
| Winners announced | **2027-01-01** | Live site |
| Prize 1 | **₹20,000 cash + 1 year** Kepler sub (₹60,000) = **₹80,000** | Live site |
| Prize 2 | **₹10,000 cash + 6 months** Kepler sub (₹30,000) = **₹40,000** | Live site |
| Prize 3 | **3 months** Kepler sub (₹15,000), no cash | Live site |
| Prize funding | **AiCharge Labs funds it directly.** No sponsor dependency | Owner answer, 8 Dec |
| Entry requirement | Public GitHub repo **+ a post on Instagram or LinkedIn** summarising the project | Live site, Judging |
| Judging criteria | Usefulness, execution, clarity | Live site |
| Runs per key | 4, plus 1 bonus run per paid referral up to the event cap | Live site |
| Tracks | Student / Solo builder / Team | Live `/hackathon/info` |
| Refunds | None once the key is sent | Live site |
| Submissions | One project per paid participant | Live site |
| Supported agents | Claude Code, Codex, Gemini CLI, OpenCode, Antigravity, Muse Code, OpenRouter, Ollama, MiniMax, Kimi, GLM | Live site |
| Team | Aswath + Bharath + Krish (Hari) | Owner answer |
| Team channel | Existing hackathon WhatsApp group (name to be confirmed after pairing) | Owner answer |
| Toolchain present | Node, Python 3.14, ffmpeg, Chrome, Playwright Chromium, Pillow, Jinja2 | Verified this session |
| Not available | WhatsApp pairing (`not_paired`), no headless-browser npm package installed | Verified this session |
| Ad budget | **₹0** | Master plan §1.2 |

**The ₹49 fee is the single biggest lever and also the biggest risk.** At ₹49 the
audience self-selects for seriousness, which is good, but a student who has never
heard of Kepler will not pay ₹49 to a link with 3 builders. Every asset therefore
has to answer "what is Kepler" and "why is this worth ₹49" before it asks for money.

## 5. Approach — chosen, with rejected alternatives and why

**Chosen: listing-first, club-led, asset-reproducible.**

Week 1 (8–14 Dec) gets the event **discoverable** — Unstop listing live, asset kit
rendered, clubs contacted. Week 2 (15–22 Dec) runs the **club and ambassador wave**
plus daily social. Week 3 (23–29 Dec) is **urgency and submission push**.

Rationale: a poster with no listing sends traffic to a page nobody trusts; a listing
with no poster gets no clicks from it. They must ship within days of each other, and
the listing is the one with an external approval gate (Unstop review), so it starts
first. College clubs are the highest-converting channel in the existing research
(§10.2) and the only one that scales without money — so they get week 1 contact and
week 2 push. Assets are rendered from HTML so a copy change means re-running one
command, not re-designing 18 posters.

**Rejected:**

- **Instagram-first.** Reels have the longest lead time and the lowest trust per
  impression. With 21 days and 3 social followers, front-loading content before the
  listing exists wastes the only scarce thing we have: time before the close date.
- **Paid ads.** No budget, and a ₹49 event with a self-funded prize cannot absorb
  a cost per acquisition.
- **Sponsor-farmed bigger prize.** Explicitly out of scope by owner decision; the
  prize is self-funded and the number is fixed.
- **Grow to 11,000.** Not reachable in 21 days from 3; chasing it would mean
  discounting the fee or spamming, both of which break compliance.
- **Figma / hand-made design.** 28 assets cannot be maintained by hand across three
  teammates; every edit would be a re-do.
- **MiniMax / one-off AI generation for the kit.** Output is not reproducible from
  the repo, drifts off-brand across 28 assets, and cannot be re-rendered when a
  number changes.

## 6. Architecture, components & data flow

```
FACTS.md  ──single source of truth──┐
                                    ├─→ listing copy   (Unstop, Devfolio, HackerEarth)
brand tokens (brand.json) ──────────┤
                                    ├─→ assets/*.html  ─→ render.mjs ─→ assets/export/*.png|mp4
                                    └─→ comms/*.md     ─→ WhatsApp daily brief
```

| Component | Responsibility | Lives at |
|---|---|---|
| **Facts sheet** | Every number: fee, prizes, dates, tracks, links. Nothing else may hard-code a number | `FACTS.md` |
| **Brand tokens** | Colours, type scale, logo paths taken from `branding.json` (`#F59E0B` accent) | `assets/brand.json` |
| **Templates** | One HTML template per format, sized to the exact export | `assets/templates/` |
| **Renderer** | Headless Chromium screenshot at fixed viewport; ffmpeg for MP4 loops | `assets/render.mjs` |
| **Exports** | PNG per platform size + MP4 loops + reel segments | `assets/export/` |
| **Listing copy** | Long-form listing text per platform, with rules and T&C | `docs/listing/` |
| **Playbooks** | Per-channel plan and calendar | `docs/playbooks/` |
| **Tracker** | Clubs, ambassadors, posts, numbers | `tracker/` |
| **Comms** | Daily brief template and the update history | `comms/` |

**Export size table (the contract the renderer must hit):**

| Format | Pixels | Used for |
|---|---|---|
| IG feed square | 1080×1080 | Instagram feed, WhatsApp forwards |
| IG feed portrait | 1080×1350 | Instagram feed (higher reach) |
| IG / WA story | 1080×1920 | Stories, status, Reels cover |
| LinkedIn feed | 1200×627 | LinkedIn post image |
| LinkedIn portrait | 1080×1350 | LinkedIn carousel / doc post |
| X / Twitter | 1600×900 | X post image |
| Reel / Short | 1080×1920, 15–30 s | Instagram Reels, YouTube Shorts |
| Animated loop | 1080×1080, 6 s MP4 | Feed autoplay, pinned post |

**Data flow for a copy change:** edit `FACTS.md` → `node assets/render.mjs` → every
PNG and MP4 in `assets/export/` is regenerated. No asset is ever edited by hand.

## 7. Failure modes & error handling

| Failure | Detected by | Response |
|---|---|---|
| Unstop review delays past 11 Dec | No live URL by 11 Dec | Publish Devfolio and HackerEarth in parallel on 9 Dec rather than waiting; Unstop goes live whenever approved |
| WhatsApp stays unpaired | `node dist/cli.js status` returns `not_paired` | Pairing needs one QR scan from the owner. Until then briefs are written to `comms/` and forwarded by hand; **the plan does not block on it** |
| Group never named | No group id recorded | Record the group name and id in `FACTS.md` immediately after pairing; every brief targets that id |
| A number changes (fee, prize, date) | Owner says so, or `/hackathon/info` differs from `FACTS.md` | `FACTS.md` changes first, then re-render, then re-publish listing. **Listings are never edited from memory** |
| Poster renders with a missing glyph | Visual check in the render output | The repo already documents that the bundled Segoe subset lacks `→` and `₹`; use `Rs ` and `-` in PDF-bound sources, and render PNGs with a web font that has both |
| Club says yes and does nothing | Zero attributed signups after 5 days | Fast-track perk is conditional on ≥3 submissions; reallocate the slot to the next club on the list |
| Submission count too low to judge | <80 on 27 Dec | Run a 48-hour "finish your build" sprint with office hours; promote a participation track |
| Prize promise hits a tax problem | CA flags GST/TDS exposure on the subscription prize | Subscriptions are already capped (1 yr / 6 mo / 3 mo) in the live table; confirm the GST treatment on the subscription component before any post calls it cash |
| Social post is required but a participant cannot post | Submission form | The live site already asks for GitHub **and** a post. Confirm with the owner whether the post is a hard gate, because Meta promotion rules limit requiring posts. **Flagged, not assumed** |

## 8. Test plan

| Success criterion | Test | Pass condition |
|---|---|---|
| 1 — registrations | Read `registered` from the API daily, logged in `tracker/metrics.md` | 1,500 by 29 Dec |
| 2 — listings | Open each URL in a logged-out browser | Page renders with prize table and live close date |
| 3 — poster set | `node assets/render.mjs --verify` | Every file in the size table exists at exact dimensions, no missing-glyph boxes |
| 4 — clubs | `tracker/clubs.md` row has contact, date contacted, status | 25 rows at `confirmed` |
| 5 — ambassadors | Referral code appears in a signup row | 15 codes with ≥1 signup |
| 6 — submissions | Form export filtered to validation pass | 150 rows |
| 7 — daily briefs | Message log in the group | 21 consecutive days |
| 8 — facts drift | `grep` for any rupee figure or date outside `FACTS.md` in `assets/` and `docs/listing/` | Zero hard-coded numbers |

**Manual checks that no script can do:** every poster read at phone size (does the
number win?), every caption read aloud once, and every listing opened on a phone
with the fee visible above the fold.

## 9. Implementation ownership & build order

**Agent implements** all files, copy, templates, renderer and tracker scaffolding.
**Owner implements** the external actions: submitting the Unstop listing, scanning
the WhatsApp QR, posting to social, and messaging clubs.

Order is chosen so that the thing with an external gate starts earliest:

1. `FACTS.md` — kill the contradictions before anything is generated from them.
2. `assets/brand.json` + templates + `render.mjs` — one poster end to end first.
3. `docs/listing/` copy for all three platforms — this unblocks the Unstop submission.
4. Owner submits Unstop; agent produces the rest of the asset kit meanwhile.
5. `tracker/` + `comms/` — clubs, ambassadors, daily brief format.
6. Playbooks and the dated calendar.
7. Ambassador pack and leaderboard mechanics.
8. Final sweep: drift check, phone-size read, listing links in every asset.

## 10. Risks, assumptions, and what would invalidate this spec

**Assumptions recorded (each is a placeholder for an answer, not a decision):**

| # | Assumption | Why it matters | If wrong |
|---|---|---|---|
| A1 | The ₹49 fee, ₹80,000 prize value and 29 Dec close are final | Every asset quotes them | All assets re-render; listing copy rewritten |
| A2 | AiCharge Labs pays the prize with no sponsor | Lets us state the prize as committed cash today | Prize copy becomes "worth up to" and loses its punch |
| A3 | The existing WhatsApp group is the team channel and can be identified after pairing | Daily briefs go there | Briefs go to a new group or by hand |
| A4 | Bharath and Krish own execution lanes and will commit to the repo | The plan assumes 3 people, not 1 | Deadlines below stretch; scope drops to week-1 critical path only |
| A5 | Approved Unstop listings go live within ~48 hours | Sets the whole week-1 calendar | Devfolio and HackerEarth carry week 1 |
| A6 | Zero ad budget | Channel plan is all organic | Paid media changes the funnel materially |
| A7 | Participants can use free model tiers to satisfy BYOM | Without a subscription the funnel halves | Needs an explicit "no subscription yet" starter path |
| A8 | The "post on Instagram or LinkedIn" is guidance, not a hard entry gate | Meta rules limit requiring posts | Submission form must not reject a missing post |
| A9 | 21 days is the whole runway | Sets every target | Earlier start would raise the target |

**Risks**

| Risk | Impact | Mitigation |
|---|---|---|
| **Not on discovery platforms** | No organic registrations at all | Listing sprint is step 3 and starts day 1; three platforms in parallel, not sequential |
| **₹49 barrier with no brand trust** | Traffic arrives, nobody pays | Every asset leads with what Kepler is and the run allowance; a 60-second "build in one minute" clip does the conversion |
| **21 days** | Any week lost is fatal | Week 1 is discovery only; no asset is built before `FACTS.md` exists |
| **Three people, one repo** | Merge conflicts, duplicated work, drift | Lane-owned folders, one branch per lane, `FACTS.md` as the only shared file with a lock rule |
| **Numbers drift between assets** | Public contradiction, trust loss | Render pipeline reads `FACTS.md`; drift grep in the test plan |
| **Submission quality** | Showcase is worthless, prize goes to a clone | Judging already covers clarity; keep the public-repo requirement and review the top 20 by hand |
| **Compliance on the required social post** | Entry rule conflicts with platform promotion policy | Flagged in §7; owner confirms whether the post is a gate |

**What would invalidate this spec:** the fee, prize or close date changing (A1); the
listing platforms rejecting the event; or the team not being available, which makes
week 1 the entire plan.

---

## Exit condition

The spec is complete only when all ten sections above are filled with concrete
content, no section contains `TBD`/`TODO`/an empty placeholder, and the user has
said "approved" in response to seeing this file. An agent may not declare the spec
complete on its own judgement. If a section cannot be filled, write the assumption
explicitly in section 10 and ask the user about it.
