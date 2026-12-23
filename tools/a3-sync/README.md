# Publications, from A3 to the website

A3 is Professor Lim's academic admin app and the master record of his publications. The website copies from it; nothing is typed on the website.

- **For professionals, Publications:** every paper on A3's master list (status "accepted"). Papers "kept apart" (conference abstracts) or rejected in A3 are not shown.

- **About, Roles and committees** (A3 collection `positions`) **and Awards** (collection `honours`): only entries with status "accepted" that he has ticked **Show on website** (`website: true`, off by default). Current roles come first, then the most recent; awards are newest first, and the same award won in several years is one entry; qualifications (`position_type` "Qualification") are left out even if ticked. Until the first entry in a list is ticked, the list typed on the page stays. Pass `--positions FILE` and `--honours FILE` to include them. `_data/award-pictures.json` matches an award's A3 id to its picture in `assets/awards/`; without one, a drawn medal shows.

## How it works

A3 is a private Claude artifact and cannot send anything to GitHub itself. A Claude session does the copying, on the 3rd of each month at about 5:20am UK time (the scheduled task "Website update from A3, monthly", the day after A3 refreshes its citation counts) or whenever Professor Lim asks:

1. Read the collections `publications`, `positions` and `honours` of artifact `e347eac8-b0b5-4674-a424-0f545cba31ff` with the artifact database tool `db_list` (`limit` 1000, `as_file` true; follow `nextCursor` until empty). The result is saved as a file. **Read no other collection**, and never commit the saved files: they hold private notes, and this repository is public.
2. Run `python3 tools/a3-sync/sync.py --publications FILE --positions FILE --honours FILE` from the repository root, on an up-to-date `main`.
3. The script keeps only the fields the website shows, writes the files in `_data/`, rebuilds the For professionals and About pages, and gives a changed page its next version number in the register. If nothing changed in A3, no file changes and there is nothing to commit.
4. Commit and push, then check that the GitHub Pages build succeeded.

If A3 returns a list more than 5% shorter than the website's, the script stops and changes nothing. Use `--allow-shorter` only when Professor Lim has confirmed that the papers were meant to go.
