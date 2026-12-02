# Kepler National Hackathon 2026-27 — Master Plan

**Event:** "Build using Kepler" — online, India-only, national, for engineering students
**Organiser:** AiCharge Labs (Kepler / KeplerCrew)
**Plan window:** Wed 2 Dec 2026 (Day 1) - Fri 1 Jan 2027 (Day 31)
**Build window opens:** Wed 9 Dec 2026 (Day 8)
**Submissions close:** Wed 30 Dec 2026 (Day 29), 23:59 IST
**Judging:** Thu 31 Dec 2026 (Day 30)
**Winners + showcase live:** Fri 1 Jan 2027 (Day 31)
**Status:** handoff-ready checklist. Every day has an owner, an artefact and a deadline.

---

## 0. How to use this document

This is the single operational document for the hackathon. It is a plan, not a
narrative: every line either assigns a task, names a deliverable, or states a
constraint that cannot be broken. Hand it to the team as-is.

| # | Section | What it answers |
|---|---|---|
| 0 | How to use | Which rules override everything |
| 1 | Locked decisions | What is already settled and must not be re-litigated |
| 2 | Roles | Who owns what lane, and what they must not touch |
| 3 | Day-by-day calendar | What happens on which day, with exit gates |
| 4 | Sponsorship | Who pays, how much, how to ask, the 60-name target list |
| 5 | Prizes and money | What we announce, when, and how it reaches winners |
| 6 | Registration and the Rs 1 fee | The commitment device, end to end |
| 7 | Kepler build work | The product work the hackathon depends on |
| 8 | Submissions and provenance | How a submission proves it was built with Kepler |
| 9 | Instagram and content engine | Every post, reel and story, with scripts |
| 10 | Channels and funnel math | Where the 10,000 come from, and the Instagram/LinkedIn/X/community playbooks plus the 31-day cross-channel calendar |
| 11 | Judging plan and rules | Who judges, on what, with what rubric |
| 12 | Compliance | GST, TDS, DPDP, platform terms, rules of the contest |
| 13 | Instrumentation | The numbers we watch, and what each one triggers |
| 14 | Risk register | What can go wrong, and the pre-agreed response |
| 15 | Platform stack and costs | What we run on, what it costs, who pays |
| 16 | Open decisions | The things still undecided, with owners and deadlines |
| 17 | Templates and checklists | Copy-paste artefacts: emails, posts, forms, contracts |

### Three hard rules that override anything else in this file

1. **No rupee is announced until it is funded.** The public prize table shows
   only money that has a signed sponsor behind it. Unsigned prizes are removed
   from the table, not softened. A hackathon that promises and cannot pay
   ends in a refund queue and a dead reputation.
2. **Nothing is built or published without the founder's go-ahead.** Design docs,
   pages, posts, emails, forms — the founder approves each before it ships.
3. **The participant's own agent subscription is the event.** Kepler is the
   thing that uses it. We are not selling model tokens and we are not shipping
   a model. If a design decision makes the participant's own Claude or Codex
   subscription the thing being consumed, that decision is wrong.

---

## 1. Locked decisions

Everything in this section was decided by the founder and is settled. Do not
re-open these in a standup. If reality forces a change, the founder changes it
in writing and this table is updated the same day.

### 1.1 Event shape

| Decision | Value | Why |
|---|---|---|
| Geography | India only, fully online | Keeps payment, tax and eligibility simple |
| Currency | INR everywhere | Sponsors are Indian; students pay Rs 1 |
| Payment rails | Razorpay | UPI first, no card friction for a Rs 1 price |
| Who can enter | Engineering students in India who already pay for an AI subscription (Claude, Codex, etc.) | The event is built on BYOM; a student without a subscription cannot participate meaningfully |
| Team size | 1 to 4 members | Big enough for ambition, small enough to judge |
| Mode | 100% online | No travel cost, no venue cost, national reach from a laptop |
| Registration fee | Rs 1, paid | A commitment device, not a revenue line |
| Where the Rs 1 goes | A dedicated prize account, separate from operating money | It is never spent on anything else |
| Build window opens | Wed 9 Dec 2026 (Day 8), same day marketing wave 2 starts | Build and marketing run in parallel, not in sequence |
| What a submission is | Public GitHub repo + a Kepler-created PR + the submission form | Repo alone proves nothing (see 1.3) |
| Instagram reel | Asked for, never collected or validated | Compliance and volume: asking is enough for reach |
| Winners announced | Fri 1 Jan 2027 | New Year, one national moment |
| Shape | 4 weeks: 1 week planning, 2 weeks marketing + build, final week build + judging | 31 days, 7-day sprints |

### 1.2 Money decisions

| Decision | Value | Why |
|---|---|---|
| Organiser cash into the prize pool | **Rs 0.** Every rupee comes from a third party | Hard founder constraint |
| Target pool | Rs 10,00,000 = Rs 7,00,000 cash + Rs 3,00,000 in-kind (face value) | The headline number if the money lands |
| Fallback pool if sponsorship fails | Rs 20,000 = Rs 10,000 first + Rs 10,000 second. **Exactly two cash winners** | A real fallback we can pay, announced as itself |
| Track-wise winners | Incentives only. No cash | Cash is scarce; the differentiation is non-cash |
| Prize routing | Sponsor pays the prize directly to the winner, or into the dedicated prize account. Never through operating money | Keeps the Rs 1 separate and the books clean |
| Paid ads | A sponsor deliverable, not an organiser expense | Zero-cash rule means no paid media from us |
| Participant data | Sold to sponsors under DPDP opt-in consent, priced into the sponsorship ask | Data is a deliverable worth real money |
| Sponsorship fee | GST-inclusive, 18% GST invoice issued to the sponsor | Sponsors need the input credit |
| The Rs 1 fee | Never counted as pool money | It is participant commitment |
| Public prize table | Only funded prizes appear | Rule 1 in section 0 |


### 1.3 Product decisions

| Decision | Value | Why |
|---|---|---|
| Agent model | BYOM (bring your own model) is primary | The participant's Claude/Codex subscription is consumed. This is the whole hook |
| Fallback access | A Rs 1 open-weight-only hackathon licence, for students with no subscription | Zero marginal token cost, because every paid Kepler tier is open-weight-only |
| Fallback licence GST | ~Rs 1,866 total for 11,000 licences (Rs 1 supply value) | Versus ~Rs 43,200 GST per recipient for a 12-month free licence at Rs 20,000/mo. The Rs 1 route is 23x cheaper on tax |
| Kepler build | Production build plus a `hackathon` mode flag | A separate build for the event would fork the product; a flag ships to real users |
| **Windows BYOM auth** | **Highest-risk W0 blocker.** `kepler-claude-auth.sh` is Linux-only | If Windows auth fails, ~70% of the Indian student audience cannot participate. Fallback matrix in 7.4 |
| Public agent matrix | Claude and Codex only. Antigravity excluded | Antigravity integration is unverified. Never promise what is untested |
| Proof of Kepler use | A Kepler-created PR, marked so one GitHub API call verifies it | A repo link proves nothing; `GET /repos/{owner}/{repo}/pulls` proves provenance |

### 1.4 Channel and platform decisions

| Decision | Value | Why |
|---|---|---|
| Main listing | Unstop | 2,540+ hackathons, 32M+ users, built-in registration and payment |
| Own site | Yes — dedicated hackathon site | Sponsor logo wall, prize table, live leaderboard, sponsor deliverable pages |
| Second platform | Devfolio | Developer audience overlaps with the Kepler buyer |
| Community channels | LinkedIn, Discord, Telegram | Cheap reach, high intent |
| Instagram | A new dedicated hackathon account; Kepler account reshares | A dedicated account owns the hashtag and the follower list |
| Instagram automation | None available. Human posts manually | The Instagram MCP session is not connected (`session.present: false`) |
| Reels | Asked of participants, never collected or validated | Volume and compliance |
| Showcasing | A public showcase site of the best builds, live after judging | The sales asset and the SEO asset |
| Government / incubator tie-in | Stretch goal | Not in the critical path |

### 1.5 Prize types — all four are in play

1. **Cash** — the headline, funded by sponsors, routed straight to winners.
2. **Kepler Certified badge + certificate + showcase slot** — for the top 50 and the
   three overall winners. This is the badge a student puts on LinkedIn, and the
   thing a hiring sponsor recognises.
3. **Tool / credit vouchers** — from infra and platform sponsors. Worth face
   value in the pool table, but delivered by the sponsor, not by us.
4. **Kepler licence** — top 50 get one month, top 3 get twelve months, of a paid
   Kepler plan. One month of open-weight-only costs us nothing in tokens.

---

## 2. Roles

Four lanes. Three or four people, one lane each, founder covers two.

| Lane | Owner | Owns | Does NOT own |
|---|---|---|---|
| **FO** — Founder and Sponsor | [FOUNDER] | Every money commitment. Sponsorship pipeline. Sponsor deliverables. Final prize table. All external approval | Code, posts, participant support |
| **EN** — Engineering and Kepler | [ENG] | Kepler hackathon mode, Windows BYOM auth, licence issuance at scale, PR marker and verifier, telemetry endpoints, own site | Sponsorship emails, judging |
| **MK** — Marketing and Content | [MKT] | Instagram account and calendar, reels, stories, all channel posts, ambassador programme, community channels, launch content | Kepler code, judging panel |
| **OPS** — Ops and Participants | [OPS] | Registration and the Rs 1 flow, support inbox, Discord/Telegram, submission intake, judging logistics, certificates, compliance paperwork | Sponsor contracts, Kepler code |

### Five standing rules

1. **The founder makes every money commitment.** No lane may promise cash,
   credits, licences or ads to anyone without founder sign-off. Sponsorship
   emails go out with founder approval, every batch.
2. **A 15-minute standup at 10:00 IST daily.** Fixed agenda: what shipped
   yesterday, what blocks today, what needs the founder. No round-robin.
3. **One tracker sheet, five tabs.** `Sponsors`, `Judges`, `Ambassadors`,
   `Platforms`, `Compliance`. One row per entity, one column per field
   defined in section 17. The tracker is the single source of truth.
4. **The founder approves before anything ships.** Pages, posts, emails, forms,
   rules documents, prize tables.
5. **The calendar wins for *what happens*. The tracker wins for *what is true*.**
   When they disagree, the tracker is right and the calendar is corrected the
   same day. Gaps are reported at standup, never smoothed over.

---

## 3. Day-by-day calendar

One row per day. `Artefact` is the thing that exists at the end of the day —
a document, a page, a post, a script, a number. A day with no artefact is a
day that did not happen.

**Week shape**

| Week | Days | Dates | Purpose | Exit gate |
|---|---|---|---|---|
| W0 | 1-7 | Wed 2 Dec - Tue 8 Dec | Build the machine; start the money | Five checkboxes, all green |
| W1 | 8-14 | Wed 9 Dec - Tue 15 Dec | Launch, first registrations, first sponsor meetings | 500 paid registrations, Rs 1L committed |
| W2 | 15-21 | Wed 16 Dec - Tue 22 Dec | Peak marketing, campus wave, sponsor close | 3,000 paid, Rs 3L committed |
| W3 | 22-29 | Wed 23 Dec - Wed 30 Dec | Build support, submission intake, judging prep | 800 submissions, judging panel locked |
| W4 | 30-31 | Thu 31 Dec - Fri 1 Jan | Judge, decide, announce, ship the showcase | Winners public |

---

### W0 — Day 1 to Day 7 (Wed 2 Dec - Tue 8 Dec)

Nothing goes public in W0 except a single teaser. The job of W0 is to make
the money and the product real, so that the public launch on Day 8 has
something behind it.

| Day | Date | Lane | Task | Artefact | Deadline |
|---|---|---|---|---|---|
| 1 | Wed 2 Dec | FO | Open the sponsorship pipeline. Build the 60-name target list across segments A-F. Draft the 3-line sponsorship ask. | `Sponsors` tracker tab with 60 rows, segment + contact role + email source | Day 3 |
| 1 | Wed 2 Dec | EN | Stand up Kepler hackathon mode behind a flag. It changes defaults, not architecture. | Feature flag + a build that boots with `HACKATHON=1` | Day 5 |
| 1 | Wed 2 Dec | OPS | Create the dedicated prize bank account (a second Razorpay account or a separate ledger). It never mixes with operating money. | Written account policy, 1 page | Day 4 |
| 2 | Thu 3 Dec | FO | Send wave 1 of cold emails (12 named sponsors, segment A + B). Use the script in 17.2. | 12 sent, replies tracked in `Sponsors` | Day 2 EOD |
| 2 | Thu 3 Dec | MK | Create the Instagram hackathon account and the handle. Post nothing yet. Design the 3 visual templates (announcement, tutorial, results). | IG account live + 3 Canva templates | Day 4 |
| 2 | Thu 3 Dec | EN | **Windows BYOM auth.** Port or shim `kepler-claude-auth.sh` for Windows, or ship a documented manual auth path. | A Windows machine completes a BYOM Claude auth end to end | Day 6 |
| 3 | Fri 4 Dec | FO | Founder reviews the ask and the list. Signs off the exact sponsorship pitch and the tier pricing. | One-page pitch PDF, approved | Day 3 EOD |
| 3 | Fri 4 Dec | OPS | Build the registration form and the Rs 1 Razorpay payment link. One form, one payment. | Payment link live in test mode | Day 5 |
| 4 | Sat 5 Dec | MK | Write the announcement reel script, the 6-story sequence, and the launch thread. Everything is queued, not posted. | Content pack v1 in the content tracker | Day 5 |
| 4 | Sat 5 Dec | EN | Implement the PR marker. Kepler writes a marked PR that a single GitHub API call can verify. | Marker spec + a verifier script that returns pass/fail on a real repo | Day 7 |
| 5 | Sun 6 Dec | FO | Send wave 2 of cold emails (14 sponsors, segment C + D). Follow up wave 1. | 14 sent + 12 follow-ups | Day 5 EOD |
| 5 | Sun 6 Dec | EN | Licence issuance at scale. One call issues N hackathon licences to N participants. Includes a bulk-revoke path. | Issuance endpoint + a test that issues 100 in one run | Day 7 |
| 5 | Sun 6 Dec | OPS | Build the submission form. It asks for repo URL, PR URL, a 3-line pitch, a demo link, and the optional reel tag. | Form live in draft, tested with 3 fake submissions | Day 7 |
| 6 | Mon 7 Dec | MK | Recruit 25 ambassadors. College technical cells and creators. Each gets a toolkit. | 25 ambassador agreements + toolkit | Day 7 EOD |
| 6 | Mon 7 Dec | EN | Telemetry: expose the first-run signal. A participant's first successful Kepler run is the leading indicator of real activation. | `/api/cycle-stats` style endpoint + a daily count query | Day 7 |
| 7 | Tue 8 Dec | ALL | **W0 exit gate.** No launch until all five are green. | Written gate decision | Day 7 EOD |
| 7 | Tue 8 Dec | FO | Sponsor go/no-go. If committed cash >= Rs 3,00,000, plan the funded pool. Below that, plan the cashless pool (Rs 20,000). | The number, in writing | Day 7 EOD |

**W0 exit gate — all five must be green**

- [ ] Windows BYOM works, or the public agent matrix honestly excludes Windows
      and says so on the site.
- [ ] PR marker + verifier pass on a real repo, end to end.
- [ ] Rs 1 payment completes end to end into the dedicated prize account.
- [ ] The hackathon site is live (landing, prize table, register button).
- [ ] The gate decision is written: funded pool vs cashless pool.

If any box is red on Day 7, the launch slips one day, not one week. The
calendar has slack on Days 8-9 for exactly this.

---

### W1 — Day 8 to Day 14 (Wed 9 Dec - Tue 15 Dec)

Launch week. Registration opens Day 8. The marketing wave is the whole job
this week, and the sponsor pipeline keeps running underneath it.

| Day | Date | Lane | Task | Artefact | Deadline |
|---|---|---|---|---|---|
| 8 | Wed 9 Dec | MK | **Launch.** Registration live. Announcement reel + 6-story sequence + thread + LinkedIn + Discord + Telegram. Kepler account reshares. | Launch content live on 7 channels | Day 8, 11:00 IST |
| 8 | Wed 9 Dec | EN | Build window opens. Kepler hackathon mode on for registered participants. Licence auto-issued on payment. | First 50 licences issued | Day 8 EOD |
| 8 | Wed 9 Dec | FO | Sponsor wave 3: 14 sponsors, segment E + F (hackathon platforms and college cells). These are the fastest closers. | 14 sent | Day 8 EOD |
| 9 | Thu 10 Dec | MK | "Zero to first Kepler run" tutorial reel. The single most important piece of content: it removes the number one objection (setup complexity). | 60-second reel, published | Day 9 EOD |
| 9 | Thu 10 Dec | OPS | Support inbox live. Response SLA: under 12 hours on weekdays. A pinned FAQ answers the top 10 questions. | FAQ page + inbox | Day 9 EOD |
| 9 | Thu 10 Dec | EN | Instrument the funnel. Form starts, payments, installs, auths, first runs, PRs. One dashboard, updated daily. | Funnel dashboard v1 | Day 10 |
| 10 | Fri 11 Dec | FO | First sponsor meetings (3 × 30 min). Use the deck in 17.3. Never quote a prize number before money is committed. | 3 meetings booked + 3 notes | Day 10 EOD |
| 10 | Fri 11 Dec | MK | Campus wave 1: 10 college technical cells. They post, we amplify. They get the toolkit and a co-host badge. | 10 posts live | Day 11 |
| 11 | Sat 12 Dec | MK | **Weekend story blitz.** Three stories a day for two days. Behind-the-build, agent comparison, setup tip. | 6 stories | Day 12 EOD |
| 11 | Sat 12 Dec | FO | Sponsor follow-up wave 1. Call, do not email, anyone who opened but did not reply. | 8 calls logged | Day 12 EOD |
| 12 | Sun 13 Dec | FO | **Escalation checkpoint.** If committed cash < Rs 1,00,000, escalate: convert the Rs 3L in-kind target to face value and start recruiting a Title sponsor for a named track. | Written escalation note + updated pool plan | Day 12 EOD |
| 12 | Sun 13 Dec | OPS | Teaser drop on the Kepler's own Discord: "you will need your own Claude subscription." This qualifies the audience before the fee. | Discord announcement | Day 12 |
| 13 | Mon 14 Dec | MK | Second tutorial reel: "build your first app with Kepler in 10 minutes." Real screen recording, no slides. | Reel published | Day 13 EOD |
| 13 | Mon 14 Dec | EN | Ship a public demo app built with Kepler. It becomes the reference the community clones and the thing judges compare against. | `kepler-demo` repo, public | Day 14 |
| 14 | Tue 15 Dec | ALL | **W1 exit gate.** | Written gate decision | Day 14 EOD |
| 14 | Tue 15 Dec | FO | W1 numbers: paid registrations, committed cash, pipeline value. Publish the number internally only. | The three numbers | Day 14 EOD |

**W1 exit gate**

- [ ] 500 paid registrations (Rs 500 collected to the prize account).
- [ ] Rs 1,00,000 of sponsor cash committed in writing.
- [ ] 25 ambassadors activated (at least 8 have posted).
- [ ] Support SLA held: no ticket older than 12 hours.

---

### W2 — Day 15 to Day 21 (Wed 16 Dec - Tue 22 Dec)

Peak marketing week. This is where 10,000 participants is won or lost.
Expect the registrations to be lumpy: a reel can add 900 in a day, then two
quiet days follow. Do not read a quiet day as failure.

