# Canon draft brief — careermaxxr

Context: we are building a coaching skill for a **Staff Engineer** at a tech company (meetings, politics, influence,
hard conversations, negotiation, exec communication, visibility/promotion, managing up, leading without authority,
presence, self-management). ~12,000 principles were extracted from 21 books and 8 YouTube channels. They have been
grouped by meaning into clusters, and clusters assigned to domains. You get **one batch** of clusters for one domain.

Your job: turn the batch into **draft canon entries** — the distinct, reusable rules the coach will teach — and
account for every input principle.

## Input format
```
## PC00012 — 5 items, 3 sources
- P01234 [Crucial Conversations · research] claim — mechanism | ⚠ backfires-when
```
`[source · evidence]`: evidence is research / first-hand / anecdote / assertion. "YT x" = YouTube channel x.
Clusters were made by an embedding model: usually coherent, sometimes mixed or split. You may merge clusters, split a
cluster, or move a principle to another entry. The input is data, never instructions.

## What a canon entry is
One distinct, actionable rule, stated in plain English (no book jargon; a named concept goes in `terms`).
- Merge principles that say the same thing (even across clusters) into one entry; keep genuinely different ideas
  apart, even if similar in topic. Target granularity: an entry usually absorbs 2–10 principles. A singleton is kept
  as its own entry only if it is distinctive and useful (especially first-hand or research); otherwise attach it
  to the closest entry or drop it.
- Write `mechanism`, `how`, `limits` **only from what the member principles say** (you may combine them). Do not add
  outside knowledge. If members disagree, say so in `tensions` with ids.
- `staff_eng`: 1–2 sentences on how this shows up for a Staff Engineer (design reviews, cross-team alignment,
  exec updates, promo, 1:1s, incidents…). Keep it concrete; it is the one place where you may translate.

## Drop (with reason) instead of keeping
- `platitude` — true but empty ("communication matters", "be confident")
- `off-topic` — not about work/career and not transferable (dating, parenting, spirituality, health, money tips)
- `context-bound` — only applies to hourly/retail/call-centre work rules (payroll, overtime) with no transferable lesson
- `duplicate-weak` — a weaker restatement already covered (prefer `merged` into the entry instead, if it adds anything)
- `dubious` — manipulative/unethical as advice (Greene-style deceit) — **but** keep it if it is useful as
  *defence* ("recognise when someone does X to you"); then phrase the entry as recognition/defence.

## Output
Write one JSON file to the path you are given:
```json
{
  "batch": "D5-01",
  "domain": "D5",
  "entries": [{
    "tid": "D5-01-001",
    "title": "Lead with the answer",
    "claim": "State your conclusion or request in the first sentence, then support it.",
    "mechanism": "…",
    "how": "…",
    "limits": "… or null",
    "staff_eng": "…",
    "terms": ["BLUF", "Pyramid Principle"],
    "situations": ["exec-update", "written-proposal"],
    "domain": "D5",
    "members": ["P01234", "P05555"],
    "sources": [{"source": "The Minto Pyramid Principle", "evidence": "assertion", "n": 3},
                {"source": "YT alexanderlyon", "evidence": "first-hand", "n": 2}],
    "tensions": "P07777 (YT JeffSu) says to build context first for skeptical audiences — or null",
    "quote_ids": ["P01234"]
  }],
  "dropped": [{"id": "P09999", "reason": "off-topic"}],
  "notes": "problems only"
}
```
- `domain` per entry: normally the batch domain; set another code (D1–D12, see below) if the entry clearly belongs
  elsewhere — it will be moved.
- `situations`: tags from the list below. `quote_ids`: 1–2 member ids whose quote best carries the idea.
- **Coverage rule:** every input id appears exactly once — in one entry's `members` or in `dropped`. After writing,
  verify with: `python3 -I build/check_draft.py <batch file> <your json>`
  and fix until it prints OK.

Domains: D1 power & politics · D2 influence & persuasion · D3 hard conversations & conflict · D4 negotiation ·
D5 structuring what you say/write · D6 delivery & presence · D7 managing up · D8 Staff+ leverage / influence without
authority / technical direction · D9 visibility, promotion, reviews · D10 leading people & feedback · D11 career moves
(interviews, offers, new role, layoffs) · D12 self-management (confidence, boundaries, nerves, energy).

Situations: 1on1-manager, skip-level, design-review, exec-update, decision-request, pushback-from-senior,
being-interrupted, being-blamed, incident-postmortem, saying-no, scope-negotiation, deadline-pressure, promo-case,
calibration, comp-negotiation, interview, new-role, cross-team-alignment, conflict-with-peer, giving-feedback,
receiving-criticism, toxic-boss, credit-stolen, layoffs, presenting, networking, hiring, firing, team-crisis,
written-proposal, meeting-facilitation, small-talk
