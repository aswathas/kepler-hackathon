---
name: aswath-hackathon-ops
description: Use when running a live event launch end to end — listing it on hackathon platforms, regenerating promo assets, tracking registration numbers, or sending team updates — and when handing that work to a co-organiser.
---

# Hackathon ops

How to run the operational side of a live hackathon from one repo: the listings,
the assets, the numbers, and the team channel.

## The rule that makes it work

**One file holds every number.** `FACTS.md` at the repo root. Fee, prize tiers,
close date, winners date, tracks, links. Posters, listings, captions and team
messages all read from it. If a number is wrong, it is wrong in exactly one place
and one command fixes everything downstream.

Never type a number from memory, from an old plan document, or from another
platform's page. If a field asks for something `FACTS.md` does not answer, stop and
ask. An invented number on a public listing is worse than a missing listing,
because someone will hold you to it.

## Step 1 — Establish truth before touching anything

Plans rot. A plan written for a 31-day event with a sponsor-funded pool does not
describe a 21-day event with a self-funded one. Reconcile before you market.

1. Read the repo plan documents for intent and reasoning.
2. Read the **live** payment/registration API for what is actually charged and when
   it closes. This beats every document.
3. Write the difference down explicitly in `FACTS.md` and in the README, so nobody
   markets the stale number.

What to capture: fee, currency, close timestamp, prize tiers with cash and
in-kind separated, tracks, referral bonus, live registration count.

Do not skip this because a plan document looks authoritative. A plan describes
what was intended; the API describes what a student will actually pay.

## Step 2 — Repo layout

```
FACTS.md                     the only numbers
assets/
  templates/poster.html      one template, all messages and sizes
  render.ps1                 renders every variant and size
  export/                    generated PNGs, never hand-edited
platform-registration/
  README.md                  order, gates, done-criteria
  TEAMMATE-BRIEF.md          one page for whoever executes
  COPY-BANK.md               reusable paragraphs
  ASSETS.md                  which poster, which size
  <platform>/README.md       how to do that platform: gates, steps, traps
  <platform>/LISTING.md      finished student-facing text, paste-ready
  <platform>/posters/        that platform's images
tracker/README.md            what is live, daily numbers, weekly review
comms/README.md              team update templates
```

Two files per platform, and the split matters: `README.md` is for the organiser
(how), `LISTING.md` is for the student (what they read). Mixing them means write
once and maintain twice.

## Step 3 — Listing order

Order by where the audience actually is, not by which platform is easiest. Look up
a current aggregator count before deciding — the ranking shifts year to year.

The shape to expect:

| Position | Kind of platform | Gate to expect |
|---|---|---|
| 1–2 | The big two for the region and audience | Org verification, or a background-check email. Days, not minutes. |
| 3 | Global listing with a public project gallery | Self-serve |
| 4 | Free aggregators | Submit a link |
| 5+ | Niche or hiring-oriented platforms | Often not worth the time |

**Start the gated ones first, same day.** A verification queue is the only thing
in the plan that can silently eat a week. Submit the gated platform, then do a
self-serve one while you wait. Never block the whole week on one approval.

**Do the cheap aggregators even though they look trivial.** They cost minutes and
they show up in the exact search a student runs.

## Step 4 — Assets

Render, do not design. One HTML template, N messages, M sizes, one command. Every
change to copy is a re-render, never a redesign.

Non-negotiables for the renderer:
- No npm or pip install. Use a browser that is already on the machine
  (Chrome/Edge headless + `--screenshot`). A teammate must be able to run it on a
  fresh clone.
- Deterministic output paths so the folders stay in sync.
- The script copies each platform's chosen assets into that platform's folder, so
  nobody hunts for the right file.

**The legibility test is the only test that matters.** Shrink the square poster to
about 200px and look at it. Exactly three things must survive: the headline, the
prize number, the call to action. If any of them vanishes, the layout is wrong —
fix the template, not the individual file.

Sizes to produce for social plus listing banners: square feed, portrait feed,
story, landscape link preview, wide post.

## Step 5 — Team channel

One group, one message a day, two numbers at the top: paid registrations and
listings live. Everything else is detail.

Message shape:

```
<EVENT> — daily brief, <date>

REGISTRATIONS: <n> paid (yesterday: <n>)
LISTINGS LIVE: <x> of <y>

DONE YESTERDAY
- ...

TODAY
- <owner>: ...

BLOCKED
- ..., needs <who>
```

Rules that keep it useful:
- Name the owner for every line. "We will do X" is not a line.
- State the deadline as a date, not "soon".
- Put the repo link and the exact command to pull at the top of any handoff
  message.
- Do not announce a prize number the team has not agreed, even if it is in the
  repo. Money is the organiser's line to hold.

## Step 6 — Cadence

| When | What |
|---|---|
| Daily | Read the live registration count, write it in `tracker/`. Send the brief. |
| Weekly | Compare channel contribution. Cut any channel producing signups but no installs/activation. |
| On any number change | Update `FACTS.md` → re-render → re-publish the listings that quote it → tell the team in one message. |

**Registrations are the vanity number.** The number that decides whether to keep
spending is activation — installs and first real use. If the event has a step
between paying and building, that step is the funnel, and support at that step is
the highest-return work available.

## Step 7 — Split work by lane, not by task

Three lanes, one owner each, and nobody crosses:

| Lane | Owns |
|---|---|
| Listings and reach | Every platform, every listing, the aggregator submissions |
| Assets and content | Posters, captions, the posting calendar |
| Product and funnel | The page, the payment flow, the activation path |

Write the split in the handoff message with a name against each. Then ask for a
reply confirming the split — an unconfirmed split means two people do the same
platform and one does none.

## Adapting this to a new event

Change these and nothing else:

1. `FACTS.md` — the numbers.
2. `assets/templates/poster.html` — brand tokens (accent, background, ink) and the
   variant copy blocks.
3. The platform list in `platform-registration/` — re-check the aggregator count,
   because the ranking changes.
4. `tracker/` — the target number, derived from the days actually left, not from
   the original ambition.

Keep the structure. The structure is the reusable part.

## Red flags

- A number in a poster that is not in `FACTS.md`.
- Publishing a listing without reading the fee and close date out loud once.
- Collection of the entry fee split across two systems.
- Waiting on an approval queue instead of doing a self-serve platform in parallel.
- A target number from an old plan document still being quoted.
- A team message with no owner and no date.
- Hand-editing a generated asset.
- Announcing prize money the team has not agreed to.

## Common mistakes

- Treating the plan document as the price list. The live API is the price list.
- Building all assets before writing the facts sheet, then re-doing them.
- Designing posters by hand for each platform instead of rendering variants.
- Checking the poster at full size and never at thumbnail size.
- Assuming the biggest platform is available; its organisation gate may be closed
  to you for days.
- Reporting registrations without reporting activation.