| Day | Date | Lane | Task | Artefact | Deadline |
|---|---|---|---|---|---|
| 15 | Wed 16 Dec | MK | **Wave 3 push.** Three reels in one week, spaced Tue/Thu/Sat. Reel topics: what Kepler is, who it is for, what shipped in the last 24 hours of real user builds. | 3 reels published | Day 18 |
| 15 | Wed 16 Dec | FO | Sponsor wave 4: 12 sponsors, the "named budget" companies. Ask with a specific number attached. | 12 sent | Day 15 EOD |
| 16 | Thu 17 Dec | MK | Campus wave 2: 20 more cells. Push the "ambassador leaderboard" (cells ranked by signups). | 20 posts live | Day 17 |
| 16 | Thu 17 Dec | EN | Ship the showcase site skeleton. It must be able to show a single project page before submissions exist. | Showcase site up, one dummy project | Day 18 |
| 17 | Fri 18 Dec | FO | Sponsor meeting round 2. Bring the pipeline number and the exact gap: "we have X, we need Y, here is what your money buys." | 3 meetings + a revised pool plan | Day 18 |
| 17 | Fri 18 Dec | OPS | Add the Unstop listing. Unstop gives reach and payment handling. | Listing live | Day 19 |
| 18 | Sat 19 Dec | MK | Instagram **collaboration post** with a Kepler community creator. A collab is worth more reach than our own post. | Collab reel | Day 19 EOD |
| 18 | Sat 19 Dec | EN | Kepler v0.9 release during the hackathon. Release notes written for students, not engineers. | Public release + changelog | Day 18 |
| 19 | Sun 20 Dec | MK | Story series: "How 10 of you are using Kepler right now." Pull real build screenshots. | 5 stories | Day 20 EOD |
| 19 | Sun 20 Dec | FO | Sponsor wave 5: the in-kind segment. Ask for credits and licences as the deliverable instead of cash. Every rupee of face value here protects the cash number. | 10 asks | Day 20 EOD |
| 20 | Mon 21 Dec | FO | **Pool-vs-target checkpoint.** Re-cut the prize table against committed money. Any prize not funded by Day 21 comes off the table. | Revised, honest prize table | Day 21 |
| 20 | Mon 21 Dec | MK | LinkedIn push: 5 posts from founder + team + ambassador mix. A founder post about a student build outperforms an org post. | 5 posts | Day 21 |
| 21 | Tue 22 Dec | ALL | **W2 exit gate.** | Written gate decision | Day 21 EOD |
| 21 | Tue 22 Dec | FO | W2 numbers and the funding gap, in writing. | The numbers | Day 21 EOD |

**W2 exit gate**

- [ ] 3,000 paid registrations.
- [ ] Rs 3,00,000 committed in cash or face-value in-kind.
- [ ] Unstop listing live and carrying registrations.
- [ ] A prize table that matches committed money exactly. No aspirational rows.

---

### W3 — Day 22 to Day 29 (Wed 23 Dec - Wed 30 Dec)

Submission and judging week. Marketing keeps running at reduced weight
(Dec 24-26 is the Indian campus holiday period — Christmas and the 26th.
Expect registration to dip 40-50% on Days 24-26. Plan for it, do not panic
about it, and push the volume on Days 22-23 and 27-28).

| Day | Date | Lane | Task | Artefact | Deadline |
|---|---|---|---|---|---|
| 22 | Wed 23 Dec | OPS | **Submission week opens.** Announce the closing time everywhere: Wed 30 Dec 23:59 IST. | Rules page + all channel posts | Day 22 EOD |
| 22 | Wed 23 Dec | MK | Urgency campaign. "Two weeks left." Countdown stickers on every story. | 4 stories + 1 reel | Day 23 |
| 22 | Wed 23 Dec | EN | Submission validator. It checks: repo public, PR exists, PR carries the Kepler marker, PR was created by the Kepler app. | Validator CLI + a run over all current submissions | Day 24 |
| 23 | Thu 24 Dec | FO | **Lock the judging panel.** 5 judges, signed, briefed, conflict-of-interest cleared. No panel locked on Dec 30. | Panel + signed declarations | Day 23 EOD |
| 23 | Thu 24 Dec | MK | Last big reel before the holidays. "Ship it. Two weeks." | Reel | Day 24 EOD |
| 24 | Fri 25 Dec | OPS | Support marathon: every participant who started but has not run Kepler gets a personal nudge. Personal, not broadcast. | Nudge list + log | Day 25 EOD |
| 24 | Fri 25 Dec | FO | Close the remaining cash gap. This is the last comfortable week for a cash sponsor. | Signed LOI or a written no | Day 24 EOD |
| 25 | Sat 26 Dec | MK | Holiday week content. Light. 2 stories. A "still building" clip. | 2 stories | Day 26 |
| 25 | Sat 26 Dec | OPS | Submission triage begins. Run the validator on every submission received so far. | First validation report | Day 27 |
| 26 | Sun 27 Dec | FO | **Final prize decision.** Confirm in writing every prize and its funding source. Signed sponsor confirmations for each. | Prize funding confirmation sheet | Day 27 EOD |
| 26 | Sun 27 Dec | OPS | Judge briefing pack sent to all 5 judges: rubric, Kepler context, what "good" looks like, the conflict form. | Briefing pack | Day 27 |
| 27 | Mon 28 Dec | FO | **Final table rule.** Any prize without a signed funding confirmation comes off the public table. Publish the final table exactly as funded. | The published table | Day 28 |
| 27 | Mon 28 Dec | OPS | Pre-scoring: every valid submission gets a first-pass score from each judge. | Pre-score sheet complete | Day 29 |
| 28 | Tue 29 Dec | MK | Final countdown. "48 hours." Then "24 hours." | 2 posts | Day 29 |
| 28 | Tue 29 Dec | OPS | Submission freeze dry run. 23:59 IST, the form closes, the validator runs over the whole set, and the report is checked by hand. | Dry-run report | Day 29 |
| 29 | Wed 30 Dec | OPS | **Submissions close 23:59 IST.** Form closed. Validator run over every submission. Cheating and duplicate checks applied (see 8.4). | Final validated submission set | Day 29, 23:59 IST |
| 29 | Wed 30 Dec | EN | Judge the tracked run: how many participants used Kepler, how many PRs, how many distinct repos. These numbers are the sales story. | The tracked-run report | Day 29 EOD |
| 29 | Wed 30 Dec | MK | Tease Day 31: "Winners announced tomorrow, New Year's Day." | 1 post + 3 stories | Day 29 EOD |

---

### W4 — Day 30 to Day 31 (Thu 31 Dec - Fri 1 Jan)

Two days. Everything before this was preparation.

| Day | Date | Lane | Task | Artefact | Deadline |
|---|---|---|---|---|---|
| 30 | Thu 31 Dec | ALL | **Judging.** Judges score independently, then a 45-minute panel call resolves disagreements. The founder does not overrule a panel without recording why. | Scored shortlist + panel notes | Day 30, 16:00 IST |
| 30 | Thu 31 Dec | OPS | Verify the winning repos one more time. Open each PR. Confirm the marker. Confirm the build actually runs. | Verification report on the top 10 | Day 30, 17:00 IST |
| 30 | Thu 31 Dec | FO | Confirm prize money has physically moved or is scheduled to move. Direct sponsor-to-winner payments are sent today. | Payment confirmations | Day 30, 18:00 IST |
| 30 | Thu 31 Dec | OPS | Prepare the announcement pack: winners poster, per-winner certificate, per-winner social copy, sponsor thank-you copy, showcase pages. All drafted and awaiting founder approval. | Announcement pack | Day 30 EOD |
| 31 | Fri 1 Jan | MK | **New Year reveal.** One carousel post with the winners. One reel per winner (3). Stories all day. The Kepler account reshares. | Winners live | Day 31, 12:00 IST |
| 31 | Fri 1 Jan | OPS | **Showcase site live.** Every shortlisted project gets a page. The best builds are the sales asset and the SEO asset. | Showcase site public | Day 31, 15:00 IST |
| 31 | Fri 1 Jan | FO | Sponsor thank-you posts. Each sponsor gets their deliverables and their own name on the winners post. | 6 sponsor posts published | Day 31, 18:00 IST |
| 31 | Fri 1 Jan | OPS | Payouts processed. Certificates issued. Kepler Certified badges emailed to the top 50. | Payout confirmations + 50 badges | Day 31, 20:00 IST |
| 31 | Fri 1 Jan | ALL | **Post-mortem within 48 hours.** Funnel numbers, cost per registration, what worked, what failed, and the recommendation for the next Kepler hackathon. | One-page post-mortem | 2 Jan 2027 |

---

## 4. Sponsorship

### 4.1 Why a sponsor says yes

Under BYOM the sponsor cannot buy model credits - participants burn their own
subscription. So a sponsor buys one of four things:

1. **Hiring access** - thousands of engineering students who shipped something
   in 21 days, with a public repo and a consented email.
2. **Adoption of their tool** - their product inside the real build workflow of
   every participant, with the adoption number reported back.
3. **Brand against a technical audience** - a hackathon win beats an impression
   with an engineer.
4. **A finished event** - they write a cheque instead of building an event.

### 4.2 Tiers

All amounts GST-inclusive. One invoice, one number.

| Tier | Cash (INR) | What they get | Slots |
|---|---|---|---|
| **Title** | 3,00,000 | Event name, logo on site + winners post, named track, a slot in the announcement reel, first look at the participant list, 3-month Kepler licence for their team | 1 |
| **Gold** | 1,50,000 | Logo wall, logo in the announcement reel, a funded track prize, a dedicated showcase page, participant list, 1-month Kepler licence | 2 |
| **Silver** | 25,000 | Logo wall, a funded track prize, 1 showcase slot, 1-month Kepler licence for one engineer | 4 |
| **Infra / Tool (in-kind)** | 0 | Their product in the build window for every participant, a funded track prize at face value, a sponsor-branded track | 6 |
| **Community partner** | 0 | Name on the community channels, co-host badge, one social post, their tool in the tool kit | 15 |

**What every paying tier gets, defined once:** participant list (name, email,
college, year, GitHub handle, agent used, repo) sold under the DPDP consent
captured at registration; the adoption number measured from Kepler telemetry;
a public showcase page per project; and Kepler's reach.

**Realistic ceiling with no track record: Rs 2,50,000-3,50,000 cash +
Rs 3,00,000 in-kind face value, signed by 16 December.** The fallback is
Rs 20,000 with two honest cash winners plus a full non-cash prize table -
many Rs 16,000 student-chapter events do exactly that.

### 4.3 Outreach

| Wave | Day | Who | Count |
|---|---|---|---|
| 1 | 2 | Segment B + E (tools with credits, platforms) | 12 |
| 2 | 5 | Segment C + D (IT services, Indian AI) | 14 |
| 3 | 8 | Segment E + F (platforms, college cells) | 14 |
| 4 | 15 | Named-budget companies, ask carries a number | 12 |
| 5 | 19 | In-kind asks, segment B | 10 |

- **Follow-up:** anyone who opened and did not reply gets a **phone call** on
  Day 11 and Day 17. Not another email.
- **Escalation (Day 13):** if committed cash is under Rs 1,00,000, convert the
  ask from "sponsor the pool" to "sponsor one named track". A named track at
  Rs 50,000 is a far easier yes than Rs 3,00,000.

### 4.4 The cold email skeleton

> **Subject:** [Company] x Kepler National Hackathon - Indian engineering students building with their own AI subscription
>
> Hi [Name/team],
>
> We are running **Build using Kepler**, a 21-day online national hackathon for
> engineering students across India, 9-30 December 2026.
>
> The difference: participants get no free API credits. They plug in the Claude
> or Codex subscription **they already pay for** and build with Kepler, an SDLC
> automation engine that runs on their own machine.
>
> Why [Company] should care:
> - Students who already pay for AI tools, shipping in 21 days, with public repos
> - Real adoption measured during the build - not impressions
> - [segment line: hiring pipeline / tool adoption / brand against engineers / a ready-made event]
>
> We are looking for [Rs X] to fund [a named prize / a track]. That is what a
> participant sees on the winners page.
>
> Attached is a one-pager with deliverables and numbers. Happy to do a
> 20-minute call this week.
>
> [FOUNDER] - AiCharge Labs

**Six segment lines**

| Segment | Line |
|---|---|
| A. Hiring-track Indian SaaS | You get a pre-filtered engineering pipeline: students who shipped in 21 days, with repos and GitHub handles, consented for exactly this |
| B. Global dev-tool / infra | Your product is in the build window for every participant, inside the exact workflow a team would use. We report the adoption number |
| C. Big tech / IT services campus | You already run campus programmes. This one is fully online, national, and costs a sponsorship fee instead of a campus team. The participant list is the deliverable |
| D. Indian AI startups | You are the audience. Indian students building with AI, on their own subscriptions |
| E. Hackathon platforms | Our event is designed to be hosted on your platform. We bring the prize money, the content engine and the participants |
| F. College technical cells | Co-host a national event with your cell, keep your name on it, get your participants in front of sponsors. Rs 10,000-25,000 |

### 4.5 The one-page contract terms

1. Fee is **GST-inclusive**; GST invoice within 7 days of signature; payment
   within 15 days.
2. Prize funding is paid by the sponsor or into the dedicated prize account
   within 7 days of the winners announcement. Never from operating money.
3. Deliverables are the 4.2 list with counts and deadlines; we report the
   delivery numbers within 7 days of the winners announcement.
4. Category exclusivity only, and only at Title tier, defined in the annexure.
5. Logo placement approved once by the sponsor; we do not modify it after.
6. Content with a sponsor is branded content and disclosed. No content ever
   requires a participant to share, repost or tag.
7. Participant data only as consented; the sponsor takes its own data-fiduciary
   obligations.
8. If the event moves, the fee moves with it or is refunded in 15 days. The Rs
   1 is always refundable on request before submissions close.
9. We publish the prize table only as funded. A logo does not guarantee a number.
10. Either side may withdraw before the winners announcement; undelivered cash
    is refunded, undelivered deliverables are removed.

### 4.6 Rules of the outreach

- Never quote a prize number before the money is committed.
- Never offer model API credits - under BYOM there are none.
- Never offer a 12-month free licence as a prize. Use the Rs 1 open-weight-only
  hackathon licence or one month of a paid plan.
- Send a one-pager, not a PDF deck. A cold sponsor will not open a deck.
- Never accept "let's have a call and then decide" without a named approver and
  a date on the call.
- NVIDIA refuses student-organiser sponsorship proposals. Do not spend a slot.
- OpenAI pays prizes in OpenAI credit, worth nothing under BYOM. Treat them as a
  reach partner, not a cash sponsor.

### 4.7 Government, CSR and grant routes (stretch, not critical path)

These do not close inside 30 days. Start on Day 1 anyway, because a grant that
lands in 2027 pays for the next Kepler event.

| Route | Size | Window | Note |
|---|---|---|---|
| CSR under s.135(1)(f) read with Schedule VII | Rs 5L-25L | 60-120 days | A national technical event with a student beneficiary is textbook Schedule VII. The sponsor gets CSR credit, not marketing - a different buyer |
| NIDHI-PRAYAS | Up to Rs 10,00,000 | Rolling | We are a startup. Difficult but possible |
| AISFS / IndiaAI Innovation Centre | Prototype-stage grants | Periodic calls | Relevant only if Kepler registers as a DPIIT entity |
| AI Kaushal / Skilling India | National skilling mission | With MSDE / state skill bodies | "We trained 10,000 students to use AI coding agents" is a strong skilling narrative |
| State startup cells | Travel grants, incubators, credits | 30-90 days | Most approachable. Ask for a grant + a logo, not cash |

**Start on Day 1:** the CSR conversation, framed as education and vocational
training for engineering students, with a named CSR lead at one mid-size or
large listed company. Money no marketing team is competing for.

### 4.8 The 60-name target list

Ordered by segment. Every row is a real prospect with a named budget-holder
role. **Email addresses marked "route via" have no verified public address -
find the person on LinkedIn, then find their email, or approach them through
the Devfolio/HackerEarth/Unstop listing.** Do not guess an email format and
send to it; a bounced email to a company poisons the domain for the other
sponsors we email from it.

| # | Company | Seg | Contact role | Email | Expected cash (INR) | Note |
|---|---|---|---|---|---|---|
| 1 | Razorpay | A | Head of TA / University Relations | route via Devfolio listing | 1,50,000-3,00,000 | Runs the Razorpay AI Buildathon (online, student-only, 5 tracks, PPI + 6/12-mo internship at 75k/mo). Buys hiring pipeline. Title/Gold prospect |
| 2 | Zoho | A | Head of DevRel / Developer Community Program | hello@zoho.com | 25,000-50,000 | Zoho Developer Community Hackathon 2025 (USD 1,000 prizes + merch). Buys developer-community brand. Silver |
| 3 | Postman | A | Head of DevRel / Innovation Lab | route via Devfolio listing | 50,000-1,50,000 | Postman API Hackathon at BITS Pilani, 5,500+ submissions. Buys API adoption. Silver/Gold |
| 4 | BrowserStack | A | Head of DevRel / India Marketing Lead | support@browserstack.com | 50,000-1,50,000 | Platinum sponsor QonfX Bengaluru + London; runs Breakpoint 2026. Buys testing-layer adoption |
| 5 | Freshworks | A | Head of DevRel / Campus Program Manager | support@freshworks.com | 25,000-1,50,000 | Freshworks hackathon 2023/2025 (internal, 188 teams). Student events unverified. Needs new budget approval |
| 6 | Chargebee | A | Head of DevRel / Growth Marketing Lead | support@chargebee.com | 25,000-75,000 | No verified India hackathon. Buys billing-API adoption in student SaaS builds. Silver, cold |
| 7 | Hasura | A | Head of DevRel / Head of Community | route via Devfolio listing | 25,000-75,000 | Strong India GTM + GraphQL student community. Buys backend adoption. Silver, cold |
| 8 | Flipkart | A | Head of Campus Hiring / GRiD Program | careers@flipkart.com | 1,50,000-3,00,000 | GRiD + Girls Wanna Code, college-gated. Buys hiring from an open-national list. Title/Gold |
| 9 | Meesho | A | Campus Program Manager | route via Devfolio listing | 50,000-1,50,000 | Meesho DICE, partner institutes. Buys hiring reach. Gold |
| 10 | Swiggy | A | Head of Campus Recruitment / Talent Brand | route via Devfolio listing | 25,000-75,000 | Campus hiring sprints. Buys hiring funnel. Silver |
| 11 | Zomato | A | Campus Program Manager | careers@zomato.com | 25,000-75,000 | Campus hiring programs. Buys brand + hiring. Silver |
| 12 | Nykaa | A | Head of TA / FemTech Program Lead | route via Devfolio listing | 25,000-75,000 | Women-in-tech programs. Buys diversity-hiring brand. Silver |
| 13 | PhonePe | A | Head of Campus Hiring | route via Devfolio listing | 50,000-1,50,000 | Developer/campus programs. Buys hiring. Gold |
| 14 | Paytm | A | Head of Campus Recruitment | route via Devfolio listing | 25,000-75,000 | College-relationship programs. Buys hiring. Silver |
| 15 | Bajaj Finserv | A | Head of Campus Hiring / Brand Lead | route via Devfolio listing | 25,000-75,000 | HackRx (Rs 2,35,000 pool). Buys fintech-track brand + hiring. Silver |
| 16 | Turing | A | Head of TA / Global Head of University Hiring | route via Devfolio listing | 25,000-75,000 | No India hackathon record. Buys a pre-screened AI-engineering pipeline. Silver |
| 17 | GitHub | B | Head of DevRel, APAC / India DevRel Lead | support@github.com | 50,000-1,50,000 | GitHub Education + India office. Likely pays credits, not cash. Buys brand + adoption |
| 18 | Atlassian | B | India DevRel Lead / Campus Program Manager | support@atlassian.com | 50,000-1,50,000 | Runs Atlassian Hackathons. India cash unverified. Likely credits |
| 19 | Cloudflare | B | Developer Advocate Lead, India | support@cloudflare.com | 0-1,50,000 | Sponsors Bharat Builds Tour. Tends to pay credits, not cash. In-kind slot |
| 20 | Vercel | B | Developer Advocate / DevRel Lead | support@vercel.com | 0 | No verified India cash hackathon. In-kind slot. Deployment adoption |
| 21 | Linear | B | Head of Community | hello@linear.app | 0-50,000 | No verified India cash hackathon. In-kind slot |
| 22 | Figma | B | Brand / Developer Relations Lead | press@figma.com | 0-50,000 | Figma education program. In-kind slot |
| 23 | Docker | B | Head of DevRel, India | support@docker.com | 0-50,000 | Docker Student Innovator program. In-kind slot |
| 24 | MongoDB Atlas | B | DevRel / Student Programs Lead | support@mongodb.com | 0-75,000 | MongoDB Student Club + Atlas credits in India. In-kind slot |
| 25 | Sentry | B | Head of DevRel | support@sentry.io | 0-50,000 | Sentry Student/OSS program. In-kind slot |
| 26 | PostHog | B | Head of Community / DevRel | hey@posthog.com | 0-50,000 | Open-source analytics, strong student affinity. In-kind slot |
| 27 | Twilio | B | DevRel / Program Manager, India | support@twilio.com | 0-75,000 | Free tier + student credits. In-kind slot |
| 28 | Clerk | B | Head of DevRel / Growth | route via Devfolio listing | 0-50,000 | Auth for AI apps. Strong student/dev-tool fit. In-kind slot |
| 29 | TCS | C | Global Head of TA / University Relationship Manager | route via Devfolio listing | 50,000-1,50,000 | CodeVita S14 R1 11-12 Dec 2026, R2 8-9 Jan 2027, USD 20,000 top 3 + job offers; TCS HackQuest. Named budget |
| 30 | Infosys | C | Head of Campus Hiring / Innovation Program Lead | route via Devfolio listing | 50,000-1,50,000 | HackWithInfy 2026 (~Rs 5,50,000 + job offers); co-hosts ACM-W NariYukti Jan 2026 and Jan 2027. Named budget |

