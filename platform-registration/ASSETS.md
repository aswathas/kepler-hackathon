# Assets — which poster goes where

All posters are generated from one template by `assets/render.ps1`. Do not edit
the PNGs by hand; edit `assets/templates/poster.html` and re-render.

## Variants

| Variant | Message | Use it for |
|---|---|---|
| `hero` | Build something brilliant · ₹80,000 · register | The main listing banner and the pinned post |
| `prizes` | Three builders win, full prize table | Anywhere prize detail is asked for |
| `whatis` | What Kepler is, what you bring | Explaining the BYOM premise |
| `how` | The five steps | Onboarding, stories, carousel slide 2 |
| `countdown` | Entries close 29 Dec | Final-week push |
| `clubs` | Bring your club | Recruiting college clubs as co-hosts |

## Sizes and where they go

| File suffix | Pixels | Platform field |
|---|---|---|
| `-ig-square` | 1080×1080 | Unstop banner, Devfolio cover, Devpost thumbnail, Instagram feed, WhatsApp |
| `-ig-portrait` | 1080×1350 | Instagram feed (better reach than square), LinkedIn document post |
| `-story` | 1080×1920 | Instagram story, WhatsApp status, Reel cover, Hack2skill mobile banner |
| `-linkedin-feed` | 1200×627 | LinkedIn link-preview image |
| `-x-post` | 1600×900 | X / Twitter post image |

## Per-platform pick

| Platform | Upload this |
|---|---|
| Unstop | `hero-ig-square.png` (banner), `prizes-ig-square.png` (prize section) |
| Devfolio | `hero-ig-square.png` (cover), `hero-story.png` (mobile card) |
| Devpost | `hero-ig-square.png` (thumbnail), `whatis-ig-square.png` (gallery) |
| Techsnap | `hero-ig-square.png` |
| Hack2skill | `hero-ig-square.png` (banner), `hero-story.png` (mobile) |
| HackerEarth | `hero-ig-square.png` |

## Regenerate

```powershell
# everything: 6 variants x 6 sizes = 36 files
.\assets\render.ps1

# one variant, all sizes
.\assets\render.ps1 -Variant prizes
```

Output lands in `assets/export/`, with 216px thumbnails in
`assets/export/_thumbs/` for the legibility check.

## The legibility rule

Before uploading anything, open the file in `_thumbs/`. At 216px the poster must
still make three things obvious, in this order: **the headline**, **the ₹80,000**,
**REGISTER**. If those do not survive the shrink, the layout is wrong — fix the
template, not the individual file.

## Requirements

Google Chrome or Microsoft Edge. Both are already on this machine. No npm, no pip,
no install step.
