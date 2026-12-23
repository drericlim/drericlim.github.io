# Publications and awards, from A3 to the website

A3 is Professor Lim's academic admin app and the master record of his publications and awards. The website copies from it; nothing is typed on the website.

- **For professionals, Publications:** every paper on A3's master list (status "accepted"). Papers "kept apart" (conference abstracts) or rejected in A3 are not shown.
- **About, Awards:** only the entries in A3's "Qualifications and awards" that he has ticked **Show on website** (field `website: true`, off by default). Until one is ticked, the Awards list stays as it is. The same award won in several years is shown once, with all its years.

## How it works

A3 is a private Claude artifact and cannot send anything to GitHub itself. A Claude session (a scheduled task, or on request) does the copying:

1. Read the collections `publications` and `honours` of artifact `e347eac8-b0b5-4674-a424-0f545cba31ff` with the artifact database tool `db_list` (`limit` 1000, `as_file` true; follow `nextCursor` until empty). Each result is saved as a file. **Read no other collection**, and never commit the saved files: they hold private notes, and this repository is public.
2. Run `python3 tools/a3-sync/sync.py --publications FILE --honours FILE` from the repository root, on an up-to-date `main`.
3. The script keeps only the fields the website shows, writes `_data/publications.json` and `_data/awards.json`, rebuilds both pages, and gives a changed page its next version number in the register. If nothing changed in A3, no file changes and there is nothing to commit.
4. Commit and push, then check that the GitHub Pages build succeeded.

If A3 returns a list more than 5% shorter than the website's, the script stops and changes nothing. Use `--allow-shorter` only when Professor Lim has confirmed that the papers were meant to go.

## Award pictures

`_data/award-pictures.json` matches an A3 record's id to a picture in `assets/awards/`. An award without a picture shows a drawn medal (`medal.svg`).
