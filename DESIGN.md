# careermaxxr — design notes

The goal is a coach for the human side of senior engineering. It has the knowledge of ~20 books and 8 channels, and it
remembers your people and patterns. It reads your real meetings, and it gives moves, not platitudes.

## Architecture

```
            sources (local only)                    knowledge base (in repo)                skill
 books ─┐                                    ┌─ canon: 2,655 principles (12 domains) ─┐
        ├─ extract (Opus, per unit) ─ atoms ─┤─ cases: 4,182 · phrasings: 5,198       ├─ search (hybrid, multi-query)
 videos ┘   quotes verified                  └─ reconciliation: 28 tensions           ┘  + navigation + show.py
                                                                                          + personal memory ($CAREERMAXXR_HOME)
```

- **Atoms.** These are principles, cases and phrasings extracted from each source unit. Each keeps its provenance
  (unit, location) and a verbatim quote of 45 words or fewer, checked against the source. The atom ids in
  `data/atoms/` are frozen, because canon entries reference them.
- **Canon.** Atoms are clustered by meaning, drafted per batch, then finalized per domain. That last step merges
  duplicates and adds sections, tiers (core/standard/niche) and a domain intro that names the main tensions. Every atom
  lands in exactly one entry or in an audited drop list (manipulative, platitude, off-topic, context-bound).
- **Reconciliation.** Sources disagree by design: Greene vs Scott, Minto's answer-first vs Getting to Yes'
  reasons-first, Voss vs Fisher/Ury on anchoring. `RECONCILIATION.md` resolves each tension by the variable that
  decides it (audience, power position, relationship, stakes, phase…). It gives the coach a concrete test.
- **Domains.**

  | Code | Domain |
  |---|---|
  | D1 | power & politics |
  | D2 | influence |
  | D3 | hard conversations |
  | D4 | negotiation |
  | D5 | structuring communication |
  | D6 | delivery & presence |
  | D7 | managing up |
  | D8 | Staff+ leverage |
  | D9 | visibility & promotion |
  | D10 | leading & feedback |
  | D11 | career moves |
  | D12 | self-management |

- **Situations** are 32 tags (1on1-manager, design-review, promo-case, …). They are used for retrieval and for the
  per-situation index.

## Skill modes

- **ask**: what's really going on (including your part), the principle, the move as a sequence with likely responses,
  and resolved forks.
- **prep**: your goal and the one thing to leave with, who's in the room, pre-wiring, opening and closing bookends,
  likely pushback, and your fallback.
- **debrief**: works from any transcript format. It covers the key moments with your quoted lines, rough metrics, a read
  of the other side, patterns, and next moves.
- **spar**: a realistic role-play of the other side, with coaching notes.
- **review**: patterns over time, and one focus.

## Design choices

- **Transcripts are better evidence than recollection.** There is no transcript parser. The model handles named
  speakers, unlabeled rooms, or Notion's "my mic / system audio" split, and marks its guesses.
- **Strategy, not copywriting.** No ready-to-send messages unless asked. This rule was learned from real use of the
  sister skill `tarasov`.
- **Teach, don't cite.** Principles are explained in plain words, with canon ids in brackets.
- **Memory is the multiplier.** Recurring patterns are tracked with counts and dates. People files record how each
  stakeholder actually behaves.
- **Multi-query retrieval.** Messy first-person questions retrieve poorly in one shot. The coach searches the user's
  words plus 3–4 focused rephrasings. On the eval set, the share of scenarios with at least one ideal entry in the top 8
  rose from about 55% to about 90%. The eval is small (23 scenarios) and its labels lean on the situation lists, so
  treat the number as indicative.

## Known limits

- The canon was audited on a sample: 60 entries, of which 41 were faithful, 18 had minor issues and 1 was unsupported.
  Known defects are patched in `build/canon/patches.json`.
- G Plus Animation material comes from hourly and retail workplaces. Newel of Knowledge is general self-help. The 48
  Laws is kept mainly as defence.
- 68 members-only videos and 4 long captionless ones are missing from the corpus.
