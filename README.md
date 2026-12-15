# careermaxxr

> **Installing with an agent?** Tell Claude Code: *"install careermaxxr from vicnaum's GitHub"*. It should follow
> [INSTALL.md](INSTALL.md). If you have the books zip, add: *"and install the books from <path>/careermaxxr-books.zip"*.

A Claude Code skill (`/careermaxxr`) that coaches a Staff Engineer (or any senior IC) on the human side of the job:
meetings, politics, influence, hard conversations, negotiation, exec communication, visibility and promotion,
managing up, leading without authority, presence and self-management.

It works in five modes:

- **ask**: "what do I do here?"
- **prep**: before a meeting.
- **debrief**: from a meeting transcript. It quotes your own lines and gives better moves.
- **spar**: role-play the other side.
- **review**: your recurring patterns over time.

It keeps a private memory of the people you work with and your patterns, outside this repo.

## What's inside

A knowledge base distilled from 21 books and 8 YouTube channels.

| Layer | Size | Where |
|---|---|---|
| Canon | 2,655 principles in 12 domains. Each has the rule, why it works, how, its limits, how it applies to a Staff Engineer, tensions, sources with evidence type, and one short quote. They are tiered core/standard/niche and tagged by audience. | `data/canon/` |
| Reconciliation | 28 tensions between sources, with the variable that decides and a test for choosing | `data/canon/RECONCILIATION.md` |
| Cases | 4,182 situations with lesson, mistake and better move, linked to canon | `data/cases.jsonl` |
| Phrasings | 5,198 lines to use (or avoid), by moment, linked to canon | `data/phrasings.jsonl` |
| Navigation | domain map, one-line lists, entries by situation | `data/CONTENTS.md`, `data/contents/` |
| Search | hybrid (bge-base vectors + BM25), multi-query fusion, core boost; built locally by `setup.sh` | `scripts/search.py` |

**Books:**
- *Staff Engineer* and *An Elegant Puzzle* (Larson)
- *The Staff Engineer's Path* (Reilly)
- *Power* (Pfeffer)
- *Crucial Conversations*
- *Difficult Conversations*
- *Never Split the Difference* (Voss)
- *Radical Candor* (Scott)
- *Influence* (Cialdini)
- *Think Faster, Talk Smarter* (Abrahams)
- *The First 90 Days* (Watkins)
- *The Manager's Path* (Fournier)
- *High Output Management* (Grove)
- *The Charisma Myth* (Cabane)
- *Getting to Yes* (Fisher, Ury, Patton)
- *The 48 Laws of Power* (Greene), used mainly as defence
- *How to Win Friends and Influence People* (Carnegie)
- *The Next Conversation* (Jefferson Fisher)
- *The Software Engineer's Guidebook* (Orosz)
- *The Hard Thing About Hard Things* (Horowitz)
- *The Minto Pyramid Principle*

**YouTube:**
- A Life Engineered (Steve Huynh)
- The Serious CTO
- Vinh Giang
- G Plus Animation (the "Miss Veronika" skits)
- Newel of Knowledge
- Jefferson Fisher
- Alexander Lyon
- Jeff Su

**No book or transcript text is in this repo.** It holds only synthesized principles, case summaries, and short quotes
(each 45 words or fewer) for commentary and reference. The full texts stay local to whoever builds the base, in
`books-src/`, `data/books/`, `sources/` and `build/units/`, all of which are git-ignored.

## Setup

```bash
git clone <this repo> ~/github/careermaxxr
cd ~/github/careermaxxr && bash setup.sh
export CAREERMAXXR_HOME=~/somewhere/private   # optional; default ~/.careermaxxr
```

