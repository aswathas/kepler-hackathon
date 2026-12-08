# Comms — WhatsApp updates

Team channel: the existing hackathon WhatsApp group with **Aswath**, **Bharath**
and **Krish (Hari)**.

**Status:** the WhatsApp bridge (`wa-mcp`) on this machine is **not paired**
(`node dist/cli.js status` → `not_paired`), and its local message cache is stale
since 16 November 2026, so the group cannot be found or posted to automatically
yet. Until it is paired, use the templates below and paste them in yourself.

To enable automatic posting later:

```powershell
cd C:\Users\aswat\Projects\wa-mcp
node dist/cli.js pair          # scan the QR once
node dist/cli.js sync 60       # refresh the chat cache so the group appears
node dist/cli.js chats 40      # find the hackathon group id
```

Once the group id is known, record it here so every brief targets the same chat.

```
GROUP_NAME =
GROUP_ID   =
```

## Daily brief — copy this at ~10:00 IST

```
FIRST ORBIT — daily brief, <date>

REGISTRATIONS: <n> paid  (yesterday: <n>)
LISTINGS LIVE: <x> of 6

DONE YESTERDAY
- <thing>
- <thing>

TODAY
- <owner>: <thing>
- <owner>: <thing>

BLOCKED
- <thing>, needs <who>

DECISIONS NEEDED
- <question>
```

Keep it under 150 words. The point is the two numbers at the top.

## First message to send (kickoff)

```
FIRST ORBIT — what we are doing this week

The event is live. 3 registrations. It closes 29 December. We have 21 days.

This week is about making it findable. Not marketing yet — listings.
If nobody can find it, no amount of posting helps.

Order, and why:
1. Unstop — 191 of 357 hackathons Indian students see are there
2. Devfolio — second biggest for college hackathons, needs a verification email
3. Devpost — global, plus a permanent gallery of what people build
4. Techsnap, Hack2skill — free, low effort
5. HackerEarth — probably skip, it is corporate hiring

Bharath — Unstop + Devfolio. Check first whether AiChargeLabs has organiser
access on Unstop. If not, start that now and do Devfolio today.

Krish — Devpost + Techsnap + Hack2skill. All self-serve.

Everything you need is in the repo:
- platform-registration/TEAMMATE-BRIEF.md  (read first)
- platform-registration/<platform>/README.md  (the fields to fill)
- platform-registration/COPY-BANK.md  (all the text)
- FACTS.md  (the only place numbers come from)

Posters are done. 36 of them, six messages, six sizes. In each platform folder.

Rule: never publish a listing without reading the fee, close date and prize
out loud once. A wrong public number is worse than no listing.
```

## Escalation

| Situation | Action |
|---|---|
| A number changes (fee, prize, date) | Aswath updates `FACTS.md` → re-render → tell both teammates |
| Unstop organisation access is missing | Aswath, immediately — it gates the biggest channel |
| A listing is live | Post the URL in the group the same day |
| A listing is rejected | Post the reason and the next step, not just the failure |