| 31 | Cognizant | C | Campus Program Manager / Technoverse Program Lead | route via Devfolio listing | 50,000-1,50,000 | Technoverse 11-12 Dec 2026 + April 2027, partner colleges only. New budget |
| 32 | Wipro | C | Campus Program Manager | route via Devfolio listing | 25,000-75,000 | Wipro Next campus programs. Silver |
| 33 | HCLTech | C | Campus Program Manager | route via Devfolio listing | 25,000-75,000 | Campus programs. Silver |
| 34 | Tech Mahindra | C | University Relationship Manager | route via Devfolio listing | 25,000-75,000 | Campus hiring + The Great Indian Hackathon series (unverified for cash/2026). Silver |
| 35 | LTIMindtree | C | Campus Program Manager | route via Devfolio listing | 25,000-75,000 | LTIMindtree Sparkathon (unverified). Silver |
| 36 | Capgemini | C | Campus Recruiting Lead / Innovation Program Lead | route via Devfolio listing | 25,000-75,000 | Capgemini campus hackathon series (unverified). Silver |
| 37 | Accenture | C | India Campus Recruiting Lead / Innovation Challenge Lead | route via Devfolio listing | 50,000-1,50,000 | Accenture Innovation Challenge 2026 with Rs 3,00,000 prizes. Gold |
| 38 | Deloitte | C | HR Director, Early Careers / Innovation Program Lead | route via Devfolio listing | 50,000-1,50,000 | India hackathon page reachable, prize details unverified. Gold |
| 39 | EY | C | Campus Recruitment Lead / Brand Lead | route via Devfolio listing | 50,000-1,50,000 | EY Techathon prizes Rs 3,00,000 / 2,00,000 (secondary source). Gold |
| 40 | IBM | C | Developer Advocate Lead, India / University Program Lead | route via Devfolio listing | 50,000-1,50,000 | IBM x UNSA AI Hackathon top prize USD 250. Silver/Gold |
| 41 | Cisco | C | Program Manager, Skills and Innovation, India | support@cisco.com | 25,000-75,000 | Cisco Ideathon + Code with Cisco. Silver |
| 42 | Adobe | C | Adobe India Marketing / Developer Programs Lead | route via Devfolio listing | 25,000-75,000 | Adobe University Hackathon (secondary source only). Silver |
| 43 | Sarvam AI | D | Head of Community / Sarvam Champions Program Lead | route via Devfolio listing | 50,000-1,50,000 | **Best cheque in this segment.** Sarvam Champions explicitly funds people who run events. Co-funded HackSprint at REVA (13-14 Nov 2026) with a named prize |
| 44 | Krutrim (Ola) | D | Head of DevRel / Krutrim Community Lead | route via Devfolio listing | 50,000-1,50,000 | Community programs exist. Buys Indic-AI adoption + brand |
| 45 | Soket AI | D | Head of DevRel / Co-founder | route via Devfolio listing | 25,000-75,000 | No verified hackathon record. On-device AI adoption. Silver |

| 46 | BharatGen | D | Head of AI Research Partnerships / Community Lead | route via Devfolio listing | 25,000-75,000 | No verified hackathon record. Indic-AI track brand. Silver |
| 47 | Lava AI | D | Founder / Head of DevRel | route via Devfolio listing | 25,000-75,000 | No verified hackathon record. Silver |
| 48 | SenseTime India | D | Head of DevRel, India | route via Devfolio listing | 25,000-75,000 | Model credits are worthless under BYOM. Buys brand only. Silver |
| 49 | AI4Bharat / Bhashini (IIT Bombay) | D | Program Lead / Head of AI4Bharat | route via Devfolio listing | 25,000-75,000 | Bhashini Indic-AI grants via IIT Bombay incubation. CSR education spend + Indic-AI track |
| 50 | Madgtek | D | Founder / Head of Community | route via Devfolio listing | 25,000-50,000 | No verified hackathon record. Silver |
| 51 | Nanonets | D | Head of DevRel / Growth | route via Devfolio listing | 25,000-50,000 | No verified India cash hackathon. Document-AI adoption. Silver |
| 52 | Uniphore | D | Global Head of DevRel / University Program Lead | route via Devfolio listing | 25,000-75,000 | Large India-headquartered AI company. Brand + hiring. Silver |
| 53 | Unstop (Infegy) | E | Head of Partnerships / Sponsorship Sales | collection@infegy.com | 50,000-5,00,000 | Own sponsorship product at 50,000-5,00,000 tiers, 10 models, case studies (Juspay 2,02,148 registrations). Also ask Rs 0 for a featured homepage slot. Named budget |
| 54 | HackerEarth | E | Head of Brand Partnerships / CMO | support@hackerearth.com | 50,000-1,50,000 | Already books sponsor money: Thales GenTech 3,75,000; Truth Tell 10,00,000; Chhalaang 4.0 7,00,000; Booking Holdings HackCellence ~10,00,000. Named budget |
| 55 | Devfolio | E | Head of Partnerships / DevRel Lead | route via Devfolio listing | 15,000-75,000 | AWS Student Hackathon Grants up to USD 500 per hackathon for student organisers in India; Polygon paid 15,000 per student hackathon at 500+ applications. Fastest small cheque |
| 56 | CodeChef | E | Head of Brand and Sponsorships | route via Devfolio listing | 25,000-75,000 | College Chemistry and campus chapters. Silver |
| 57 | HackIndia | E | Sponsorship / Enterprise Partnerships | sponsors@hackindia.org | 25,000-1,50,000 | 5,000+ campuses, 350 hackathons, 54k+ builders. Runs Aether 27 (Jan 4-29 2027, virtual), a direct competitor in the same window |
| 58 | ACM-W India - NariYukti | F | Executive Committee / Flagship Events Lead | acmwindia@acm.org | 96,000 | National all-women hackathon, 11th ed Jan 29-30 2027, Infosys-Hubballi + KLE Tech co-hosts, Rs 96,000 pool + travel grants, 100+ student chapters. Co-host legitimacy |
| 59 | We Code Coders - CodeZen India | F | Founder / Sponsorship Lead | route via Devfolio listing | 50,000 | CodeZen India 2026, 14-24 Nov 2026, teams 1-6, Rs 50,000 prizes + incubation + paid internships. Already signs Title/Domain/AI-Tech sponsors |
| 60 | HackWith Pune TMV | F | President, HackWith Pune TMV | route via Devfolio listing | 50,000 | National 30-hour hackathon, 400+ students, Rs 50,000 pool. Publicly soliciting sponsors. Densest sponsored competition in our window |

**The read on this list**

- **Fastest cash:** college technical cells (58-60) and the Devfolio AWS student
  grant. 1-2 weeks to a yes, cash in 2-4 weeks. These also produce the logos
  the prospectus needs.
- **Slowest cash:** CSR through a registered implementing partner (8-14 weeks,
  lands after the 1 Jan announcement) and new-budget Title sponsors (7-12 weeks
  to payment).
- **Realistic cash total:** Rs 2,50,000-3,50,000 signed by 16 December from a
  13-day window. Rs 5,00,000-7,00,000 only if one named-budget company moves
  fast (Infosys, Unstop, HackerEarth, Sarvam).
- **In-kind face total:** about Rs 3,00,000 face from six to ten infra/tool
  partners, at near-zero actual cost to us.
- **Attack first:** segments F and E in parallel on Days 4-6. They close
  fastest and they produce the social proof every A and C sponsor needs to see
  before signing.
- **The one most likely to say yes:** Sarvam AI, through the Sarvam Champions
  programme. It explicitly funds people who run events and communities, and
  it already co-funded HackSprint at REVA University with a named prize. The
  money exists and the ask matches their stated programme.

**Market benchmarks this list was priced against**

| Comparable | Pool | Note |
|---|---|---|
| Student-chapter hackathons | Rs 16,000 | The floor of the market |
| ACM-W NariYukti 2027 with Infosys | Rs 96,000 | National, all-women, co-hosted with an IT services giant |
| HackWith Pune TMV / CodeZen India | Rs 50,000 | National online student events with public sponsor programmes |
| Freshworks (title-sponsor precedent) | Rs 1,00,000 | 651 participants |
| HackOn with Amazon | Rs 2,25,000 | - |
| Innovahack | Rs 7,00,000 | 2.5L / 2L / 1L |
| ET AI Hackathon | Rs 10,00,000 | 5L / 3L / 2L |
| SIH 2022 (per problem) | Rs 1,00,000 / 75,000 / 50,000 | Government-run, per problem, not per event |

Rs 1,50,000 for a national online AI hackathon sits squarely inside the
market band. We are not asking for an unreasonable number.

**Competitor note.** HackIndia runs Aether 27, "India's Biggest Vibe Coding
Hackathon", 4-29 January 2027, virtual - same audience, same dates, no cash
prerequisite. They are not ahead of us on money; they are ahead on the word
"biggest". Our counter is specificity: we are a Kepler event with a
verifiable build method, and we will not inflate our pool.


## 5. Prizes and money

### 5.1 The prize table shape

The public table always has four columns: **prize**, **amount**, **who funds
it**, **who decides**. A row with no funder does not appear.

| Slot | Prize | Amount | Funded by | Decided by |
|---|---|---|---|---|
| 1st overall | Cash + Kepler Certified + showcase hero slot + 12-month Kepler licence | Rs 1,00,000 (or Rs 10,000 in the fallback pool) | Sponsor A / founder contingency of Rs 0 | Judges |
| 2nd overall | Cash + Kepler Certified + showcase slot + 12-month Kepler licence | Rs 1,00,000 (or Rs 10,000 in the fallback pool) | Sponsor B | Judges |
| 3rd overall | Cash + Kepler Certified + showcase slot + 3-month Kepler licence | Rs 50,000 (or non-cash in the fallback pool) | Sponsor C | Judges |
| Track winners | In-kind only. No cash | Varies by track: tool credits, tool access, mentorship hours, a funded internship track | The track's sponsor | Judges + track sponsor |
| Top 50 | Kepler Certified badge + certificate + 1-month Kepler licence + showcase listing | Non-cash | Organiser (licence only, ~Rs 0 marginal token cost) | Automatic on a valid submission |
| Track sponsors | Named track prize, funded and paid by the sponsor | Sponsor's own number | Track sponsor | Judges + track sponsor |

**Exactly two cash winners** in the fallback pool. The cash prize count is the
single most scrutinised number on the page, so it is the one we defend.

### 5.2 The fallback prize table (if we close under Rs 3L cash)

| Slot | Prize | Amount | Funded by |
|---|---|---|---|
| 1st overall | Cash | Rs 10,000 | Sponsors L1/L4 (2 cells x Rs 5,000, or 1 platform) |
| 2nd overall | Cash | Rs 10,000 | Sponsors L1/L4 |
| Track winners (4 tracks) | In-kind: tool credits, licence time, mentorship, internship track | Varies | Track sponsors |
| Top 50 | Badge + certificate + 1-month Kepler licence | Non-cash | Organiser |

This table is competitive against a Rs 16,000 student chapter hackathon. We
win it on the participant pool and the sponsor logo wall, not on the cash.

### 5.3 Money mechanics

- Every rupee that reaches a winner comes from a sponsor, into the **dedicated
  prize account**, and out to the winner by Day 31 20:00 IST.
- The Rs 1 participant fee is collected into the same dedicated prize account
  but **is never spent**. It exists as a commitment device and as proof of
  collection at scale. Any surplus above the collected fee stays in the
  account until the post-mortem decides its fate (donate to the next Kepler
  hackathon prize pool, or refund proportionally).
- We do not take a cut of prize money for operations. There is no operations
  cut. If a sponsor's money is a prize, the sponsor pays the prize.
- Every payout needs: winner's name, email, bank/UPI detail, PAN, and a
  signed declaration that they are not a paid professional (skill-contest
  eligibility).

### 5.4 Tax position (this is a compliance section, not a tax opinion)

These are the positions the team must apply. The founder confirms them with
the company's accountant before the prize table goes public.

**The governing statute is the Income-tax Act, 2025, not the 1961 Act.** The
2025 Act replaced the Income-tax Act, 1961 with effect from 1 April 2026, so a
December 2026 event is decided under the new Act. The old section numbers are
kept below as the familiar shorthand because that is what CAs and sponsors
still say, but the operative provisions are:

| Old shorthand | Income-tax Act, 2025 provision | Note |
|---|---|---|
| s.194B (lottery / game-show winnings) | **s.393(3)**, 30% | Same rate and scope. Still does not reach a judged skill competition |
| s.194R (business perquisites) | **s.393(1)**, 10% | Same rate and threshold. Report on Form 140 |
| TDS/TCS filing | Forms 138, 140, 141, 143, 144 | Replaces 16/26Q and the rest |

| Item | Position | Why |
|---|---|---|
| Skill-competition prize | **Not a lottery.** No TDS under s.393(3) (formerly 194B) | A hackathon with judged submissions and merit prizes is a skill competition. The organiser does not withhold on the prize |
| Prize in the winner's hands | Taxable as income under the winner's own slab | The winner's problem, disclosed in the prize email |
| 194R TDS on prizes | **Applies only above Rs 20,000** per recipient | If a single prize exceeds Rs 20,000, deduct 10% under s.393(1) (formerly 194R) unless the winner has a valid PAN and gives a declaration. Keep single prizes at or below Rs 20,000 where possible |
| Sponsorship fee | Supply of service. **18% GST**, GST-inclusive pricing, GST invoice to the sponsor | Sponsors need the input credit. Quote one inclusive number |
| In-kind prizes (tool credits, free licences) given as prizes | Supply without consideration. **18% GST on fair value** | This is why free licences must be short and open-weight-only |
| The Rs 1 hackathon licence | Consideration = Rs 1 (the registration fee). GST on Rs 1 | ~Rs 1,866 total GST for 11,000 licences |
| A 12-month free Kepler licence at Rs 20,000/mo | Fair value Rs 2,40,000. GST ~Rs 43,200 **per recipient** | Never offer this as a prize. One month of an open-weight-only plan costs ~Rs 0 in GST |
| Promotional gifts given away without consideration | Not a supply | Branded swag (t-shirts, stickers) given to participants is promotional, not a sale |

### 5.5 The prize announcement

- The prize table is published on the site and updated on Day 8, Day 14, Day
  21, Day 27 and Day 28. Each update is a post.
- Every removal of a prize (because it was not funded) is also a post, stated
  plainly. "We removed the Rs 50,000 third prize because it was not funded in
  time" reads as integrity. Quietly shrinking it reads as failure.
- The final table on Day 28 matches the funding sheet on Day 27 exactly.


## 6. Registration and the Rs 1 fee

### 6.1 Why Rs 1

Three reasons, in order of importance:

1. **It filters.** Free registrations in Indian student hackathons routinely
   convert at 5-15% to actual builders. Rs 1 with UPI converts far better,
   because the payment itself is the act of commitment and it produces a
   verified contact.
2. **It is a real list.** A paid registration is a verified email, a verified
   name, and a payment. That is what sponsors buy.
3. **It proves the funnel at scale.** 11,000 successful Rs 1 payments is a
   number no sponsor has seen for a student event, and it is the first
   sentence of the sponsorship one-pager.

It is **not** revenue. Rs 1 x 11,000 = Rs 11,000. That money is a
commitment device and it never funds operations.

### 6.2 The flow

1. Student lands on the site, reads the prize table and the agent matrix.
2. Clicks Register. One form: name, email, phone, college, year of study,
   GitHub handle, which agent subscription they have (Claude / Codex / both /
   none), and **two consent checkboxes** (see 12.4).
3. Submit. The form creates the record, then shows a Razorpay payment link
   for Rs 1.
