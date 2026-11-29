# Installing careermaxxr — instructions for an agent

A user asks you, for example, "install careermaxxr from vicnaum's GitHub" or "here's the books zip, install it too".
Follow these steps in order. Check each step's result before you move on. Report to the user at the end.

Shell rules:
- Keep commands short and readable.
- Never delete the user's files.
- If something fails, show the error and the fix you propose. Don't improvise around it.

## 0. Check prerequisites

```bash
git --version; gh --version; uv --version; python3 --version
```
- **gh**: the repo is private, so cloning needs `gh` logged in as an account with access. Check with `gh auth status`.
  If it isn't logged in, ask the user to run `! gh auth login` themselves, because it's interactive.
- **uv**: if missing, install it with `brew install uv` (macOS) or `curl -LsSf https://astral.sh/uv/install.sh | sh`.
  Then open a new shell or `source` the profile.
- **python3**: 3.11 or newer must be available. uv can provide it.

## 1. Clone (or update)

Default location: `~/github/careermaxxr`. Use another path only if the user asks for one.
```bash
mkdir -p ~/github
gh repo clone vicnaum/careermaxxr ~/github/careermaxxr      # first install
# already installed? update instead:
git -C ~/github/careermaxxr pull --ff-only
```

## 2. Build the index and link the skill

```bash
cd ~/github/careermaxxr && bash setup.sh
```
It takes about 4 minutes. The embedding model (about 400 MB) downloads once. It ends with "Done." In order, it:
1. embeds cases and phrasings;
2. builds `data/index/`;
3. indexes books if any are present;
4. symlinks `~/.claude/skills/careermaxxr` to the repo.

If `~/.claude/skills/careermaxxr` already exists and points somewhere else, `setup.sh` leaves it alone. Tell the user, and
ask before changing it.

## 3. Private memory folder

The coach keeps the user's private notes outside the repo: profile, people, meetings, patterns and lessons. Ask the user
where they want it (default `~/.careermaxxr`). Then add one line to their shell profile (`~/.zshrc` or `~/.bashrc`) and
create the folder:
```bash
echo 'export CAREERMAXXR_HOME="$HOME/.careermaxxr"' >> ~/.zshrc
mkdir -p "$HOME/.careermaxxr"
```
Never put this folder inside the repo.

## 4. Optional: the book layer (from a zip)

The user may give you `careermaxxr-books.zip`: the converted text of the books, prepared on another machine. Books are
never committed to git. Install it with:
```bash
cd ~/github/careermaxxr && bash scripts/install_books.sh /path/to/careermaxxr-books.zip
```
This copies the `*.md` files into `data/books/` and indexes them into passages. It takes about 10 minutes and ends with
"Book layer installed."

The user may instead have the original ebooks. In that case:
1. Put them in `~/github/careermaxxr/books-src/`, named as in `build/books.tsv` (column `source`).
2. Run `bash setup.sh`. It converts what it can with pandoc, calibre or tesseract, and lists what it skipped.

## 5. Verify

```bash
cd ~/github/careermaxxr
uv run scripts/search.py "my manager won't sponsor my promotion" "ask for promotion to principal" --k 3 2>&1 | tail -20
python3 -I scripts/show.py D7.081 | head -8
```
- **Expected:** a `== canon ==` group with entries such as D7.081 / D9.0xx, then `== cases ==` and `== phrasings ==`.
- **With books installed:** also `== books ==`.
- **If `meta.json` is missing:** rerun `bash setup.sh` and read its errors.

## 6. Tell the user

- It's installed. They should restart Claude Code if `/careermaxxr` doesn't appear yet.
- **How to use it:**
  - `/careermaxxr` plus a situation in their own words ("ask" mode).
  - "prep me for…" before a meeting.
  - "debrief this" plus a pasted or attached Meet or Notion transcript.
  - "spar with me as my director".
  - "review my patterns".
- **Memory:** the first session asks 4–5 profile questions and saves them to `$CAREERMAXXR_HOME`. Corrections they give
  the coach are saved to `lessons.md` there.
- **Book layer:** whether it's installed. If not, tell them how to add it later (step 4).
