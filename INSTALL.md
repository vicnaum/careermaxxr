# Installing careermaxxr — instructions for an agent

A user asks you, for example, "install careermaxxr from vicnaum's GitHub" or "…and install the books from this zip".
Follow these steps in order. Check each step's result before you move on, then report to the user at the end.

Ground rules:
- Keep shell commands short and readable.
- Never delete the user's files.
- If something fails, show the error and the fix you propose. Don't improvise around it.
- Steps 2 and 4 take minutes. Run them in the background and wait for them to complete instead of polling.
- The first `uv run` may print a harmless torch notice ("Redirects are currently not supported in MacOs"). Ignore it.

## 0. Check prerequisites

```bash
git --version; uv --version; python3 --version
```
- **uv**: if it's missing, install it with `brew install uv` (macOS) or
  `curl -LsSf https://astral.sh/uv/install.sh | sh`, then open a new shell.
- **python3**: you need 3.11 or newer. uv will fetch one if needed.

## 1. Clone (or update)

Default location: `~/github/careermaxxr`. Use another path only if the user asks for one.
```bash
mkdir -p ~/github && git clone https://github.com/vicnaum/careermaxxr.git ~/github/careermaxxr
# already installed? update instead:  git -C ~/github/careermaxxr pull --ff-only
```

## 2. Books first, if the user gave you a books zip (optional)

`careermaxxr-books.zip` holds the converted text of the books. It's private and never committed. If the user gave you
one, copy it in now so that step 3 indexes everything in one pass:
```bash
cd ~/github/careermaxxr && bash scripts/install_books.sh /path/to/careermaxxr-books.zip --copy-only
```
It should print "data/books/ now has 22 book files".

If the user has the original ebooks instead, put them in `~/github/careermaxxr/books-src/`, named as in
`build/books.tsv` (the `source` column). Step 3 converts them using pandoc, calibre and tesseract, and reports anything
it skipped. On macOS, install those with `brew install pandoc tesseract && brew install --cask calibre`.

No books? Skip this step. The skill works without them.

## 3. Build the index and link the skill

```bash
cd ~/github/careermaxxr && bash setup.sh
```
It downloads the prebuilt vectors from the GitHub release and embeds only texts changed since, so it takes about a minute.
Books from the zip bring their vectors too; own ebooks take about 10 more minutes. The embedding model (about 400 MB)
downloads once, because search needs it for queries.
The script ends with "Done.". Read its step 4 line:
- `linked …` or `skill link OK` → fine.
- `NOTE: … already exists -> <other path>` → another copy is installed and `/careermaxxr` will keep using it. Tell the
  user and ask before re-pointing it with the `ln -sfn` command the script printed.

## 4. Books later (if the zip arrives after installation)

```bash
cd ~/github/careermaxxr && bash scripts/install_books.sh /path/to/careermaxxr-books.zip
```
This copies the books and merges their vectors from the zip, so it takes a minute. It ends with "Book layer installed.".

## 5. Private memory folder

The coach keeps the user's private notes outside the repo: profile, people, meetings, patterns and lessons.
1. **Ask the user where they want the folder.** The default is `~/.careermaxxr`. Never put it inside the repo.
2. **Find their shell profile:** `echo $SHELL`. For zsh it's `~/.zshrc`. For bash it's `~/.bashrc` (Linux) or
   `~/.bash_profile` (macOS). For fish, tell the user the equivalent line instead.
3. **Add the line only if it's not already there,** then create the folder:
   ```bash
   grep -q CAREERMAXXR_HOME ~/.zshrc || echo 'export CAREERMAXXR_HOME="$HOME/.careermaxxr"' >> ~/.zshrc
   mkdir -p "$HOME/.careermaxxr"
   ```
   If a `CAREERMAXXR_HOME` line already exists and points somewhere else, show it to the user. Don't add a second one.

## 6. Verify

```bash
cd ~/github/careermaxxr
uv run scripts/search.py "my manager won't sponsor my promotion" "ask for promotion to principal" --k 3 2>/dev/null | grep -E '^(==|[DCFB][0-9]|[A-Z][a-z].* › )'
python3 -I scripts/show.py D7.081 | head -3
readlink ~/.claude/skills/careermaxxr
```
Expected:
- a `== canon ==` group with three entry lines (ids like `D9.043`), then `== cases ==` and `== phrasings ==`;
- with books installed, a `== books ==` group too;
- `show.py` prints "# D7.081 Judge manager support by deeds, not words …";
- `readlink` points at this repo, or at the copy the user chose to keep.

If search prints nothing, rerun it without `2>/dev/null` and read the error. If `meta.json` is missing, rerun
`bash setup.sh`.

## 7. Tell the user

- **Status:**
  - where it's installed;
  - whether the book layer is in (how many books);
  - where the memory folder is;
  - whether the skill link points at this copy.
- **Restart Claude Code** if `/careermaxxr` doesn't show up yet.
- **How to use it:**
  - `/careermaxxr` plus a situation in their own words;
  - "prep me for…" before a meeting;
  - "debrief this" plus a pasted or attached Meet or Notion transcript;
  - "spar with me as my director";
  - "review my patterns".
- **First session:** it asks 4–5 profile questions and saves them to the memory folder. Corrections they give the coach
  are saved to `lessons.md` there, which is how it improves.
- **No books installed:** tell them how to add them later (step 4).