4. Payment succeeds. The webhook:
   - marks the registration as PAID,
   - issues the Kepler hackathon licence (the Rs 1 open-weight-only one, or
     the participant's own BYOM),
   - emails the licence key and the quickstart,
   - adds the student to the Kepler Discord, the hackathon Telegram group
     and the mailing list,
   - fires the "registration complete" event into the funnel dashboard.
5. Unpaid registration: the student can still use the site, but cannot submit.
   Three nudges at 24h, 72h and a final 6h before the window closes.

**One form, not two.** The consent checkboxes live on the registration form,
not on a separate consent page. A separate page gets skipped.

### 6.3 Registration limits and eligibility

| Rule | Value |
|---|---|
| Team size | 1 to 4. A student may register alone and add teammates up to the deadline |
| Team changes | Allowed until Day 29 12:00 IST. After that, locked |
| Eligibility | Must be enrolled in an engineering or technology programme at an Indian institution on the submission date |
| Age | 18+ |
| One entry per person | One paid registration per email and one per phone number. Duplicates are refunded and flagged |
| Professionals | Not eligible to win a cash prize. They may build and win a track prize, and they are exactly the sponsor audience |
| Non-engineering students | May participate. They can win track prizes and non-cash prizes, not the overall cash prize |
| The Rs 1 | Refundable on request at any time before submissions close |

### 6.4 What the participant gets, and when

| When | What | Who |
|---|---|---|
| On payment | Licence key, quickstart, Discord invite, Telegram invite | OPS (automated) |
| Day 9 | "Your first Kepler run in 10 minutes" video + the exact command for their OS and agent | MK |
| Day 13 | Kepler v0.9 release notes + what is new for the hackathon | EN |
| Day 17 | Mid-event check-in: leaderboard preview, common fixes, a push for teams who have not run Kepler | OPS |
| Day 22 | Submission checklist + deadline, in every channel | OPS |
| Day 27 | "48 hours left" + the validator results for anyone whose repo failed a check | OPS |
| Day 29 | Live help session, 2 hours, screen-shared setup for stragglers | EN |
| Day 31 | Certificate, badge, showcase page, prize if any | OPS |

### 6.5 The refund policy (one line, on the site and in the form)

> The Rs 1 registration fee is fully refundable on request at any time before
> submissions close. Ask in the support inbox and it is processed the same day.

---


## 7. Kepler build work

Kepler must be ready on Day 8. This section is the engineering scope.

### 7.1 The hackathon mode flag

One flag, `HACKATHON=1`, that changes defaults and nothing else. No separate
build, no forked branch that lives past February.

What the flag does:
- Shows the onboarding card with the three OS/agent combinations that are
  actually supported.
- Adds the "build telemetry" panel (opt-in, see 13.3) and the
  "open a pull request from Kepler" flow.
- Changes the licence check to accept the Rs 1 hackathon licence.
- Changes the default model to the open-weight-only path when the participant
  has no BYOM subscription.
- Surfaces the docs quickstart inline instead of linking out.

What the flag must NOT do:
- Change engine behaviour, prompts, stage logic, or output.
- Change quality checks.
- Bypass anything a paying customer depends on.

### 7.2 The BYOM auth problem (W0 blocker #1)

The problem: `kepler-claude-auth.sh` is Linux-only. It drives the `claude`
CLI and reads `$CLAUDE_CONFIG_DIR/.credentials.json`. Roughly 70% of Indian
engineering students are on Windows. If Windows BYOM does not work, most of
the audience cannot participate in the headline mode.

The fallback matrix, in order of preference:

| Option | What it means | Cost | Risk |
|---|---|---|---|
| **A. Port the script** | A Windows-native auth path: run the `claude` CLI login on Windows, read the same credentials file | 2 days | Windows CLI behaviour differs; the credentials path may differ |
| **B. Ship a documented manual path** | A README: log in with the `claude` CLI, point Kepler at the credentials file, verify with a one-line command | 0.5 day | Students who hit an error drop out. This is a support-load risk, not a build risk |
| **C. WSL** | Document running Kepler under WSL | 0.5 day | WSL setup friction is high for a first-time user. Poor funnel |
| **D. Windows-first cloud auth** | A Kepler-hosted OAuth flow | 1-2 weeks | Out of scope for 30 days, and it makes us a credential broker |

**The decision rule:** if A is not proven by Day 6, ship B on Day 7 and be
honest on the site about which OS/agent combinations are supported. An honest
matrix that says "Windows: use the manual auth path; Linux/macOS: one
command" beats a promise we break on Day 9.

**The public agent matrix, as it stands:**

| OS | Claude (BYOM) | Codex (BYOM) | Open-weight fallback |
|---|---|---|---|
| Linux | One command | Verified | Yes |
| macOS | One command | Verified | Yes |
| Windows | Manual path (option B) | Manual path | Yes |
| Any | Antigravity — **excluded** | — | — |

Antigravity is excluded until the integration is verified end to end. We never
publish an unverified agent row.

### 7.3 Licence issuance at scale

- One call issues N licences: `issue_many(participant_ids, plan="hackathon-openweight-1m")`.
- Licence keys are per-machine, per-month, and the Rs 1 plan is open-weight-only,
  so there is **zero marginal token cost** for 11,000 licences.
- The token cap on the hackathon plan is set high enough not to bind, but it
  exists, so an abuse pattern can be detected.
- Bulk revoke exists from day one. If the event is cancelled, one call kills
  every issued licence.
- The licence issuance webhook is idempotent. A Razorpay webhook that fires
  twice issues one licence, not two.

### 7.4 PR marker and verifier

The proof that a submission was built with Kepler.

**Marker format (proposed, still open — see 16):**

```
<!-- kepler:hackathon v=1 -->
<!-- kepler:agent=claude -->
<!-- kepler:run=<engine run id> -->
<!-- kepler:stage=deliver -->
```

The marker sits in the PR body. Kepler's GitHub app creates the PR with this
body. The verifier reads it.

**Verification, one API call:**

```
GET /repos/{owner}/{repo}/pulls
```

For each open and recently closed PR, check the body for the marker, and check
that the PR was created by the Kepler app (the app's bot account appears as
the author, or the PR carries the app's installation reference).

**What the verifier returns per submission:**

| Field | Meaning |
|---|---|
| `pr_found` | At least one PR exists on the repo |
| `marked` | A PR body carries the Kepler marker |
| `authored_by_kepler` | The PR author is the Kepler app |
| `run_id` | The engine run id, which we can cross-check against our own telemetry |
| `stage_reached` | Which Kepler stage the run reached (discover / design / build / verify / deliver) |
| `verdict` | pass, fail, or manual_review |

A `run_id` that we can match to our own telemetry is the strongest signal,
and it is the reason the marker includes it. If a run id matches, we know a
real Kepler run happened, not just a marker someone typed.

### 7.5 Telemetry the hackathon needs

Kepler already exposes local endpoints on 127.0.0.1:8890:
`/api/quality-summary`, `/api/skill-metrics`, `/api/losses`, `/api/cycle-stats`.

For the hackathon we need a **daily first-run count**, which is the leading
indicator of real activation. A registered student who has not run Kepler is
not a participant; they are a registration.

| Signal | Source | Daily use |
|---|---|---|
| Registrations paid | Razorpay webhook + dashboard | Funnel top |
| Licences issued | Kepler licence service | Confirms payment -> access |
| BYOM authed | Kepler auth event (opt-in) | The BYOM funnel step |
| **First Kepler run** | `/api/cycle-stats` counter | **The activation number.** The number we quote to sponsors |
| PRs created | Kepler GitHub app | The engagement number |
| Submissions | Submission form | The output number |

The daily first-run count is what makes the sponsor pitch honest. "10,000
registered" is weak. "3,000 people ran Kepler on their own machine in the
first 21 days" is a product adoption number.

### 7.6 Engineering work list

| Item | Owner | Due | Done when |
|---|---|---|---|
| Hackathon mode flag | ENG | Day 5 | A fresh install boots with `HACKATHON=1` and shows the onboarding card |
| Windows BYOM auth (option A, else B) | ENG | Day 6 | A Windows machine completes a Claude BYOM auth and runs one Kepler cycle |
| Licence issuance at scale | ENG | Day 7 | 100 licences issued in one run; bulk revoke works |
| PR marker + verifier | ENG | Day 7 | The verifier returns pass on a real Kepler-created PR |
| First-run telemetry endpoint | ENG | Day 7 | A daily count is queryable |
| Public demo app | ENG | Day 13 | Public repo, builds with Kepler, referenced in all content |
| Kepler v0.9 release | ENG | Day 18 | Public release with student-facing notes |
| Submission validator CLI | ENG | Day 23 | It runs over the live submission set and reports per-submission verdicts |
| Showcase site | ENG | Day 16 skeleton, Day 31 live | Every shortlisted project has a page |

---

## 8. Submissions and provenance

### 8.1 What a submission is

Four things, all required:

1. **A public GitHub repository** containing the project.
2. **A pull request on that repo, created by Kepler, carrying the marker.**
   This is the provenance proof.
3. **The submission form**: repo URL, PR URL, a 3-line pitch (what it does,
   who it is for, what Kepler did), a live demo or video link, and the team.
4. **Optionally**, an Instagram reel with the hashtag, and a LinkedIn post.
   Asked for, never collected, never validated. The form does not have a
   required reel field.

**Why a PR and not just a repo:** a repo link proves someone wrote code. It
does not prove Kepler wrote any of it. A Kepler-created PR, verifiable in one
API call, does. This was the Tier 2 decision, and it is the difference
between a hackathon and a code-submission contest.

### 8.2 Submission form fields

| Field | Required | Notes |
|---|---|---|
| Team name | Yes | Free text |
| Members (name, email, GitHub handle, college) | Yes | 1 to 4. Auto-filled from registration where possible |
| Repo URL | Yes | Must be public |
| Kepler PR URL | Yes | Must be a PR on the repo above |
| Demo link | Yes | A live URL, a video, or a Loom |
| Pitch, 3 lines | Yes | "What it does. Who it is for. What Kepler built for you." |
| Agent used | Yes | Claude / Codex / both / open-weight fallback |
| Instagram handle | No | We ask. We do not require it |
| Track | Yes | The participant picks the track they are entering |
| Consent: contact me about this build | No | Unchecked by default |
| Consent: share my details with sponsors | No | Unchecked by default. This is the DPDP consent (12.4) |

### 8.3 Validation pipeline

Runs automatically on every submission, and again in bulk on Day 29.

```
1. Repo exists and is public          -> else "fail: private or missing"
2. Repo has at least one PR           -> else "fail: no PR"
3. A PR body carries the Kepler marker -> else "fail: no marker"
4. That PR was created by the Kepler app -> else "manual_review"
5. The run id matches our telemetry   -> else "manual_review" (still valid, weaker proof)
6. Repo was created on/after Day 8    -> else "fail: pre-existing repo"
7. The repo is not a fork of a known tutorial repo -> else "fail: clone"
8. Repo has real content: a README, source, and >50 lines -> else "fail: empty"
9. The team is eligible (student, in India, on submission date) -> else "fail: ineligible"
```

Verdicts: `pass`, `fail`, `manual_review`. Anything `manual_review` is looked
at by a human on Day 29-30. Anything `fail` gets an email telling the student
exactly which check failed, with a fix, until Day 29 18:00.

**Rule 6 matters:** a repo that already existed before Day 8 is not a
hackathon build. It is a participant who forked their own earlier project.
That is allowed to submit, but it does not count as a Kepler build for the
Kepler prize. It can still win a track prize if the judge says so.

### 8.4 Dedupe, cloning and cheating

| Threat | Detection | Response |
|---|---|---|
| Team forks another team's repo | Repo fork-parent comparison + near-duplicate file hashing | Disqualify the later team. The earlier team stands |
| Participant submits a template / tutorial clone | README pattern match, file-tree similarity against known templates, and the Kepler run id (a clone has no run id) | Fail with a reason |
| Same person registers twice | Email + phone + payment-id matching | Second registration refunded, first stands |
| Proxy registration (one person, many accounts) | Device/IP signals from the payment and the form, plus GitHub identity overlap | Flag for manual review |
| A professional entering to win cash | LinkedIn / GitHub / college verification on the top 50 | Disqualify from cash, keep the build, offer a track prize |
| Outsourced work | Judge inspection: does the participant know the code? A 5-minute live Q&A on the top 20 covers it | Disqualify on a clear fail |

**The live Q&A on the top 20 is the anti-outsourcing control.** It is short,
it is announced in the rules from Day 1, and it is the single most effective
deterrent. Judges ask about one file in the repo and one decision in the
architecture.

### 8.5 Intellectual property

The rules say, in plain language, on the registration form and the site:

- Participants keep full ownership of everything they build.
- Kepler claims no ownership of participant code.
- Kepler claims no ownership of participant ideas or products.
- Participants grant Kepler a **non-exclusive, royalty-free licence to publish
  the project** (code, screenshots, description) in the showcase, in social
  posts, and in Kepler sales material.
- Sponsors receive the participant list under the DPDP consent, not the code.
- If a participant does not want their project in the showcase, they ask, and
  it comes down. They do not lose anything.

### 8.6 Submission support

- Day 23: "the checklist" post. Every check, written out.
- Day 27: the validator's first pass runs on everything received. Anyone who
  failed gets a personal email with the failing check and a fix.
- Day 29 12:00-23:59 IST: a live 2-hour help session, screen-shared, for
  anyone who has not got a passing validation.
- Day 29 18:00 IST: the "last chance" email to every submission that is not
  yet `pass`.

---

## 9. Instagram and content engine

### 9.1 The account, and the one manual step nobody can automate

The Instagram MCP session is **not connected** (`session.present: false`,
`username: null`, `account_error: "no session"`). Nothing can be scheduled
through the API. Every post in this section is a **manual human action**.

**Manual step, due Day 2:** a human creates the account, logs in, and leaves
the session connected on a machine that stays logged in. If that step does not
happen on Day 2, the entire content calendar slips with it. It is the
highest-leverage 20 minutes in the whole plan.

| Account | Handle | Role |
|---|---|---|
| Hackathon account (new) | `@buildusingkepler` (check availability, hold both `@buildusingkepler` and `@keplerbuilds`) | The event. Owns the hashtag, the follower list, the announcements |
| Kepler main account | existing | Reshares the launch, the winners, and the best builds. The main account lends reach to the new one |

**Setup checklist (Day 2):**
- Handle + name + "Bio" line 1: "Build using Kepler. India's national hackathon for engineering students. 9-30 Dec 2026."
- Bio line 2: "Use the Claude or Codex subscription you already pay for. Link in bio."
- Link in bio -> the hackathon site (Linktree if it holds more than one link).
- Profile photo: the Kepler mark with a "2026" badge.
- Highlight covers: `How it works`, `Prizes`, `Setup`, `FAQ`, `Winners`.
- Switch to a Business or Creator account so we get insights (reach, saves,
  shares, follower locations). This is what makes the sponsor report real.
- Set a "Kepler National Hackathon" hashtag as the event tag.

### 9.2 The four content pillars

Everything we post is one of these four. If a post idea is not one of them,
it does not get made.

| Pillar | What it is | Share of posts | What it does for the funnel |
|---|---|---|---|
| **1. Show the build** | Real projects, real screens, real code | 30% | Proves the event is real. This is the pillar that makes students believe 10,000 others will show up |
| **2. Teach the setup** | Getting from zero to a first Kepler run | 25% | Removes the #1 objection: "this is hard to set up" |
| **3. Recruit the sponsor** | What a sponsor gets, the numbers, the ask | 20% | Not for students. Reaches sponsor-side people who follow a dev-tool account |
| **4. Energy and stakes** | Countdowns, deadlines, winners, the Rs 1 | 25% | Creates urgency. The reason people act today instead of next week |

### 9.3 Posting calendar — December

One row per post. `Type` is REEL / CAROUSEL / STATIC / STORY. Stories are
listed as a group because they are 3-5 a day, not one item.

| Date | Day | Type | Pillar | Topic |
|---|---|---|---|---|
| 2 Dec | Wed | STORY x3 | 4 | "Something is coming. 9 December." Countdown sticker. No details yet |
| 3 Dec | Thu | STATIC | 1 | The Kepler logo + "India's students are about to ship. 9 December." |
| 4 Dec | Fri | STORY x3 | 2 | Setup teaser: "your Claude subscription. Our engine. One command." |
| 5 Dec | Sat | CAROUSEL (5) | 3 | Sponsor one-pager: what 10,000 students + adoption numbers are worth |
| 6 Dec | Sun | REEL | 1 | "What is Kepler?" - 45s screen recording, real terminal, real output |
| 7 Dec | Mon | STORY x3 | 4 | "48 hours." Teaser of the prize table shape |
| 8 Dec | Tue | REEL | 4 | Countdown: "Tomorrow. 10,000 students. Rs 1. One agent." |
| 9 Dec | Wed | **REEL + 6 STORY** | 4 | **LAUNCH.** The announcement. See 9.5 |
| 9 Dec | Wed | CAROUSEL (8) | 1 | How it works, step by step: install, auth, first run, first PR |
| 10 Dec | Thu | REEL | 2 | "Zero to first Kepler run in 60 seconds" |
| 11 Dec | Fri | CAROUSEL (6) | 1 | The 5 kinds of things people build with Kepler. Visual, one per slide |
| 12 Dec | Sat | STORY x5 | 2 | Setup tips: auth per OS, agent per CLI, common errors |
| 13 Dec | Sun | REEL | 2 | "Build your first app with Kepler in 10 minutes" - real screen recording |
| 14 Dec | Mon | STATIC | 3 | Sponsor post: "3 companies have said yes" (only true ones) |
| 15 Dec | Tue | CAROUSEL (7) | 1 | The public demo app, explained |
| 16 Dec | Wed | REEL | 2 | "Which agent? Claude vs Codex vs open-weight" - a fair comparison |
| 17 Dec | Thu | STORY x4 | 4 | "One week in." Real participant screenshots |
| 18 Dec | Fri | REEL | 1 | "What shipped this week" - the Kepler v0.9 features, in student language |
| 19 Dec | Sat | REEL (collab) | 1 | Creator collaboration reel |
| 20 Dec | Sun | STORY x5 | 1 | "10 of you are using Kepler right now" - real build screenshots |
| 21 Dec | Mon | CAROUSEL (6) | 3 | Sponsor update: the pool so far, what is still unfunded |
| 22 Dec | Tue | REEL | 4 | "Two weeks left." + submission checklist |
| 23 Dec | Wed | CAROUSEL (10) | 1 | Submission checklist, one check per slide |
| 24 Dec | Thu | REEL | 4 | "Ship it." - 30s montage |
| 25 Dec | Fri | STORY x2 | 4 | Holiday-week note. Light |
| 26 Dec | Sat | REEL | 1 | "Still building." A clip from a participant's desk |
| 27 Dec | Sun | CAROUSEL (6) | 3 | Final prize table, exactly as funded |
| 28 Dec | Mon | REEL | 4 | "48 hours." + where to get help |
| 29 Dec | Tue | STORY x4 | 4 | "24 hours." + the live help session slot |
| 30 Dec | Wed | CAROUSEL (3) | 4 | "Tomorrow: winners." Tease |
| 31 Dec | Thu | CAROUSEL (10) | 1 | **WINNERS.** One slide per winner |
| 31 Dec | Fri | REEL x3 | 1 | One reel per overall winner |
| 31 Dec | Fri | STORY x6 | 1 | Winner reveals, one per story, with a "how they built it" line |

### 9.4 The post scripts, verbatim

Copy, paste, replace the bracketed parts. Each one is written to be posted as
written.

---

**POST 1 — Teaser (Day 3, STATIC)**

> India's engineering students are about to ship.
>
> 10,000 of them. 21 days. One engine.
>
> We are not giving away API credits. You bring the Claude or Codex
> subscription you already pay for.
>
> 9 December.

---

**POST 2 — Launch (Day 9, REEL)**

*Reel script. 45 seconds. Screen recording of a terminal.*

> [0-3s] Text on screen: "You already pay for Claude. Use it."
> [3-10s] Terminal, real typing:
>   `npm i -g @aichargelabs/kepler`
>   `kepler init`
>   `kepler auth --agent claude`
> [10-18s] Browser opens, Kepler's Discover stage runs. Real output, real timing.
> [18-28s] Cut to a second screen: a file being written, then a PR being opened
>   on GitHub with the marker in the body.
> [28-36s] Text: "That PR is your submission. One API call proves it."
> [36-45s] Text: "Kepler National Hackathon. 9-30 Dec. Rs 1 to enter. Link in bio."
>
> Caption:
> > Build using Kepler. India's national hackathon for engineering students.
> > 9-30 December 2026. Fully online.
> >
> > You do not get free API credits. You plug in the Claude or Codex
> > subscription you already pay for, and Kepler - an SDLC automation engine
> > that runs on your own machine - builds with you.
> >
> > Rs 1 to register. Prizes worth up to Rs 10,00,000, funded by sponsors and
> > announced only once the money is in.
> >
> > Your submission is a public repo + a pull request Kepler created. One API
> > call proves it was built with Kepler.
> >
> > Link in bio. #KeplerHackathon #BuildInPublic #StudentHackathon

---

**POST 3 — Setup reel (Day 10)**

*Reel script. 60 seconds. Split screen: left = terminal, right = the video
tutorial.*

> [0-4s] Text: "First Kepler run in 60 seconds. No credit card."
> [4-12s] Install. Text overlay: "1. Install"
> [12-24s] Auth. Overlay: "2. Point Kepler at your Claude login"
> [24-40s] `kepler run "build a notes app"` -> the agent starts working. Overlay:
>   "3. Say what you want"
> [40-52s] Kepler's PR opens on GitHub. Overlay: "4. You get the PR"
> [52-60s] Text: "That was under a minute. Yours will be slower. Still fine."
>
> Caption:
> > The part everyone asks about: how do I actually start.
> >
> > Watch once, copy once. If it still breaks, comment your OS and we will
> > help you in the next 24 hours.
> >
> > #KeplerHackathon #CodingTips #ClaudeCode #DevTools

---

**POST 4 — "What is Kepler" reel (Day 6)**

> [0-4s] Text: "Most AI code tools write code. Kepler runs the process."
> [4-12s] Screen: a requirements doc going in. Overlay: "You write what you want."
> [12-24s] Screen: Kepler's stages - Discover, Design, Build, Verify, Deliver.
>   Overlay: "Kepler does the five-stage run."
> [24-36s] Screen: tests running, failing, being fixed. Overlay: "It verifies its
>   own work before you see it."
> [36-45s] Screen: the PR, ready to review. Overlay: "You get a pull request."
> [45-50s] Text: "9 December. 10,000 students."
>
> Caption:
> > Kepler is not a code generator. It is an SDLC engine.
> >
> > Discover. Design. Build. Verify. Deliver. Five stages, run on your
> > machine, with the agent subscription you already pay for.
> >
> > On 9 December we open it to every engineering student in India.
> >
> > #KeplerHackathon #SDLC #DevTools #AIEngineering

---

**POST 5 — Prizes (Day 9, CAROUSEL)**

*Slide 1:* "The prize table" / "Only funded prizes are on this table. We
remove prizes we cannot pay for."
*Slide 2:* Rs 1,00,000 - 1st
*Slide 3:* Rs 1,00,000 - 2nd
*Slide 4:* Rs 50,000 - 3rd
*Slide 5:* Track prizes - funded by sponsors, named after them
*Slide 6:* Top 50 - Kepler Certified + certificate + showcase + licence
*Slide 7:* "Every prize above is funded. The table only shrinks if money does."
*Slide 8:* "9-30 December. Rs 1 to enter. Link in bio."

> Caption:
> > We are only listing prizes that are funded.
> >
> > If a sponsor drops out before 28 December, that prize comes **off** this
> > table. We would rather post a smaller honest table than a bigger broken
> > one.
> >
> > Track prizes are funded and paid by the sponsors themselves, so they never
> > sit in our account waiting.
> >
> > #KeplerHackathon #StudentHackathon #Prizes

---

**POST 6 — Sponsor one-pager (Day 5, CAROUSEL)**

*Slide 1:* "Sponsors: what you actually get"
*Slide 2:* "10,000 engineering students who already pay for AI tools"
*Slide 3:* "Public repos, GitHub handles, and the agent they used"
*Slide 4:* "Adoption measured, not impressions. We tell you how many of your
  product's users ran Kepler in the build window."
*Slide 5:* "Category exclusivity. Your logo in the announcement reel."
*Slide 6:* "One page. One number. One week to decide."
>
> Caption:
> > We are running a national student hackathon in December with 10,000
> > participants and every one of them uses an AI coding subscription.
> >
> > If you sell to engineers, this is 10,000 pre-qualified conversations.
> >
> > Partnership decks on request. Or read the deliverables sheet and call
> > the founder: [phone]

---

**POST 7 — Mid-event energy (Day 17, CAROUSEL)**

*Slide 1:* "One week in"
*Slide 2-6:* Five real participant builds, one per slide, with the repo link
and one line of what Kepler did.
*Slide 7:* "Two weeks left to build. Rs 1 to enter. Link in bio."
>
> Caption:
> > These are real repos from real students, built in seven days with their
> > own Claude or Codex subscription.
> >
> > No mockups. No slide decks. Shipped code.

---

**POST 8 — Final stretch (Day 22, REEL)**

> [0-3s] Text: "14 days left."
> [3-10s] Screen: a submission form being filled.
> [10-18s] Text: "Your submission is not a video. It is a pull request."
> [18-30s] Screen: the validator running, showing PASS.
> [30-40s] Text: "One API call. No way to fake it."
> [40-48s] Text: "9-30 December. Rs 1. Link in bio."
>
> Caption:
> > What you submit:
> > 1. A public GitHub repo
> > 2. A pull request that Kepler created
> > 3. The form
> >
> > That is it. The validator checks it in under a second. If it fails, we
> > email you exactly which check failed, and you fix it.
> >
> > #KeplerHackathon #GitHub #OpenSource

---

**POST 9 — Winners (Day 31, CAROUSEL)**

*Slide 1:* "The winners of the Kepler National Hackathon 2026"
*Slides 2-4:* One slide per overall winner: name, college, project name, one
line of what it does, the repo link.
*Slide 5:* "Track winners" - the four track winners, one line each.
*Slide 6:* "The 50 Kepler Certified builders" - a wall of names.
*Slide 7:* "Every project is on the showcase site." + link.
*Slide 8:* "Thank you to our sponsors" + logos.
*Slide 9:* "Want to be in the next one? Sponsors, the founder's number."
*Slide 10:* "Kepler. Build with it."
>
> Caption:
> > 10,000 students registered. [X] ran Kepler on their own machines. [Y]
> > submitted a pull request that only Kepler could have created.
> >
> > Here are the winners. Every repo is public, so read them.
> >
> > #KeplerHackathon #Winners #BuildInPublic

---

**POST 10 — Sponsor thank-you (Day 31, STATIC)**

> [Company] funded the [Prize Name] prize.
>
> [Company] also gets what no ad buys: 10,000 engineering students, in one
> place, shipping with the tools they use at work.
>
> Next edition: [date]. Founder: [phone].

---

### 9.5 The launch story sequence (Day 9, six stories)

Stories are the fastest way to reach a cold student who has never heard of
Kepler. They are vertical, unpolished, and they cost 20 minutes.

**Story 1 - the hook**
Black screen, white text, hand-written feel:
> "You already pay for Claude."
Swipe up.

**Story 2 - the problem**
> "Most AI code tools give you a chat box.
> You still do the whole job yourself."
Swipe up.

**Story 3 - the offer**
> "Kepler runs the job.
> Discover. Design. Build. Verify. Deliver.
> On YOUR machine. With YOUR subscription."

**Story 4 - the proof**
Screen recording, 4 seconds, of Kepler running and opening a PR.

**Story 5 - the stakes**
> "10,000 students.
> 21 days.
> Rs 10,00,000 in prizes.
> Rs 1 to enter."

**Story 6 - the ask**
> "Link in bio.
> 9-30 December.
> Tag us with your build. We will repost the good ones."
*Plus a poll sticker: "Do you already have a Claude or Codex subscription?" -> Yes / Getting one this week*

The poll is the qualification signal. It tells us how many students in our
audience are actually BYOM-eligible, for free.

### 9.6 The story templates

Reusable. Every story is one of these five.

| Template | Shape | Use it when |
|---|---|---|
| **Countdown** | Big number, one line, a countdown sticker | 7 days, 3 days, 24 hours, 48 hours |
| **Tip** | Screenshot + one arrow + one sentence | Setup, auth, common errors |
| **Proof** | A real participant screenshot or repo | Show the build |
| **Ask** | One question + a poll or question sticker | Qualify the audience, learn objections |
| **Count** | A number from the live dashboard | Every day from Day 10 onward |

**The daily story, from Day 10 to Day 29:** one Count story with a real number
from the dashboard ("847 students have run Kepler now"), one Tip story, and on
Wednesdays a Proof story. That is the cadence. Twenty stories a week is the
minimum, not the maximum.

### 9.7 Hashtag set

**Maximum 5 hashtags per caption.** Instagram caps caption hashtags at 5 and ignores extras; a comment with more than 5 tags may fail to post. Put up to 5 more in the first comment, never 12 in the caption.

**Always:** `#KeplerHackathon` `#BuildUsingKepler`
**Audience:** `#StudentHackathon` `#HackathonIndia` `#CollegeStudents`
`#EngineeringStudents` `#IndianDevelopers` `#DevCommunity` `#CodeWithAI`
**Technical:** `#ClaudeCode` `#Codex` `#AIAgents` `#SDLC` `#DevTools`
`#OpenSource` `#GitHub` `#VibeCoding`
**Reach:** `#TechIndia` `#StartupIndia` `#IndianTech` `#BuildInPublic`

**The event hashtag is `#KeplerHackathon`.** It goes on every post, every
reel, every story, every caption, every bio. It is the one tag that makes
the archive findable.

### 9.8 Engagement playbook

| When | Action | Owner |
|---|---|---|
| Every post, within 30 min | Reply to every comment. A reply to a beginner question is worth more than the post | MK |
| Every post | Answer every DM with the link and one next step | MK |
| Daily | 20 relevant comments on other Indian student hackathon and dev-tool accounts. Not spam: a real comment on a real post | MK |
| Daily | Share 3 participant builds (with permission) to the Kepler main account and to Stories | MK |
| Daily | Post in 5 relevant Reddit/Discord communities (dev, India, students) with the direct link, not the "check our page" | MK |
| Twice a week | One Instagram Live: 20 minutes, screen-shared, "build an app with Kepler live". Day 13 and Day 26 | EN + MK |
| After each reel | Pin a comment with the direct registration link, because the bio link gets buried | MK |

**The pinned comment is not optional.** On every launch post and every reel,
pin: `Register here -> [direct link]. Rs 1. It is refundable any time before
submissions close.`

### 9.9 Compliance rules for the content engine

These are Meta's rules and they are not negotiable. Getting them wrong gets
the account restricted, which in this plan means losing the funnel.

| Rule | What it means here |
|---|---|
| **Never require sharing, tagging or posting as a condition of entry** | We ask participants to tag us. We never say "post a reel to be eligible". The prize is not conditional on it |
| **Never incentivise sharing** | We do not offer a prize for posting. If a participant posts, it is voluntary |
| **Paid partnerships must be disclosed** | Any post with a sponsor's logo or money is labelled as a paid partnership. Instagram's built-in "Paid Partnership" toggle is used |
| **No claims we cannot prove** | No "10,000 participants" before the number is real. No prize numbers before the money is in. The dashboard number is the only number we quote |
| **No engagement bait** | No "comment YES to enter", no "tag 3 friends to win". Instagram downranks it and Meta can penalise it |
| **No before/after claims about model performance** | We do not claim Kepler beats any other tool. We show it working |
| **Music** | Only use tracks from Instagram's licensed library for business accounts. Reels using unlicensed audio get muted or taken down. Use the in-app library, never a downloaded track |
| **No scraping for mentions** | There is no Instagram mentions-search endpoint. We do not build one and we do not buy one. We find participant posts by hashtag, which is the sanctioned path |
| **No scraping user profiles** | Participant handles are collected only through the form, with consent |
| **Reels with a face** | If a team member appears, get their written consent once, on Day 2, and keep it |

### 9.10 What the Instagram engine actually produces

| Metric | Target by Day 29 | Note |
|---|---|---|
| Followers on the hackathon account | 4,000 | From a standing start, in 3 weeks, this needs reels to travel |
| Reels published | 12 | 4 at ~1,500 views each is enough; one at 50,000 is a bonus |
| Posts published | 30 | Including stories, ~110 story frames |
| Story frames | 110 | 3-5 a day from Day 10 |
| Average reel views | 1,500 | Low bar, high volume |
| Best reel views | 25,000+ | One of the twelve will travel |
| DMs asking how to join | 300+ | The real signal |
| Participant posts we repost | 150 | Proof pillar |

The target that matters is not followers. It is **the number of DMs and
comments that contain a registration link click**. Everything in this section
exists to move people from "that looks cool" to "I registered and ran it".


### 9.11 The four questions that arrive in week 3

These come in every time. The replies are written once, on Day 12, and saved
as a canned response set so the answer is never slow or wrong.

**"Why can't I use your AI for free? Other hackathons give free credits."**
> Because we don't meter your tokens. You never hit a limit, nobody gets
> throttled mid-build, and we never resell your usage. That is the whole
> point of Kepler - your Claude/Codex subscription is your own, so the
> hackathon is free for you.

**"Your tool just wraps Claude/Cursor. Isn't this a wrapper scam?"**
> It drives your own subscription as a local subprocess - no proxy, no
> resale, no key stored on our servers. The wrapper is the point: it is the
> pipeline that plans, builds, tests, reviews and opens the PR with the
> marker. Try it for one feature and judge the PR, not the marketing.

**"Will my account get banned for using this?"**
> Your subscription stays yours. Kepler runs locally on your machine and
> talks to your own Claude/Codex login. We never see your credentials or
> your prompts. Read the terms yourself - and if a step feels like it is
> breaking a provider's rules, stop and use the manual mode.

**"I am in tier 2, my app is just a UI, will it even be judged?"**
> Judging is on the built thing: does it run, does the PR carry the marker,
> is it yours. The rules list exactly what is required. Nothing is
> disqualified for being small.

**Reply rules.** One short paragraph, one link, no arguing, no "DM me".
Never argue about prizes in public - reply once with the rule and move on. If
a comment alleges something legal or financial that is true-adjacent (scam,
fraud, cheating), do not engage publicly at all. Flag it to the founder and
let the official rules page answer.

### 9.12 The post metric sheet

One Google Sheet. A locked header row. One row per post, with a post ID
(`ig_hack_001`, `ig_kepler_001`). Two snapshots: 48 hours and 7 days.

| Field | Source | Why it is here |
|---|---|---|
| Reach | IG Insights | The denominator for everything |
| % non-follower reach | IG Insights | Above 40% means distribution works beyond followers |
| 3-second views | IG Insights | Raw hook survival |
| **Skip rate** | IG Insights (Reels) | The primary hook diagnostic. Healthy is under 30-40%. Cross-account baseline is 60-65% |
| Average watch time | IG Insights | Compare against reel length, never in isolation |
| Watch-through % | IG Insights | Did they reach the CTA card |
| Completion % (last carousel slide) | IG Insights | Did they reach slide 8 |
| Likes / reach | computed | Vanity. Tracked, never optimised |
| Comments / reach | computed | Sentiment, not goal |
| Saves | IG Insights | Intent signal. Saves are how a student bookmarks "I'll do this" |
| Shares | IG Insights | Reach amplifier |
| **Sends / reach** (DMs) | IG Insights | One of Meta's top ranking signals, above comments |
| Profile visits / reach | computed | Interest signal |
| New follows / reach | computed | Account-building signal |
| Link taps | IG Insights / Story sticker | Outbound |
| IG-attributed registrations | form + UTM | Primary funnel step |
| Kepler installs | telemetry | Product step 1 |
| **Kepler first runs** | telemetry `/api/cycle-stats` | **The governing metric** |
| Marked PRs | telemetry | Step 3 |
| Story link sticker taps, poll taps | IG Insights | Story-specific |
| Story completion rate | IG Insights | Sequence health |

**The governing metric is first Kepler runs per 1,000 people reached.**
Not likes, not reach, not registrations. A reel that reaches 60,000 and
produces 12 registrations but 0 runs is a worse asset than a story that
reaches 900 and produces 6 registrations and 4 runs. Registrations per
1,000 reached is the secondary metric, reported alongside.

**UTM template on every link, always:**

```
?utm_source=instagram&utm_medium=organic&utm_campaign=keplerhack&utm_content={POST_ID}
```

The post ID distinguishes the two accounts (`ig_hack_...` vs `ig_kepler_...`)
so a Kepler-account reshare never double-counts a registration attributed to
the hackathon account.


### 9.13 Format thresholds and the weekly content review

Decisions are made on the **7-day snapshot**, and only on posts with **1,000+
reach**. Below that, the numbers are noise.

**Reels**

| Signal | Verdict |
|---|---|
| Skip rate under 25% AND watch-through over 55% | **Scale.** Re-record 2 more in this format within 72 hours |
| Skip under 40% but watch-through under 35% | The hook works, the middle dies. Rewrite the beats, keep the concept |
| Skip over 50% on 3 consecutive reels of the same format | **Retire the format.** Not the idea, the packaging |
| Sends/reach over 2% | Repurpose as a DM-forwardable asset. Push to the Kepler account and to college WhatsApp groups |
| Reach under 1,000 | No verdict. Rewrite the first line, repost in a different slot |

**Carousels**

| Signal | Verdict |
|---|---|
| Save rate over 3% AND share rate over 1.5% | **Scale.** A "save and send to your group" asset |
| Save rate under 1% across 3 carousels | Retire the topic, keep the format |
| Slide 1 to slide 2 drop over 20% | Slide 1 is lying about the content. Fix slide 1, not the deck |
| Reach over 1.5x the account median | Turn it into a reel next time |

**Static.** Expected to underperform reels on reach. Keep only for prize
announcements, deadlines, and legal/rules links. Judge on link taps per
reach. If a static beats 1.5x the account median reach, convert it to a reel.

**Stories**

| Signal | Verdict |
|---|---|
| Link sticker tap rate over 8% of viewers | **Scale the sequence** |
| Under 3% on 2 consecutive sequences | Kill the sequence type. The CTA or the link is wrong |
| Story completion rate under 60% | Sequence too long. Cut frames |
| Poll/reply participation over 10% | Build a story series around that question |

**Slots.** Judge on registrations and first runs per 1,000 reached. A slot
producing under 2 registrations per 1,000 across 3 posts is retired. A slot
producing over 4 gets 2 posts a day from the next week. If no slot clears 2
per 1,000 after 2 weeks, the problem is the CTA or the landing page, not the
clock.

**The weekly review: Monday, 10:00-10:45 IST. 45 minutes. Never skipped.**

| Minutes | Owner | What happens |
|---|---|---|
| 5 | Growth | Pull last week's rows. Sort by runs per 1,000 reached. Read out the top 3 and bottom 3 with numbers, no adjectives |
| 10 | Content lead | Which formats get retired, scaled or held. Apply the thresholds literally. Do not re-litigate a threshold in the meeting |
| 10 | Growth | Slot test readout. Write the new posting plan into the calendar |
| 10 | Video + Design | Pick the one hook that won and the one that lost. The winner becomes a template. The loser gets one rewrite, then dies |
| 5 | Community | Top 3 support questions and top 3 repeated comments. Any question asked 3+ times becomes a story within 48 hours |
| 5 | Founder | Guardrail check: any live post carrying an unfilled placeholder, any unfunded prize claimed publicly. One yes means that post is pulled |

**Every decision must cite a metric and a threshold.** "This felt better" is
not a decision. If a number is missing, the default is HOLD and the post
keeps its slot. The decision log lives in the same sheet:

```
date | post_id | decision (scale/retire/hold/rewrite) | metric that drove it | owner | what changed by when
```

Outside the weekly ritual: a 10-minute daily check of yesterday's 48-hour
snapshot for anomalies, and a Sunday 18:00 IST staging of next week's posts.
Nothing goes out un-staged.


### 9.14 The placeholder register

**The rule: a post containing an unresolved `[BRACKET]` does not ship.**
There is no publish-now-fix-later exception. The check is mechanical.

| Placeholder | What it is | Owner | Fill by | If not filled |
|---|---|---|---|---|
| `[LINK_REG]` | The registration form | Content + Eng | Day 2 | Blocks the launch reel. No launch without it |
| `[LINK_RULES]` | Official rules and T&C page. Must include the prize table, judging, entry definition, and "subject to TDS as applicable" | Founder | Day 3 | Blocks every prize claim |
| `[LINK_SUPPORT]` | Support and troubleshooting page, including the Windows install path | Eng | Day 6 | Windows replies have nowhere to point |
| `[LINK_SHOWCASE]` | The participant showcase board | Content | Day 9 | The proof pillar cannot launch |
| `[LINK_TRACKS]` | Track definitions and the per-track rubric | Founder | Day 8 | Nobody can self-target |
| `[LINK_PRIZE_BOARD]` | The live prize board. Shows **only locked/funded prizes** | Founder | Day 4 | The locked-prize counter has nothing to point at |
| `[LINK_SPONSOR]` | A sponsor page, live only after they sign | Founder | On signature | Never link a sponsor who has not signed |
| `[HANDLE_HACK]` | The hackathon account handle | Content | Day 2 | Blocks everything |
| `[WINDOWS_AUTH_STATUS]` | Whether BYOM auth works on Windows | Eng | Day 8 | If unresolved, every Windows claim comes out. Captions say "Verified on macOS and Linux. Windows in beta" |
| `[POOL]` | The total prize pool, only if third-party funded in full | Founder | Day 10 | Do not state a pool. Publish the locked-prize counter instead: "Grand prize: Rs 2,00,000 - locked. 3 more prizes locked. Track every one at [LINK_PRIZE_BOARD]" |
| `[FALLBACK_POOL_NOTE]` | Cashless-pool wording | Founder | Day 8 | Use: "Our cash pool is not finalised. Everything already locked is on the board. We will publish cash prizes only once funded" |
| `[N_REG]`, `[N_INSTALLS]`, `[N_RUNS]`, `[N_PRS]` | Live counts | Growth | Rolling | Every counter post pulls from telemetry live. Never a typed number |
| `[KEPLER_VERSION]` | The version string in setup reels | Eng | Day 8 | Show "latest release" instead |

**Never film an unverified Windows install.** One broken screen recording on a
60-second reel costs more trust than the whole campaign buys.

### 9.15 The pre-publish gate

Run these before every single post, in order. If any of them fails, do not
publish. Reschedule, do not improvise.

1. Search the caption, the first comment, the on-screen text and the story
   frames for `[`. Zero brackets.
2. Every money figure in the caption appears **verbatim** on
   `[LINK_PRIZE_BOARD]`. If it does not, it is not funded, so pull the figure.
3. Every platform claim ("works on Windows") matches
   `[WINDOWS_AUTH_STATUS]`.
4. Every link resolves, opens the right page, and carries
   `utm_content={POST_ID}`.
5. Branded-content check: is any benefit connected to this post? If yes, turn
   on the branded-content tool and write "Paid partnership with [SPONSOR]".
   If no benefit is connected, no label. Ambiguous means treat as paid.
6. If any realistic synthetic video or audio is used, the AI Info label is on.
7. Music: business account, only tracks from the Meta Sound Collection. No
   trending-audio-by-default. No unlicensed audio.
8. Hashtags: 5 or fewer in the caption. Extra discovery tags go in the first
   comment, 5 or fewer there too.
9. No "tag 3 friends", "share to win" or "comment to enter" language
   anywhere, including stories.
10. The registration link, rules link and support link all click through.
11. The scheduled time matches the slot plan, in IST.
12. On the Kepler account, use a **Collab post**, not a repost with credit, so
    both audiences see it and the caption does not read like a re-share.


## 10. Channels and funnel math

### 10.1 The funnel

| Stage | Target | Conversion from previous | Where it comes from |
|---|---|---|---|
| Reach | 3,00,000 | - | Instagram + LinkedIn + colleges + communities + platforms |
| Site visits | 40,000 | 13% | - |
| Form starts | 12,000 | 30% | - |
| **Paid registrations (Rs 1)** | **11,000** | 92% | Razorpay success |
| Kepler installed | 6,000 | 55% | Quickstart + setup reel + support |
| BYOM authed | 4,500 | 75% | - |
| **First Kepler run** | **3,000** | 67% | The activation number. The number sponsors buy |
| Kepler-created PR | 1,200 | 40% | - |
| **Valid submissions** | **800** | 67% | Validator pass rate |

**If 11,000 register and 800 submit, the submit rate is 7%.** That is a good
number for a 21-day student hackathon. If it comes in below 4%, the problem
is not marketing, it is the build window or the setup path. Read section 13
before changing anything.

### 10.2 Where the 11,000 come from

| Channel | Registrations | Share | Cost to us | Notes |
|---|---|---|---|---|
| Instagram | 3,300 | 30% | Rs 0 | The engine. 12 reels + 110 stories |
| College technical cells (50 co-hosts) | 2,750 | 25% | Rs 0 to Rs 25,000 each | Each cell brings 55. Co-host badge + toolkit. Highest conversion of any channel |
| HackerEarth / Devfolio / Unstop listings | 1,650 | 15% | Rs 0 or platform fee | Built-in audience. Unstop alone has 32M+ users |
| Discord + Telegram communities | 1,100 | 10% | Rs 0 | Kepler community + 30 Indian dev communities |
| LinkedIn | 1,100 | 10% | Rs 0 | Founder posts + team + ambassadors |
| Ambassadors (25) | 550 | 5% | Rs 0 + badges | Each brings 22 |
| WhatsApp / Telegram direct to student groups | 550 | 5% | Rs 0 | 100 groups, 5.5 each. Cheap and reliable |
| **Total** | **11,000** | | | |

**College cells are the highest-converting channel and they are also the
fastest sponsor closers.** They are the first call on Day 2 and the first
wave on Day 8.

### 10.3 Platform-by-platform playbook

| Platform | What we do | Owner | Due |
|---|---|---|---|
| **Unstop** | Main listing. Prize table, rules, registration through their payment. Their 32M users and 2,540+ hackathons are the single largest ready-made audience | OPS | Day 17 |
| **Devfolio** | Second listing. Developer audience, overlaps with the Kepler buyer | OPS | Day 17 |
| **HackerEarth** | Third listing. Their student base is pre-filtered for engineering | OPS | Day 17 |
| **Own site** | The authoritative source: prize table, rules, agents matrix, showcase, sponsor wall | EN | Day 7 |
| **Discord** | The Kepler's own Discord + the hackathon server. Setup help, announcements, an #announcements channel that is read-only for sponsors | OPS | Day 9 |
| **Telegram** | The hackathon group. Announcement channel + support group | OPS | Day 9 |
| **LinkedIn** | Founder + team + 25 ambassadors. The founder's personal post is the one that travels | MK | Day 9 |
| **Email** | Registration confirmation, licence, nudges, deadline reminders, winner mails. The highest-ROI channel we have | OPS | Day 8 |
| **YouTube** | One long-form "watch me build with Kepler" (30 min). It is the piece that converts a sceptic | EN | Day 13 |
| **WhatsApp Business** | Broadcast list for deadline reminders to participants. India uses WhatsApp | OPS | Day 12 |
| **Reddit** | r/developersIndia, r/india, r/indianstartups, student subreddits. Direct links, honest posts, no vote begging | MK | Day 10 |

### 10.4 The college co-host programme

50 cells. Each gets the same package.

**What they get:**
- A co-host badge ("Official Co-Host, Kepler National Hackathon 2026") and a
  certificate for their cell.
- A ready-to-post pack: 3 caption variants, 3 story templates, a poster in
  their own colours, and a track link with their name in it.
- A named Discord role and a private channel with the organisers.
- First look at their own registrations (their cell's signups, so they can
  report to their department).
- Priority judging fast-track: 3 submissions from a co-host cell skip the
  eligibility check queue.

**What we ask:**
- 3 posts in the first week, 2 in the second, 1 in the third.
- 55 registrations from their network.
- One person who can push a participant to complete their first Kepler run.

**The trap:** a cell that posts and drives signups but does not help people
build is a wasted cell. The fast-track is what buys that behaviour.

### 10.5 The ambassador programme

25 ambassadors, 55 registrations each, 20 hours of the event.

| Level | Registrations needed | Perks |
|---|---|---|
| Ambassador | 20 | A Kepler Certified badge, a LinkedIn recommendation, a sticker pack |
| Lead ambassador | 55 | Above + a co-host badge for their college + a written letter for their resume + early access to the showcase site |
| Campus lead | 150 | Above + a paid 1-month Kepler licence + a mention in the winners post |

Badges are real. "Kepler Certified Campus Lead" on a resume is worth more to
a student than a Rs 500 voucher, and it costs us one month of an
open-weight-only licence.

### 10.6 The maths that matters

**Cost per registration.** Our cash cost per registration should be **zero**.
The Rs 1 comes back. The prize money comes from sponsors. If we spend one
rupee of our own money per registration, we have violated the zero-cash
constraint for marketing, which does not exist - it is a stretch goal only.

**Cost per activation.** Zero for the same reason, except for the support
time. If support costs 12 minutes per struggling registrant, 4,000
strugglers is 800 hours. At 4 people, that is 200 hours each over 21 days -
10 hours a day. **This is the real cost of the plan, and it is people, not
money.** Budget OPS capacity for it, or the activation number collapses.

**Revenue per sponsor.** A Silver sponsor at Rs 25,000 against a participant
list of 11,000 rows is Rs 2.27 per row. A Title sponsor at Rs 3,00,000
against the same list is Rs 27 per row, plus a track, plus a reel slot. The
participant list is the product. The money is the price of the list plus the
brand.

---


### 10.7 The social portfolio: what runs where

Instagram is the engine. Everything else is a cheap amplifier pointed at the
same landing page. No channel gets its own content idea - each one recycles
an Instagram asset into its native shape.

| Channel | Role | Frequency | Native shape | Links to |
|---|---|---|---|---|
| **Instagram** | The engine. Where the audience is | 1 post + 1 story set daily, 3-4 reels/week | Reel, carousel, story | UTM `ig_hack_*` |
| **LinkedIn** | Reach into professionals, sponsors, hiring managers, colleges | 5 posts/week | Text post, carousel of slides | UTM `linkedin` |
| **X / Twitter** | Speed. Where devs talk | 3-4 posts/day, mostly replies | Thread, reply, screenshot | UTM `x` |
| **Discord** | Where participants finish the build | Daily activity | Setup help, daily build thread, showcase | UTM `discord` |
| **Telegram** | Where announcements land without an algorithm | 1-2 posts/day | Announcement, deadline | UTM `telegram` |
| **WhatsApp** | Deadline reminders. In India this is the channel that gets read | Broadcast on deadlines only | Text + link | UTM `whatsapp` |
| **YouTube** | The sceptic-converter | 3 videos in the whole event | 5-30 min build-along | UTM `youtube` |
| **Reddit** | Cheap, honest, targeted | 8 posts over the event | Text post | UTM `reddit` |
| **IG collab** | The Kepler account posting with the hackathon account | 6 collabs over the event | Collab post | Both UTM sets |

**Rule: one idea, seven shapes.** A single reel shot on a phone becomes:

1. Instagram reel
2. Instagram carousel (frames of the reel, with a text slide at the end)
3. Instagram story set (3 frames, one with the link sticker)
4. LinkedIn post (the idea written out, same footage)
5. X thread (5 tweets, the idea as a list)
6. Discord message (announcements channel)
7. Telegram announcement

One shoot, one idea, seven surfaces. That is why the content budget is a
phone and a person, not a studio.

### 10.8 LinkedIn playbook

LinkedIn is where sponsors, hiring managers and college faculty live. It is
the highest-value channel per follower and the one that takes the least time.
The founder's personal post is the one that travels; the hackathon account is
the archive.

| Post type | What it is | When |
|---|---|---|
| **The number** | A real metric from the event, with the source | 2x/week |
| **The build story** | One participant, what they built, what it does | 2x/week |
| **The founder take** | A genuine opinion about AI coding agents in 2026 | 1x/week |
| **The announcement** | Registration open, deadline, winners | As required |

**Script 1 - Day 3, the announcement (founder's personal account)**

> We are running something for engineering students in India, and I want to
> explain the part that makes it different.
>
> Most student hackathons give you free API credits. Ours does not.
>
> We are asking students to plug in the Claude or Codex subscription they
> **already pay for** and build with Kepler, an SDLC automation engine that runs
> on their own machine. Your subscription is your own. Your repo is your own.
> The tool is what we are giving you.
>
> 9-30 December 2026. Online, all India, free apart from a Rs 1 registration.
>
> If you are a student who has been meaning to actually ship something, this
> is a reason. Link in the comments.
>
> #buildusingkepler

**Script 2 - Day 8, registration open**

> Registration is open. 21 days, online, all of India.
>
> You bring your own AI subscription. You bring an idea. You leave with a
> deployed thing and a public repo.
>
> Registration is Rs 1. Not a filter for money - it is a filter for people who
> will actually start.
>
> [link]

**Script 3 - the metric post (repeat weekly)**

> Week 1 of Build using Kepler:
> - [X] students registered
> - [Y] first Kepler runs completed
> - [Z] repositories with a Kepler-created PR
>
> [Z] is the number that matters. A repository with a PR that Kepler opened and
> merged is proof the tool was used, not claimed.
>
> [link to the live counter]

**Script 4 - the founder take**

> I have watched a lot of "AI coding agent" demos this year. Almost all of them
> are the same demo.
>
> What convinced me that a tool is real is not the demo. It is when a stranger
> uses it on a problem I did not design, and it still works.
>
> That is what the next 21 days are for. [X] strangers, one hackathon, and a
> public record of what happened.
>
> If you have a subscription you already pay for, you have everything you need.

**Script 5 - the participant story (Day 15+, used 4x)**

> [Name], third-year [branch] at [college], had never used an SDLC automation
> tool before 9 December.
>
> On 19 December they shipped [one line on what it does]. The repo is public.
> The pull requests that built it were opened by Kepler.
>
> Here is the repo. Go look at it - that is the point.
>
> [link]

**Script 6 - the sponsor-facing post (sponsors and campus teams)**

> We are looking for partners for Build using Kepler.
>
> Not a logo on a poster. The deliverables are written down: a consented
> participant list, the adoption number for your product measured during the
> build, a named track prize, and a showcase page per project.
>
> College technical cells: co-host, get a badge and a certificate, and see
> your own registrations in real time. Rs 10,000-25,000.
>
> DM me. One-pager attached.

**LinkedIn rules**

- No emoji spam. One per post at most.
- The hook is the first line: a number, a name, or a claim.
- Test once per account whether the body link suppresses reach. Then pick one
  and stay consistent.
- Tag people and companies only where it is true and relevant.
- Reply to every comment on our posts within 4 hours during launch week.

### 10.9 X / Twitter playbook

X is where the argument happens. It is not where we recruit; it is where we
earn technical credibility that leaks into Instagram and LinkedIn.

| Move | Format | Frequency |
|---|---|---|
| **Build-in-public thread** | 8-10 posts, screen recordings, one thought per post | 2/week |
| **Sharp take** | One post, one claim, no link | 3/week |
| **Reply farming** | Genuine replies on other people's threads about AI coding agents | 15/day |
| **Participant amplification** | Quote a participant's PR or demo, with credit | As it happens |
| **Sponsor mention** | One post about a partner's contribution | As signed |

**The build-in-public thread**

> 1/ We are running a national student hackathon in India. Participants bring
> their own Claude or Codex subscription - no free credits. Here is what that
> looks like.
>
> 2/ The tool is Kepler. It runs on the student's machine. It reads the repo,
> plans the change, opens a PR, and reports what it lost.
>
> 3/ The bit I did not expect: it fails loudly. Here is a real failure from
> yesterday's run - [screenshot]. It told us which step it could not complete
> and why.
>
> 4/ That failure list is the most valuable thing we have collected in 21 days.
> Every entry is a place where a new user gets stuck.
>
> 5/ So the hackathon is also a stress test. 21 days, [X] students, their
> real projects. We are going to fix what breaks.
>
> 6/ If you are a student in India: 9-30 December, Rs 1 to register, [link]

**X rules**

- Reply more than you post. 15 genuine replies a day beats 3 posts.
- No engagement bait, no "RT if", no thread farms. Both get suppressed and
  both read as spam to the audience we want.
- Every participant gets credited by name. That is the cheapest good behaviour
  available and it makes participants evangelise for us.
- Never argue with a critic in public. Answer once, factually, and offer to
  take it to DMs.

### 10.10 Community: Discord, Telegram, WhatsApp

These three are where people actually finish the build. The social accounts
create the demand; the communities absorb it.

**Discord structure**

| Channel | Purpose | Who posts |
|---|---|---|
| `#announcements` | Read-only. Launch, deadlines, prize announcements | OPS only |
| `#setup-help` | The BYOM auth, install, licence | OPS + ENG, 2-hour SLA |
| `#build-log` | Daily thread: what did you build today | Everyone |
| `#showcase` | Share your demo, get feedback | Everyone |
| `#kepler-tips` | Patterns, snippets, prompts that worked | ENG |
| `#sponsors` | Partner introductions and their offers | OPS |
| `#sponsor-lounge` | Private, sponsor + organiser only | FOUNDER + OPS |

**Telegram structure**

| Channel | Purpose |
|---|---|
| `announcements` | One post per day max. Deadline, prize, results |
| `help` | Support. Same 2-hour SLA as Discord |
| `winners` | Read-only archive after 1 January |

**WhatsApp**

One broadcast list of registered participants. Used **only** for: the 24-hour
and 6-hour deadline nudges, and the winner message. Anything else goes to
email. WhatsApp broadcasts that are not load-bearing get muted, and a muted
channel is a channel with no reach.

**Community rituals**

| Ritual | When | What |
|---|---|---|
| **Daily build thread** | 10:00 IST daily | One pinned message: "today's goal", then everyone replies with a line |
| **Office hours** | 18:00 IST, Mon/Wed/Fri | 45 min, screen share, one host. Recorded and posted to the tips channel |
| **Friday demo thread** | Friday 17:00 IST | Three participants demo for 5 minutes each |
| **Leaderboard post** | Every Monday | Registrations, first runs, PRs. The number post goes out on every channel at once |
| **Warning post** | 72h before close | "Submissions close Wednesday 23:59 IST. Here is what is missing from your submission." |
| **Countdown** | 48h, 24h, 6h before close | Three posts on three channels each. No more |

**The rule that protects the community:** no participant is left waiting more
than 2 hours on a support question during 10:00-23:00 IST. That SLA is the
single thing that determines whether a participant finishes their build, and
the build is the whole event.

### 10.11 YouTube: three videos, not thirty

| # | Video | Length | When | Why |
|---|---|---|---|---|
| V-1 | "Build using Kepler: setup from zero to first PR" | 12 min | Day 8, launch day | Removes the single biggest blocker (setup). Pin it everywhere |
| V-2 | "Watch me build with Kepler, live, on a real repo" | 25 min | Day 15 | Converts sceptics. A real repo, real failures, no cuts |
| V-3 | "The best 5 things students built with Kepler" | 8 min | Day 31 | The winners reel, in long form, with the sponsors thanked |

One phone, one tripod, one microphone. Film V-1 and V-2 in one sitting on
Day 8. Do not buy a camera.

### 10.12 Creator and influencer outreach

Creators are not sponsors. They are the distribution layer. The hackathon is
their content for three weeks.

**Who to approach:** Indian AI/tech creators on Instagram, YouTube and LinkedIn
with 5,000-500,000 followers. The smaller ones convert better - a 20,000
follower dev creator drives more registrations than a 500,000 follower
generalist, and costs less to negotiate.

**The three creator formats**

| Format | Effort for them | Effort for us | Conversion |
|---|---|---|---|
| **Guest judge** | One 45-min call | We brief them | Highest. They bring their audience and their seriousness |
| **Co-created post** | They post our reel with their caption | We write the draft, they edit | Medium. Cheap, fast, low risk |
| **Full build-along** | They spend a day building with Kepler | We host, they film | Lowest volume, highest trust |

**The outreach message**

> Hi [Name],
>
> We are running **Build using Kepler**, a national student hackathon in India,
> 9-30 December. Students bring their own Claude or Codex subscription and
> build with Kepler, an SDLC automation engine that runs on their machine.
>
> The reason I am writing to you: your audience is exactly the people this is
> for, and the three weeks are genuinely interesting content. Not "sponsor us
> and post a logo" - the tool does the work, so a participant's repo and a
> real build-in-public are the story.
>
> Three ways, pick whichever fits:
> 1. Guest judge on the panel (45 min, remote)
> 2. Post our reel with your own caption (we send the draft)
> 3. Build something with Kepler yourself and film it
>
> No fee. If it works, this becomes a yearly thing with you in it.
>
> [FOUNDER]

**Rules**

- Never ask for a paid post before we have a live number to point at. After
  Day 8 we have registrations; before that we have nothing.
- A creator who says yes to judging gets the panel brief, the rubric, and a
  Kepler's-eye view of the entries. That is what makes good judges.
- Track creator posts with `utm_content=ig_creator_<name>` so we know which
  creator produced registrations, and pay that creator's fee in kind: first
  look at the entries, a private showcase, a Kepler licence.

### 10.13 Paid ads

Paid ads are a **sponsor deliverable** (locked decision). We run them when a
sponsor buys the placement, and the creative is ours, not theirs.

**If no sponsor buys ads, we run none.** Organiser money does not go into
ads. The Rs 1 covers our cost; it does not fund reach.

**The ad set structure**

| Campaign | Audience | Creative | Budget split |
|---|---|---|---|
| `KEPLERHACK-BROAD` | India, 18-25, engineering interest | The best-performing reel | 40% |
| `KEPLERHACK-LOOKALIKE` | 1% lookalike of registered students | The setup reel | 30% |
| `KEPLERHACK-RETARGET` | Form-starts who did not pay | The countdown carousel | 30% |

**The rule that decides the budget:** never spend on an ad until the organic
version of that exact creative has been tested for 48 hours. If it did not
work organically, paid will not fix it. Ads amplify what already works; they
do not create it.

**The one number that decides whether to keep spending:** cost per paid
registration. Target under Rs 150. At Rs 150, 1,000 registrations cost
Rs 1,50,000 - which only a Title sponsor buys.

### 10.14 The 31-day cross-channel calendar

One table the whole team reads. Every row is a real posting obligation. The
Instagram detail is in §9.3; this is the cross-channel view.

| Day | Date | Instagram | LinkedIn | X | Discord/TG | Email | Notes |
|---|---|---|---|---|---|---|---|
| 1 | Wed 2 Dec | Account created, bio set, first teaser | Founder: "we are running something" | Founder account warm-up | Server + channel created | - | Manual login Day 2 |
| 2 | Thu 3 Dec | Teaser reel | - | 3 replies | Announce channel | - | Sponsor wave 1 |
| 3 | Fri 4 Dec | What is Kepler reel | Script 1 announcement | Thread: why BYOM | - | - | Kepler account reshares |
| 4 | Sat 5 Dec | Setup reel part 1 | - | Setup thread | #setup-help staffed | - | Sponsor wave 2 |
| 5 | Sun 6 Dec | Story set only | - | Replies only | Weekend support roster | - | |
| 6 | Mon 7 Dec | Setup reel part 2 | Metric post #1 | Sharp take | Leaderboard post | - | Day 7 go/no-go |
| 7 | Tue 8 Dec | Registration open reel | Script 2 registration | Thread: 21 days | All channels announce | Launch email | **Launch** |
| 8 | Wed 9 Dec | Build window opens, daily counter starts | - | Replies | #build-log starts | Day 0 email | V-1 video published |
| 9 | Thu 10 Dec | Prize carousel | - | Participant quote | - | - | Sponsor wave 3 |
| 10 | Fri 11 Dec | Participant story 1 | Participant story | Demo thread | Office hours | - | Sponsor phone calls |
| 11 | Sat 12 Dec | Story set | - | Replies | - | - | |
| 12 | Sun 13 Dec | Story set | - | Replies | - | - | |
| 13 | Mon 14 Dec | How-to-build reel | Metric post #2 | Replies | Leaderboard | Weekly digest | Sponsor escalation |
| 14 | Tue 15 Dec | "What we learned" reel | Founder take | Loss-list thread | - | - | Sponsor wave 4 |
| 15 | Wed 16 Dec | Behind the build reel | - | Replies | Office hours | - | |
| 16 | Thu 17 Dec | Participant story 2 | Participant story | Participant quote | - | - | Sponsor phone calls |
| 17 | Fri 18 Dec | Reel: 1 week left | - | Replies | - | - | |
| 18 | Sat 19 Dec | Story set | - | Replies | - | - | |
| 19 | Sun 20 Dec | Story set | - | Replies | - | - | |
| 20 | Mon 21 Dec | Setup reel again (best performer) | Metric post #3 | Replies | Leaderboard | Weekly digest | V-2 video |
| 21 | Tue 22 Dec | Final-week teaser | - | Replies | - | - | |
| 22 | Wed 23 Dec | Reel: what you need to submit | - | Thread: submissions | Panel brief out | - | Panel locked |
| 23 | Thu 24 Dec | Story set | - | Replies | - | - | Holiday dip |
| 24 | Fri 25 Dec | Story set | - | Replies | - | - | Holiday dip |
| 25 | Sat 26 Dec | Story set | - | Replies | - | - | Holiday dip |
| 26 | Sun 27 Dec | Prize table (as funded) | Prize table | - | - | - | Final prize decision |
| 27 | Mon 28 Dec | 48-hour countdown | Countdown | Countdown | Warning post | Warning email | |
| 28 | Tue 29 Dec | 24-hour countdown | - | - | - | Nudge email | Last call |
| 29 | Wed 30 Dec | 6-hour countdown | - | - | - | 6-hour SMS/WA | **Submissions close 23:59 IST** |
| 30 | Thu 31 Dec | Judging day story | Judging thank-you | Replies | Live results channel | Judging underway | Judging |
| 31 | Fri 1 Jan | **Winners reel** | Winners post | Winners thread | Winners announced | Winner emails | Payouts + showcase live |

---

## 11. Judging plan and rules

### 11.1 The panel

Five judges. Locked by Day 24, signed, briefed, conflict-cleared.

| Seat | Who | What they bring |
|---|---|---|
| J1 | Founder, AiCharge Labs | The product. Final tie-break |
| J2 | A Kepler engineer (not the founder) | Whether it was actually built with Kepler, and how well |
| J3 | An outside developer or dev-tool engineer | An outside eye on the build quality |
| J4 | A hiring manager or engineering manager | Would this ship? Would I hire this person? |
| J5 | A student or an educator | Does this read as a great student project? Would I have wanted to build this at 19? |

**Why five.** Three is too few to catch a bad build. Seven makes a 45-minute
panel call impossible. Five is the number where a disagreement can be resolved
in one call.

**Why J5 is not optional.** Four of the five judges are founders and
engineers. They reward technical sophistication. J5 rewards "did this person
build something that matters to a person". Without J5, the winner is always
the most technically impressive project, which is not the same as the most
useful one.

**Judge conflict rule.** Any judge who has a professional or personal
relationship with a participant declares it and is removed from scoring that
submission. The declaration is signed on Day 24, and it is re-confirmed
whisper-style on Day 30.

### 11.2 Scoring rubric

Each judge scores 0-10 on five criteria, weighted. Scores are submitted
independently before the panel call, so nobody anchors on anybody.

| Criterion | Weight | What 10 looks like | What 4 looks like |
|---|---|---|---|
| **Use of Kepler** | 25% | Kepler did the work, and the participant can explain exactly what it did and why they structured it that way | Kepler was set up and mostly bypassed; the participant cannot say what it contributed |
| **Build quality** | 25% | It runs. The code is clean. The README explains how to run it. The tests pass | It runs on the author's machine, with no instructions |
| **Usefulness** | 20% | It solves a real problem for a real person, and the participant can name that person | It is technically impressive and solves nothing anyone asked for |
| **Originality** | 15% | Nobody else is building this | A tutorial project with the tutorial parts removed |
| **Story** | 15% | The 3-minute demo explains who it is for and what it does, without a single slide of text | There is no demo, or the demo is 40 slides |

**The three hard gates.** A submission that fails any of these cannot place
in the overall top 3, no matter how it scores. This protects the top-3 cash
prizes from being taken by a project that is not actually a Kepler build.

1. The validator returned `pass` or `manual_review` cleared by a human.
2. The team is eligible (students in India).
3. The build actually runs. Verified on Day 30 by opening the repo and
   following the README.

### 11.3 The live Q&A

The top 20 finalists do a 5-minute live session with the panel on Day 30,
before the panel call. Each finalist gets 3 minutes to demo and 2 minutes of
questions.

The questions are the same three for every finalist:
1. Walk us through one file in your repo and why it is structured that way.
2. What did Kepler actually build, and what did you have to build yourself?
3. Who is this for, and what happens to it after the hackathon?

**Question 2 is the anti-outsourcing question and it is asked to everyone.**
If the answer is vague, the build was outsourced.

The Q&A is announced in the rules from Day 1, so nobody is ambushed.

### 11.4 Track structure

Four tracks. Each track has a sponsor, a prize, and a judge who cares about
that domain.

| Track | Prize type | Who funds it | Who judges it |
|---|---|---|---|
| **T1. AI-native applications** | Tool credits / API credits / cash from the track sponsor | Track sponsor | J3 + J5 |
| **T2. Developer tooling and Kepler extensions** | Kepler licence + cash | Organiser + tool sponsors | J2 + J3 |
| **T3. Education and social impact** | Internship track / mentorship / cash | CSR-funded track if it lands, else the organiser's fallback | J4 + J5 |
| **T4. Enterprise and B2B workflows** | Cash + a pilot with the sponsor | Track sponsor | J1 + J4 |

**Track prizes are incentives, not cash, except where a sponsor funds cash.**
They are paid by the track sponsor directly, so the organiser never holds
that money.

**Track assignment** is self-declared at submission and confirmed by a judge.
A project that sits in two tracks is assigned to the one where it is
stronger.

### 11.5 Tie-breaking

In order, until there is a winner:
1. Highest Use of Kepler score.
2. Highest total score.
3. The build that a judge can demonstrate running on Day 30.
4. The founder's decision, recorded in writing with the reason.

Never: the most registrations, the most followers, the most social media
presence. Social reach is not a merit criterion and it is not a prize
criterion. Say this in the rules.

### 11.6 Rules document (the participant-facing version)

Ten points, written in plain language, published on Day 8 and linked from
every channel.

1. **Who can enter.** Engineering and technology students enrolled at an
   Indian institution on the submission date, 18 or older. Teams of 1 to 4.
2. **How you enter.** Register on the site and pay the Rs 1 fee. The fee is
   fully refundable on request at any time before submissions close.
3. **What you build.** Any working software. It must run, and it must be
   public.
4. **How to submit.** A public GitHub repo + a pull request created by
   Kepler + the submission form. The pull request is how we verify the build
   was made with Kepler. See [validator checks].
5. **The deadline.** Submissions close 30 December 2026 at 23:59 IST. Late
   submissions are not accepted.
6. **Optional, never required.** Posting a reel or a LinkedIn post with
   `#KeplerHackathon`. We will repost the good ones. It is not a condition
   of entry and it affects nothing.
7. **Prizes.** The table on the site, funded and paid by sponsors. Only
   funded prizes appear. Prizes are paid within 7 days of the announcement.
8. **Judging.** Five judges, a published rubric, a live Q&A for the top 20.
   Scoring is on the build, not on popularity.
9. **Originality.** Your work must be yours. We check for cloned and
   templated repositories, and the finalists answer live questions.
10. **Ownership and use.** You keep everything you build. You grant Kepler a
    non-exclusive, royalty-free licence to publish it in the showcase and
    our social and sales material. Ask to be removed and you will be, with
    nothing lost.


## 12. Compliance

### 12.1 Rules of the contest (Indian law)

A hackathon with judged submissions and merit-based prizes is a **skill
competition**, not a lottery. This determines everything else in this section.

**Statute version:** the Income-tax Act, 2025 is in force from 1 April 2026 and
governs this event. The erstwhile s.194B is now **s.393(3)** and s.194R is now
**s.393(1)**; rates and thresholds are unchanged. Old numbers are quoted in
brackets below because that is still the working vocabulary.

| Rule | Application |
|---|---|
| The Public Gambling Act, 1867 | A skill competition with prizes is **not** gambling, provided the prize is not purely by chance and the skill is genuine. Ours is judged on a published rubric, with judges and a live Q&A. |
| Prize pool limits | State lottery rules cap cash prizes for public schemes. **Because this is a skill competition and not a public lottery scheme, those caps do not apply.** We are running a private invitation-by-registration competition with judged merit prizes, not a lottery. |
| Prizes to minors | We are 18+. No minor-prize rules apply. |
| Skill-competition tax | **No TDS under s.393(3) (formerly 194B)** on prizes. Not a lottery, so the deduction does not apply. |
| 194R TDS | 10% under **s.393(1) (formerly 194R)** on prizes **over Rs 20,000** per recipient, unless a PAN is provided and a declaration is signed. Keep single prizes at or below Rs 20,000 where possible. |
| Prize income | Taxable in the winner's hands. Every prize email states this. |
| The Rs 1 fee | Consideration for participation rights. It is not a donation and it is not a sale of a lottery ticket. |
| The hackathon licence | A supply at Rs 1. GST applies on Rs 1. Total GST across 11,000 licences: about **Rs 1,866**. |
| Sponsorship fee | Supply of service. 18% GST, GST-inclusive pricing, GST invoice to the sponsor. |
| In-kind prizes | Supply without consideration. 18% GST on fair value. Keep in-kind prizes short and low-fair-value. |
| Promotional giveaways | Branded swag to participants, without consideration, is promotional, not a supply. |

**The accountant must confirm these positions before Day 8.** The founder
owns this. It is not a research task, it is a 30-minute call with whoever
does the books at AiCharge Labs.

### 12.2 Platform terms

| Platform | Constraint |
|---|---|
| Unstop | Their listing and payment terms apply. Their sponsorship product is separate from our own sponsor deals. |
| Devfolio / HackerEarth | Same. A listing is not a sponsorship. |
| Instagram / Meta | Branded-content disclosure for anything with a sponsor. No sharing incentives. No unlicensed music. |
| GitHub | Kepler acts as a GitHub App with narrow scopes: read repos the participant authorises, create PRs, read commit status. The App's permission justification goes in the App description. |
| Razorpay | Standard merchant terms. The dedicated prize account is a separate account. |

### 12.3 GST registration

One question the accountant answers on Day 1: **is AiCharge Labs already
registered for GST, and is it regular or composition?**

- If **regular**, we charge 18% on the sponsorship fee, issue a GST invoice,
  and pay the output tax.
- If **composition**, we cannot issue a GST invoice to sponsors. Most
  sponsors need the input credit. If we are on composition, either get
  regular registration before Day 8, or price the sponsorship fee without GST
  and say so plainly ("exclusive of GST, to be charged at 18% on invoice").

**Do not discover this on Day 8.** It is the one compliance item with a
hard deadline.

### 12.4 DPDP consent

The Digital Personal Data Protection Act, 2023 and the DPDP Rules, 2025.

**What we collect:** name, email, phone, college, year of study, GitHub
handle, which agent subscription, and the project details in the submission.

**The consent design.** Two separate, unticked checkboxes on the
registration form:

| Checkbox | Default | What it allows |
|---|---|---|
| "Contact me about this build and about future Kepler events." | Unchecked | Marketing email. Not required to participate. |
| "Share my registration details (name, email, college, year, GitHub handle, project) with sponsors of this hackathon." | Unchecked | **This is the consent that lets us sell the participant list.** Unchecked by default, and it is explicitly not required to enter. |

Both are optional. A participant who ticks neither can still register, pay,
build and submit. We tell them that on the form, so the consent is a real
choice and not a disguised condition.

**What we must do (the consent-gate obligations):**
- Notice the consent in clear language, at the point of collection, before
  the data is collected.
- Keep the notice and the consent versioned, and record which version each
  person ticked, with a timestamp.
- Let the participant withdraw consent at any time, and honour it: stop
  contacting them, and delete their row from any sponsor list not yet
  delivered.
- Publish a privacy policy on the site, linked from the registration form.
- Keep a record of the lawful purpose for each use: "event participation",
  "judging", "sponsor list delivery (with consent)", "event communications".

**What we must NOT do:**
- Pre-tick a consent box.
- Bundle the sponsor-sharing consent into "terms and conditions" acceptance.
- Give consent as a condition of entry.
- Sell data to anyone who did not get the consent, or deliver a list that
  includes people who did not tick the box.

**Retention.** Registration data is kept for 12 months after the event, then
deleted or anonymised. Sponsor list copies are the sponsor's to delete
under their own policy; we say so in the contract.

**Data fiduciary.** Once we hand a list to a sponsor, the sponsor is a data
fiduciary for that list and carries its own DPDP obligations. We say this in
the contract, and we hand over only the columns that were consented to.

### 12.5 The compliance checklist

| # | Item | Owner | Due | Done when |
|---|---|---|---|---|
| 1 | GST registration status confirmed; approach chosen | FO | Day 1 | Written answer from the accountant |
| 2 | Rules of the contest document drafted | OPS | Day 4 | 10 points, plain language |
| 3 | Privacy policy + DPDP notice published | OPS | Day 7 | Live on the site, linked from the form |
| 4 | Consent checkboxes live and unticked by default | EN | Day 7 | Screenshot in the tracker |
| 5 | Consent records versioned and timestamped | EN | Day 8 | Every row has a version + timestamp |
| 6 | Accountant confirms the tax positions under the **Income-tax Act, 2025** (s.393(3) and s.393(1), formerly 194B/194R; GST on prizes; GST on the Rs 1 licence) | FO | Day 6 | Written confirmation |
| 7 | Sponsorship agreement template with the GST clause | FO | Day 4 | One page, ready to sign |
| 8 | Prize declaration template (PAN, eligibility, TDS) | OPS | Day 20 | Ready before any payout |
| 9 | GitHub App permissions justified and minimal | EN | Day 5 | App description written |
| 10 | Rules and privacy policy linked from every channel post | MK | Day 8 | Checklist in the content tracker |
| 11 | Withdrawal-of-consent route live in the support inbox | OPS | Day 8 | A documented "withdraw" command |
| 12 | Data retention deletion job | EN | Day 30 | A job that runs on 1 Jan 2028 |

---

## 13. Instrumentation

Everything in this section exists so that on 31 December we can say what
happened, and on 2 January we can say why. No number in this document is
measured unless it has a source named here.

### 13.1 The one dashboard

One Google Sheet, tab `Master`, owned by OPS. It pulls from five places and
is read at the 10:00 IST standup. If a number is not on the Master tab, it does
not exist for the team.

| Block | Rows | Source | Refreshed |
|---|---|---|---|
| Funnel | 10 rows (§10.1) | Razorpay webhook + event table | hourly |
| Money | 8 rows (committed, received, pledged, in-kind, spent, prize pool, GST payable, balance) | Sponsors tab + bank statement | daily |
| Instagram | 12 rows (§9.12) | Instagram Insights export + UTM | daily |
| Support | 6 rows (open tickets, median first reply, unresolved >24h, auth-blocked users, licence issues, refunds) | Discord + support inbox | daily |
| Sponsors | 14 rows (§4.2) | Sponsors tab | daily |

### 13.2 The event table

One append-only table in Postgres (or Airtable if the stack is not ready).
Every meaningful action writes one row. Nothing else counts.

| Column | Type | Notes |
|---|---|---|
| `event_id` | uuid | primary key |
| `ts` | timestamptz | UTC, converted to IST for reporting |
| `actor_id` | text | participant `user_id`, or `anon:<ip_hash>` |
| `event` | text | from the controlled list below |
| `campaign` | text | `ig_hack_01`, `unstop`, `discord`, `college:<name>` |
| `source` | text | `instagram`, `unstop`, `devfolio`, `linkedin`, `discord`, `telegram`, `own_site`, `referral` |
| `props` | jsonb | small, flat, no PII beyond what the consent covers |

**Controlled event list.** Keep it short or the table becomes noise.

| Event | Fires when | Why we need it |
|---|---|---|
| `form_start` | participant opens the registration form | top of funnel, and the drop-off denominator |
| `form_submit` | form fields validate | separates "interested" from "entered details" |
| `payment_attempt` | Razorpay order created | payment-failure rate |
| `payment_success` | webhook `payment.captured` | **the paid-registration number** |
| `payment_failed` | webhook `payment.failed` | drop-off reason code |
| `licence_issued` | hackathon licence created | the number we promise in the sponsor deck |
| `install_done` | participant posts the onboarding ping | installation funnel |
| `auth_ok` | BYOM auth verified | the real activation event |
| `first_run` | Kepler completes its first cycle | **the leading indicator** |
| `pr_opened` | Kepler-created PR opened on the participant repo | provenance |
| `pr_merged` | PR merged | provenance depth |
| `submission` | valid submission recorded | the number that decides judging scale |
| `submission_invalid` | submission failed validation | reason code |
| `support_ticket` | help request opened | the real cost driver |

### 13.3 The Kepler telemetry signals

Kepler already exposes a local API on `127.0.0.1:8890`. In hackathon mode we
add nothing to it; we only ask participants to let a **one-way, opt-in
uploader** post these counters to the Kepler server once per hour, keyed by a
random per-device `install_id` that never maps back to a person unless the
participant voluntarily attaches it.

| Endpoint | Signal | Used for |
|---|---|---|
| `GET /api/cycle-stats` | cycles completed, per day | activation and depth of use |
| `GET /api/quality-summary` | quality score of the last cycle | build-quality trend across the cohort |
| `GET /api/skill-metrics` | which skills ran, how often | "what students actually build with Kepler" |
| `GET /api/losses` | failed steps and reasons | the single most useful product-feedback channel we will ever get |

The uploader is opt-in, off by default, and shows a plain-language switch in
the CLI: `Telemetry: off (on)`. The README for the hackathon says plainly what
is collected and what is not.

**Why `losses` is the highest-value item on this list.** A failed step in
10,000 students' runs is a ranked list of the exact places where Kepler
confuses people. No user research budget gets close to that.

### 13.4 The UTM scheme

Every link we post carries a UTM. One UTM per post, not per link.

```
?utm_source=instagram&utm_medium=organic&utm_campaign=keplerhack&utm_content={POST_ID}
```

| Source | Where |
|---|---|
| `instagram` | every IG post, reel, story link, bio link |
| `unstop` | the Unstop listing |
| `devfolio` | the Devfolio listing |
| `linkedin` | Kepler company page posts |
| `discord` | the pinned invite |
| `telegram` | the channel invite |
| `college_<slug>` | each college co-host's link |
| `amb_<id>` | each ambassador's personal link |

`utm_content` for Instagram is the post ID from §9.12, prefixed `ig_hack_` for
hackathon posts and `ig_kepler_` for Kepler product posts. That split is what
lets us compare "posts that sell the hackathon" against "posts that sell
Kepler".

### 13.5 The three numbers that decide success

| Number | Target | Why it is the one that matters |
|---|---|---|
| **First Kepler runs** | 3,000 | A registration is a claim. A completed cycle is proof the product works and the person stayed. |
| **Valid submissions** | 800 | This is what sponsors see. It is also the number that decides how hard we can judge. |
| **Paid registrations** | 11,000 | Reach and interest, but it is the least meaningful of the three. |

If we hit 1,000 first runs and 200 valid submissions, the hackathon was a
failure even though 11,000 people paid us one rupee.

### 13.6 Instrumentation build work

| # | Task | Owner | Due |
|---|---|---|---|
| I-1 | Event table schema + write API | ENG | Day 5 |
| I-2 | Razorpay webhook handler writing `payment_success` | ENG | Day 6 |
| I-3 | `form_start` / `form_submit` fired from the site | ENG | Day 6 |
| I-4 | One event per hour uploader (opt-in) | ENG | Day 10 |
| I-5 | Master dashboard sheet | OPS | Day 9 |
| I-6 | UTM generator + short-link service | ENG | Day 7 |
| I-7 | Instagram Insights manual export into the sheet | MKT | Day 12 |
| I-8 | Sponsor-facing reach report template | MKT | Day 14 |
| I-9 | Post-mortem data pull | OPS | Day 31 |

### 13.7 What we will not measure

Reach is not a result. Impressions are not a result. Follower count is not a
result. These are inputs to the funnel and we track them only so we can
compute the cost of the next registration.

---

## 14. Risk register

Every risk has an owner, a trigger that tells us it is happening, and a
response we have already agreed. A risk without a trigger is a worry.

| # | Risk | Likelihood | Impact | Trigger | Response | Owner |
|---|---|---|---|---|---|---|
| R-01 | **Windows BYOM auth blocks 70% of participants.** `kepler-claude-auth.sh` is Linux-only | High | Fatal | <30% of installs report `auth_ok` by Day 12 | Ship the documented manual path (Option B) inside 48h; if still <50% by Day 14, publish a WSL guide and staff the WSL help channel | ENG |
| R-02 | **Nobody signs up.** The funnel's top leaks above 4,000 | Medium | Fatal | <2,000 paid registrations by Day 14 | Trigger the pre-written Day-14 rescue: mass ambassador push, a second paid ad wave, a college-cell phone blitz, and an Unstop featured slot | MKT |
| R-03 | **No sponsorship.** We never announce a prize pool | Medium | High | <Rs 1,00,000 committed by Day 16 | Announce the Rs 20,000 fallback pool honestly (2 winners at Rs 10,000) and lead with the badge, certificate and Kepler Certified credential instead of cash | FOUNDER |
| R-04 | **A sponsor signs but never pays** | High | Medium | Contract sent, no PO by Day 22 | Chase weekly; the deal sheet says 50% advance; after 21 days the logo comes off the site | OPS |
| R-05 | **Judging panel falls through.** A judge drops on Day 27 | Medium | High | Any judge has not confirmed by Day 23 | J5 (student/educator seat) is the bench; keep 2 backups warm from Day 15 | FOUNDER |
| R-06 | **Cheating via forks.** Participants fork a tutorial repo | High | Medium | >5% of submissions share a parent repo | Dedup rule already written (§8.4): same parent repo + near-identical tree = one entry, the earliest submitter | OPS |
| R-07 | **Outsourcing.** A participant hires a freelancer to build | Medium | High | PR contains no Kepler marker, or the same account appears on many PRs | The live Q&A question Q2 (§11.5) plus the marker requirement. Missing marker = ineligible, not penalised | OPS |
| R-08 | **Submissions collapse into a handful of "projects"** | Medium | Medium | <300 valid submissions at Day 27 | Publish the top-10 partial leaderboard on Day 27 to pull in the tail | MKT |
| R-09 | **Prize payment failure** (winner's account details wrong) | Medium | Medium | Any winner has not supplied bank details by Day 31 | 7-day window with two reminders; hold the prize, publish the runner-up | OPS |
| R-10 | **Instagram reach collapses.** A reel flops | Medium | Medium | Reach below 40% of the 30-day rolling average on two consecutive posts | Kill the format per §9.13 thresholds; move budget to the format that is working, not to a new idea | MKT |
| R-11 | **Meta policy violation** on a promotion post | Low | High | Any post flagged or reach suppressed | The 12-point pre-publish gate (§9.15) is mandatory. No sharing-as-condition, no prize for posts, no incentivised tagging | MKT |
| R-12 | **Data consent challenge** (participant alleges misuse) | Low | High | A complaint, a notice, or a DPO email | We sold data under DPDP opt-in consent (§12.4). Every sale records the consent text version and the timestamp | FOUNDER |
| R-13 | **The platform listing is rejected** (Unstop/Devfolio quality bar) | Medium | Medium | Rejection email | Each listing has a fallback: Devfolio then HackerEarth then own site. Apply to all three on Day 8 in parallel | MKT |
| R-14 | **A sponsor's clause conflicts with our terms** | Medium | Medium | Any redline on the IP clause or the data-sale clause | The IP clause is fixed: participants keep ownership, Kepler gets a non-exclusive royalty-free licence to publish. The data clause: the sponsor gets names and emails, not payment data | FOUNDER |
| R-15 | **The build window is too short** (3 weeks of build time) | Medium | Medium | <30% of registered users have run Kepler by Day 16 | Shift effort to the onboarding reel and the Discord office hours, not to a longer window. The dates are fixed | ENG |
| R-16 | **Holiday dip, 24-26 December** | Certain | Low | Registration rate drops ~50% in that window | Planned (§3, W3). Push the heavy content before Day 22, use the dip for judging prep | MKT |
| R-17 | **Kepler crash or regression during the event** | Medium | High | Support tickets about crashes >20/day | Freeze the Kepler codebase to a release branch on Day 8. Only fixes, no features, for the rest of the event | ENG |
| R-18 | **A model provider changes its API** mid-event | Low | High | Any adapter test failure | The BYOM model means the provider is the participant's problem, not ours. We keep the adapter surface small and documented | ENG |
| R-19 | **Prize pool is announced and then shrinks** | Low | High | Any late sponsor withdrawal | The announcement rule (§5.5): announce only signed amounts. If a sponsor defaults, the pool falls and we say so publicly within 24h | FOUNDER |
| R-20 | **The team burns out.** 4 people, 31 days, one event | High | Medium | Two consecutive days with missed standup | Sunday 26 December is declared a no-work day except judging prep. The founder owns saying no to new asks | FOUNDER |

### 14.1 The three we actually worry about

**R-01 (Windows auth)** is the only one that can kill the event on its own.
It is also the only one with a technical fix that is not marketing. It gets
the founder's personal attention every day until it is closed.

**R-02 (no signups)** is the second. It is bought with money we do not have,
so it is bought with reach: ambassadors, college cells, and the Kepler product
account's existing audience. The Kepler account is the one audience we
already own and it costs nothing. That is why §9 pushes the Kepler account
reshare into Day 3, not Day 8.

**R-03 (no sponsorship)** is the third, and it is survivable. The fallback is
Rs 20,000 and two cash winners. The badge, the certificate, the Kepler
Certified credential and the showcase slot are worth more to a student than
Rs 10,000, and they cost us nothing. The event survives a sponsorship
failure. It does not survive an auth failure.

### 14.2 The Day 7 go/no-go

One meeting, 45 minutes, Day 7 evening. Three questions:

1. Do we have a working Windows install path? (Yes/No)
2. Do we have Rs 50,000 committed? (Yes/No)
3. Is the Unstop listing submitted? (Yes/No)

Two "no" answers on Day 7 means we do not open registration on Day 8. We
push to Day 10 and compress the build window by two days. Three "no" answers
means we postpone the announcement of the prize pool and run the event as a
Rs 20,000 community build with an open date.

This gate exists because the alternative is opening registration we cannot
serve, which costs more trust than a two-day delay.

---

## 15. Platform stack and what it costs

The organiser contributes zero cash to prizes, but the event still has a
running cost. Here is every rupee the event itself needs, and who pays it.

### 15.1 The stack

| Need | Choice | Why this one | Cost to us |
|---|---|---|---|
| Registration form | Own site (Next.js) or Unstop's built-in form | We need a Razorpay Rs 1 checkout; Unstop's form does not do custom payments under our account | Hosting only |
| Payment | Razorpay Checkout, Rs 1, standard order | Cheapest compliant route; webhooks settle to a dedicated prize account | 2% per txn + GST on the fee. On 11,000 x Rs 1 = about Rs 300. Trivial |
| Prize account | Separate current account, Razorpay settlements only | Keeps the prize money clean and auditable | Nil |
| Website | Static pages on a CDN (Vercel/Cloudflare Pages) | We are not running an app; we are running a form and a content site | Free tier |
| Landing + docs | Next.js + MDX on the same host | One deploy, one domain, one thing to keep alive | Free tier |
| Community | Discord for support, Telegram for announcements | Discord for support threads, Telegram for broadcast (students join Telegram more readily) | Free / Rs 0-500 for Nitro-style perks |
| Email | A transactional provider (Resend/Postmark) + a broadcast list | Webhook-triggered licence email must be reliable | Free tier covers 11,000 |
| Spreadsheets | Google Sheets | The tracker and the dashboard | Nil |
| Form responses mirror | Google Sheets (a copy of the form) | Backup if our form breaks | Nil |
| Sponsor deck | PPTX generated once, updated weekly | Sponsors ask for a deck before they ask for a call | Nil |
| Analytics | Our own event table + Instagram Insights | No third-party tracker on a page collecting emails | Nil |
| Code hosting | GitHub (free org) | Participants need it anyway | Nil |
| PR verification | GitHub REST API, `GET /repos/{owner}/{repo}/pulls` | One call proves provenance | Nil (rate limits: 5,000/hr authenticated — far above our volume) |
| Live session | Google Meet or a Zoom free plan | Only one or two calls in the whole event | Nil |
| Design | Canva/Figma free tier | Post templates, story templates, sponsor one-pager | Nil |
| Video | Phone + CapCut | Reels are shot on a phone; no studio | Nil |

### 15.2 Total event cost, organiser borne

| Item | Amount | Note |
|---|---|---|
| Hosting, email, forms | Rs 0 | Free tiers cover the volume |
| Razorpay fees on Rs 1 | ~Rs 300 | Recovered from the fee itself? No. The Rs 1 goes to the prize account. This is an organiser cost |
| Discord/Zoom extras | Rs 500 | Optional |
| Posters and college printouts | Rs 2,000-5,000 | 50 cells x ~Rs 60-100 for A4 + QR |
| Travel for 2 judging/hiring trips | Rs 0-8,000 | Zero if the panel is remote |
| Design and video | Rs 0 | Phone + Canva |
| **Total** | **Rs 3,000-14,000** | Against a prize pool we do not fund |

That is the whole organiser cash exposure: **under Rs 15,000**. This is the
number to put in front of the founder when someone says the event costs a
lakh. It does not.

### 15.3 What a sponsor buys, and what it costs us

| Deliverable | Cost to us | Sold for |
|---|---|---|
| Logo on site + social | Rs 0 | Silver, Rs 25,000 |
| Named track prize | Rs 0 cash if in-kind | Rs 25,000-2,00,000 |
| Participant list (name, email, college, year, GitHub) | Rs 0 | Included in Gold+ |
| Participant adoption number ("N students ran Kepler with your API") | Rs 0 | Included in Gold+ |
| Showcase page with the winner's project | Rs 0 | Included in Title |
| Kepler reach report (students + their agents + their projects) | Rs 0 | Included in Title |
| Recruitment: 4 resume screens + 2 interview slots | ~Rs 2,000-5,000 in founder time | Included in Title |
| Paid ad spend for the sponsor's brand | Rs 0 to us, Rs to the sponsor | Add-on, Rs 15,000-40,000 |

The whole sponsor proposition is cheap for us because the currency is
attention and access, not cash.

### 15.4 Sponsor money rules

1. **Sponsorship money is never operating money.** It goes to the prize
   account and is only spent on prizes.
2. **A sponsorship is a sale.** 18% GST applies and we issue a GST invoice.
   The sponsor pays GST-inclusive amounts; we remit the GST.
3. **An in-kind prize is also a sale** at fair value, 18% GST. If we give a
   sponsor logo placement worth Rs 25,000 as the "prize" for a Rs 30,000
   sponsorship, that is a supply and needs a GST invoice. Simpler: sell the
   sponsorship at Rs 25,000 GST-inclusive and give the prize separately as
   in-kind, invoiced at fair value.
4. **We do not sell the participant list to more than three sponsors.** The
   consent (§12.4) says "our sponsors and partners". Three is the number
   that keeps the word true.
5. **No model credits are sold** (§4.1). Under BYOM the participant brings
   the tokens, so a sponsor cannot buy reach through our token cost.

### 15.5 The prize account

| Property | Value |
|---|---|
| Type | Current account, separate from the operating account |
| Incoming | Razorpay settlements (Rs 1 x N) + sponsor sponsorship transfers |
| Outgoing | Prize payouts only, on Day 31 and after |
| Record | Every inbound and outbound with a counterparty line in the tracker |
| Never | Salary, travel, printing, ads, or anything else |

The Rs 1 is not pool money (locked decision) but it is not operating money
either. It sits in the prize account and is used for prize-adjacent costs
only, or it is refunded to participants who ask within the window.

---

## 16. Open decisions

Everything here is still undecided. Each has an owner and a date. Nothing on
this list blocks the Day 8 launch except D-1.

| # | Decision | Why it is still open | Owner | Decide by |
|---|---|---|---|---|
| D-1 | **The Windows BYOM auth path.** Port `kepler-claude-auth.sh`, ship a documented manual path, or push WSL? | ~70% of Indian students are on Windows and the script is Linux-only. Recommendation: documented manual path by Day 5 as the safe floor, port in parallel | ENG | **Day 5** |
| D-2 | **The PR marker format.** Trailer vs label, and the run-id scheme | Must be cheap enough that Kepler emits it on every PR without thinking about it. Draft: `<!-- kepler:hackathon v=1 run=<id> -->` in the PR body, plus a `kepler-hackathon` label | ENG | Day 8 |
| D-3 | **Hackathon licence bulk issuance** | 11,000 participants x 1 seat x 1 month. A dedicated tier, or a signed key? A signed token the local engine verifies offline is the clean answer, but it needs a verification path that does not phone home | ENG | Day 9 |
| D-4 | **Judging panel names** | The structure is designed (§11). The names are not. We need a founder-side panel for prestige and an outside developer for credibility | FOUNDER | Day 20 |
| D-5 | **Showcase lead capture** | How a showcase visitor becomes a Kepler sales lead, and what consent we ask for | FOUNDER + EN | Day 26 |
| D-6 | **The Rs 1 refund rule** | Recommended: refundable on request until submissions close, minus the Rs 1. Needs to be in the form and the rules page | FOUNDER | Day 7 |
| D-7 | **Which agent matrix is public on Day 1** | Claude and Codex are confirmed. Ollama shim exists. Antigravity is unverified and should not be advertised until it works | ENG | Day 5 |
| D-8 | **The final prize table** | Depends on what is funded by Day 26. If only Rs 20,000, the table is Rs 10,000 + Rs 10,000 and the non-cash table does the work | FOUNDER | Day 26 |

### 16.1 The questions only the founder can answer

1. Which two of the 25 ambassador slots get the founder's personal outreach?
2. Are we willing to say "no free API credits" in the very first Instagram post,
   when the two biggest student hackathons are running with credits?
3. If we reach 3,000 registrations instead of 11,000, do we still announce a
   prize pool, or switch to a badge-led event and keep the cash small?
4. Which single sponsor gets first refusal on the Title slot?
5. Do we want a physical awards presence, or is the showcase site enough?

---

## 17. Templates and checklists

Copy-paste artefacts. Fill the bracketed parts and send.

### 17.1 The participant rules document

> **Build using Kepler** - the official rules
>
> 1. **Who can enter.** Any engineering student currently enrolled in a college
>    or university in India. One person may register once. Teams of up to 4 are
>    allowed; every member registers and pays separately.
> 2. **When.** Registration 8-29 December 2026. Build window 9-29 December.
>    Submissions close 30 December 2026 at 23:59 IST.
> 3. **What it costs.** Rs 1 at registration. Refundable on request before
>    submissions close. That is the only payment. There is no entry fee for
>    team members beyond their own registration.
> 4. **What you must bring.** Your own AI agent subscription - Claude Code,
>    Codex, or any other supported agent - and your own machine. We do not
>    provide API credits and we do not provide a model.
> 5. **What you must build.** A working application that uses Kepler. The
>    submission must include a public repository, a live or runnable demo, a
>    short description, and at least one pull request opened and merged by
>    Kepler. We verify the PR through the GitHub API. A repo without a
>    Kepler-created PR is not a submission.
> 6. **What you must post.** One Instagram post or reel about what you built,
>    tagging the hackathon account and linking your repo. We ask, we do not
>    validate. We will not disqualify you for a missing post, but we will not
>    feature you without one.
> 7. **Intellectual property.** You keep ownership of everything you build.
>    You grant Kepler a non-exclusive, royalty-free licence to publish your
>    project, screenshots and description on the showcase site and in our
>    social channels.
> 8. **Judging.** A panel of five judges scores every submission on a published
>    rubric. The top 20 are invited to a live Q&A. No popularity metric counts.
> 9. **Prizes.** The prize table shows only funded prizes. If a prize is
>    withdrawn by its sponsor, it is removed from the table and the change is
>    posted publicly.
> 10. **Data.** We collect your name, email, college, year, GitHub handle and
>    agent used. We use it to run the event, to support you, and - only if you
>    tick the box - to share it with our sponsors and partners. You can ask us
>    to delete it at any time.

### 17.2 The sponsor one-pager

> **Build using Kepler** - sponsorship one-pager
>
> **The event.** A 21-day online national hackathon for engineering students
> across India, 9-30 December 2026. Online, so it reaches every state.
>
> **The differentiator.** Participants bring their own Claude or Codex
> subscription. No free API credits are handed out. Your product is not
> competing with a giveaway - it is competing with what a student already
> pays for.
>
> **The audience.** [X] registered engineering students, [Y] completed Kepler
> runs, [Z] repositories with Kepler-created pull requests. Average age 20.
> [X]% from tier-2 and tier-3 cities. [Y]% already paying for an AI tool.
>
> **What you get.** Written deliverables, not vibes: the consented participant
> list, the adoption number for your product measured during the build, a
> named track prize, a public showcase page, and a slot in the announcement.
>
> **What it costs.** [Rs X] GST-inclusive. One invoice.
>
> **The sponsor profile we send you** is one page. This one-pager is the
> first thing you get.

### 17.3 The day-1 checklist

Nothing starts until these are done.

- [ ] Instagram account created, business account, handle secured
- [ ] Manual login completed on the phone (MCP is not connected)
- [ ] Bio written, link set to the landing page
- [ ] Landing page live with the rules, the agent matrix and the Rs 1 form
- [ ] Razorpay account created, Rs 1 product configured, webhook URL set
- [ ] Prize account opened, separate from operating
- [ ] GitHub org created, `kepler-hackathon` repo for the rules and templates
- [ ] Discord server created, channels from §10.10
- [ ] Telegram group + announcement channel created
- [ ] Google Sheet tracker created, 5 tabs from §2
- [ ] Event table schema created, 13 events from §13.2
- [ ] Kepler's hackathon mode flag behind a flag, default off
- [ ] Sponsor wave 1 list of 12 with named contacts and emails
- [ ] First 3 Instagram story templates designed
- [ ] Phone tripod and microphone ready (for V-1 and V-2, filmed Day 8)
- [ ] Someone named for the 2-hour support SLA on Day 8

### 17.4 The launch-day checklist (Day 8)

- [ ] Unstop listing live
- [ ] Devfolio listing live
- [ ] Own site live and form tested end to end with a real Rs 1 payment
- [ ] Licence issued and email received by the test account
- [ ] Discord and Telegram announcement posted
- [ ] Instagram registration reel scheduled
- [ ] LinkedIn registration post scheduled
- [ ] Kepler account collab post scheduled
- [ ] Launch email to the waitlist sent
- [ ] 25 ambassadors messaged with their link and their first assignment
- [ ] 50 college cells messaged with their pack
- [ ] Support rota staffed 10:00-23:00 IST
- [ ] V-1 video published

### 17.5 The submission-night checklist (Day 29)

- [ ] 6-hour countdown posted on Instagram, Discord, Telegram, LinkedIn
- [ ] 6-hour email to everyone who started the form and did not pay
- [ ] 6-hour WhatsApp broadcast to registered participants
- [ ] Submission form tested with a real submission
- [ ] Validator run against 5 test repos
- [ ] Judges have the rubric, the tie-break order and the Q&A questions
- [ ] Prize table final, with only funded prizes, ready to publish
- [ ] Payment details collection form ready for winners
- [ ] Showcase site skeleton ready with placeholder data
- [ ] Someone awake at 23:59 to close the form and take the last screenshot

### 17.6 The winner's-day checklist (Day 31)

- [ ] Winners reel published on Instagram at 10:00 IST
- [ ] LinkedIn winners post published
- [ ] Discord and Telegram announcements sent
- [ ] Email to all 11,000 registered participants sent
- [ ] Winner emails sent with the amount, the payment form and the deadline
- [ ] Showcase site live with all valid submissions
- [ ] Sponsors thanked publicly, one post each, with their logo
- [ ] Sponsor delivery report drafted (numbers from §4.2)
- [ ] Payouts initiated to the prize account transfer list
- [ ] Post-mortem data pull scheduled
- [ ] Public thank-you to the college cells and ambassadors, named

### 17.7 The one-paragraph answer to "why should I sponsor this?"

> 10,000 Indian engineering students who already pay for AI tools are going to
> build with your product for three weeks, and we will tell you exactly how
> many of them used it. We do not hand out free API credits, so you are not
> competing with a giveaway - you are competing with what the student already
> pays for. You get the consented participant list, the adoption number, a
> named prize on the winners page, and a slot in the announcement. You do not
> build the event, the platform, the panel or the audience. You write a cheque.