`setup.sh` does three things:
1. Downloads the prebuilt vectors of the canon, cases and phrasings from the GitHub release
   ([index-bge-base-v1](https://github.com/vicnaum/careermaxxr/releases/tag/index-bge-base-v1), `scripts/fetch_index.sh`)
   and builds `data/index/`. Vectors are keyed by a hash of their text (`build/vectors.py`), so only texts changed since
   the release are embedded; without the release everything is embedded locally in about 4 minutes.
2. Indexes the books, if any are present. Book vectors are never published; the books zip brings them.
3. Symlinks the repo to `~/.claude/skills/careermaxxr`.

After changing the canon, cases or phrasings, refresh the release (optional: setup works with an older one, it just
embeds more): `uv run build/index.py --pack`, then the `gh` command it prints.

The embedding model stays `bge-base-en-v1.5`. On 11 Dec 2026 it beat Qwen3-Embedding 0.6B and 4B and three rerankers
on cost and quality: see `build/eval/model-comparison-2026-12-11/README.md`.

After that, use `/careermaxxr` in Claude Code.

## Plugging in the books (optional)

The skill works without the books, because the canon already distils every one of them. The book layer adds
searchable passages from the original text, for when the exact wording or the author's full argument matters. Books
are never committed. Install them on each machine in one of two ways:

1. **The books zip (easiest, no tools needed).** On a machine that has the books, run `python3 -I build/make_books_zip.py`:
   it packs `data/books/*.md` with their vectors into `careermaxxr-books.zip`. On the new machine run
   `bash scripts/install_books.sh careermaxxr-books.zip`. It copies the books into `data/books/` and merges the vectors, so
   nothing is embedded again. Before or after `setup.sh`, either works.
2. **Your own ebooks.** Put the files in `books-src/`, named as in `build/books.tsv` (column `source`), then run
   `bash setup.sh`. It converts each book with pandoc (epub), calibre (mobi) or tesseract (the scanned Minto). Books it
   can't convert, or can't find, are skipped with a message. On macOS:
   `brew install pandoc tesseract && brew install --cask calibre`.

Indexing about 22 books into about 9,500 passages takes roughly 10 minutes. Search then shows a fourth group, `books`
(`--only books`). To add your own book, add a row to `build/books.tsv` and rerun `setup.sh`.

## Layout

```
SKILL.md                    the skill
scripts/search.py           hybrid multi-query search (uses scripts/searchlib.py)
scripts/show.py             a canon entry with its member principles and verbatim quotes; --list D7
data/canon/                 canon (D*.md, canon.json, atom2canon.json), RECONCILIATION.md
data/cases.jsonl, data/phrasings.jsonl
data/atoms/                 all extracted principles/cases/phrasings with provenance (FROZEN: canon members point at these ids)
data/CONTENTS.md, data/contents/
build/                      the pipeline that produced all of this (see below)
build/eval/                 retrieval eval: 23 scenarios with expected entries, run.py
```

## How the base was built

These steps were run once, by the author, with the copyrighted inputs present locally.

1. **Convert the books.** `build/convert_books.sh` uses pandoc and calibre. Minto was a scan, OCR'd with tesseract by
   `build/ocr_pages.sh`. Book figures and tables were read by vision agents (`build/figures-prompt.md`).
2. **Fetch the YouTube captions** with yt-dlp (`build/fetch/`). `build/fix_tripled.py` repairs rolling captions.
   `build/split_youtube.py` packs the videos into units, filtering off-topic titles.
3. **Extract.** One Opus agent per ~20k-word unit, 431 units, using `build/extract-prompt.md`, produced principles, cases
   and phrasings with verbatim quotes. `build/check_extract.py` checks every quote against the source.
4. **Collect, embed and cluster.** `build/collect.py`, `build/embed.py` and `build/cluster.py` turned the output into
   13,191 principles, grouped into about 5,000 meaning-clusters.
5. **Draft the canon.** 48 agents (`build/canon-draft-prompt.md`), with a coverage check (`check_draft.py`), produced
   3,635 draft entries.
6. **Finalize.** 12 per-domain agents (`build/canon-final-prompt.md`, `check_final.py`) merged them into 2,655 entries
   with sections, tiers and intros. `build/assemble_canon.py` writes `data/canon/`.
7. **Quality and linking.**
   - A faithfulness audit of 60 sampled entries found 41 faithful, 18 minor issues and 1 unsupported.
   - Audience tags were added.
   - Cross-domain duplicates were reconciled (`build/reconcile_input.py`), and `RECONCILIATION.md` was written.
   - `build/link.py` dedupes and links cases and phrasings.
   - `build/enrich_canon.py`, `build/contents.py` and `build/quick_index.py` (the one-page `data/INDEX.md`) finish the data.
8. **Build the search index and run the eval.** `build/index.py` builds the index. `build/eval/run.py` runs the eval: one
   raw query got about 0.55 hit@8, and multi-query fusion with a core boost about 0.9.

Rebuild order after changing canon inputs:
`assemble_canon.py → index.py → link.py → enrich_canon.py → contents.py → quick_index.py → index.py`.
`link.py`, `cluster.py` and `reconcile_input.py` read the atom vectors `data/atoms/*.npy`, which setup no longer makes: run
`uv run build/embed.py` once before rebuilding the canon on a fresh clone.

## Licence

The code is MIT. The knowledge base consists of original summaries and short quotations of the listed works for
commentary and educational reference. All rights to the original books and videos belong to their authors and
creators. Buy the books; watch the channels.
