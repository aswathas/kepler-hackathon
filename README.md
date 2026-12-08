# Build using Kepler — Kepler National Hackathon 2026–27

Planning repository for **"Build using Kepler"**, a 31-day national online
hackathon for Indian engineering students, run by AiCharge Labs (Kepler /
KeplerCrew).

**Event window:** Wed 2 Dec 2026 → Fri 1 Jan 2027 (31 days)
**Build window:** Wed 9 Dec → Wed 30 Dec 2026
**Submissions close:** Wed 30 Dec 2026, 23:59 IST
**Judging:** Thu 31 Dec 2026 · **Winners:** Fri 1 Jan 2027

The one idea that drives everything: participants bring the **Claude or Codex
subscription they already pay for** and build with Kepler. There are no free
API credits. Provenance is a **Kepler-created pull request**, verifiable in one
GitHub API call.

## What's here

| Path | What it is |
|---|---|
| **`FACTS.md`** | **The only file with numbers. Fee, prizes, dates, links. Everything reads from it.** |
| **`platform-registration/`** | **Per-platform listing packs: guides, copy, posters, checklists. Start at its `TEAMMATE-BRIEF.md`.** |
| `assets/` | Poster template and renderer — one template, 36 exports |
| `tracker/` | Which listings are live, and the daily registration count |
| `comms/` | WhatsApp brief templates for the organiser team |
| `skills/aswath-hackathon-ops/` | The procedure this repo was built from — read it before changing the structure |
| `docs/superpowers/specs/2026-12-02-kepler-hackathon-design.md` | The design: intent, goals, constraints, options considered, the chosen approach |
| `docs/superpowers/specs/2026-12-02-kepler-hackathon-master-plan.md` | The operating document: roles, 31-day calendar, sponsorship, prizes, compliance, instrumentation, risk register, templates |
| `docs/superpowers/specs/2026-12-08-kepler-hackathon-growth-design.md` | The current growth spec — reconciles this plan with what the live site actually sells |
| `docs/hackathon/kepler-hackathon-plan.pdf` | The two planning documents combined into one shareable PDF |
| `docs/hackathon/kepler-hackathon-plan.html` | The HTML the PDF is rendered from |
| `scripts/build_hackathon_pdf.py` | Builds the PDF and HTML from the two markdown sources |

> **The plan docs and the live site disagree, and the live site wins.**
> The Dec 2026 plan describes a ₹1 entry fee and a sponsored ₹10,00,000 pool. The
> live site charges **₹49**, closes **29 December 2026**, and awards **₹80,000 in
> total value** to first place, funded by AiChargeLabs. `FACTS.md` records what is
> actually live. Treat the older docs as the reasoning, not the price list.

## Render the posters

One template, six messages, six sizes. Requires only Chrome or Edge — no npm, no pip.

```powershell
.\assets\render.ps1                    # all 36 files into assets/export/
.\assets\render.ps1 -Variant prizes    # one variant, all sizes
```

The script also copies each platform's chosen assets into
`platform-registration/<platform>/posters/`.


Raw research scratch (scraped pages, dumps) is intentionally untracked — see
`.gitignore`.

## Rebuild the PDF

Requires Python 3 with `markdown` and `xhtml2pdf`.

```bash
pip install markdown xhtml2pdf
python scripts/build_hackathon_pdf.py
```

Output lands in `docs/hackathon/`. The script embeds Segoe UI and Consolas from
`docs/hackathon/fonts/`, so the PDF is portable and does not depend on fonts
installed on the reader's machine.

### Rendering note

The bundled Segoe UI subset has no glyph for `→` (U+2192) or `₹` (U+20B9).
The sources use `-` and `Rs ` instead so those characters never render as blank
boxes. Keep it that way if you edit the markdown.

## The four lanes

| Lane | Owns |
|---|---|
| **FO** — Founder and Sponsor | Every money commitment, sponsorship pipeline, final prize table, all external approval |
| **EN** — Engineering and Kepler | Hackathon mode flag, Windows BYOM auth, licence issuance, PR marker and verifier, telemetry, own site |
| **MK** — Marketing and Content | Instagram account and calendar, reels, stories, all channel posts, ambassadors, community |
| **OPS** — Ops and Participants | Registration and the Rs 1 flow, support inbox, Discord/Telegram, submission intake, judging logistics, compliance paperwork |

## Three hard rules

1. **No rupee is announced until it is funded.** Only sponsor-backed prizes
   appear on the public table.
2. **Nothing ships without the founder's go-ahead.**
3. **The participant's own subscription is the event.** Kepler is the thing that
   uses it.

## The five W0 blockers

No public launch until these are green:

- [ ] Windows BYOM auth works, or the public agent matrix honestly says it does not
- [ ] PR marker + verifier pass on a real repo, end to end
- [ ] Rs 1 payment completes into the dedicated prize account
- [ ] The hackathon site is live (landing, prize table, register)
- [ ] The funded-vs-cashless pool decision is written

## Compliance

The governing direct-tax statute is the **Income-tax Act, 2025**, in force from
1 April 2026. The erstwhile s.194B (lottery/game-show winnings) is now
**s.393(3)** and s.194R (business perquisites) is now **s.393(1)**; rates and
thresholds are unchanged. Old numbers are quoted in brackets in the plan
because that is still the working vocabulary with CAs and sponsors.

Nothing in this repository is legal or tax advice. The founder confirms every
tax position with the company accountant before the prize table goes public.
