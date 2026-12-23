#!/usr/bin/env python3
"""Bring Professor Lim's publications from A3 into the website.

A3 (his academic admin app) is the master record. Its lists are read with the
artifact database tools and saved as files, one JSON record per line; this
script turns the file into the website's own data and rebuilds the page.

    python3 tools/a3-sync/sync.py --publications FILE [FILE ...]

Only the fields listed below ever reach this public repository: A3's notes,
flags, sources and grant links stay in A3.

Every record on A3's master list (status "accepted") is shown.

Exits with an error, changing nothing, if the publications look incomplete.
"""
import argparse, datetime, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
PUBS = ROOT / "_data" / "publications.json"
README = ROOT / "README.md"
FORPROF = ROOT / "for-professionals" / "index.html"

# A3's own category names, as the website's category list knows them
TYPES = {"publications:systematic-reviews": "Systematic review"}
KNOWN = {"Full paper", "Letter", "Guideline", "Randomised trial", "Editorial", "Systematic review",
         "Book chapter", "Book", "Trial protocol", "Invited commentary", "Cochrane review"}
MAX_DROP = 0.05   # refuse a list more than 5% shorter than the one on the site


def read(paths):
    """Records from files saved by the database tools, by id. Other lines are ignored."""
    rows = {}
    for path in paths:
        for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
            if not line.startswith("{"):
                continue
            row = json.loads(line)
            if "id" not in row:
                continue
            if not isinstance(row.get("data"), dict):
                sys.exit("Record %s came without its data; read it again." % row["id"])
            rows[row["id"]] = row["data"]
    return rows


def accepted(rows):
    return {k: d for k, d in rows.items() if d.get("status") == "accepted"}


def publications(rows):
    out = []
    for key, d in accepted(rows).items():
        if not d.get("title") or not isinstance(d.get("year"), int):
            sys.exit("Publication %s has no title or year in A3; nothing changed." % key)
        kind = TYPES.get(d.get("pub_type"), d.get("pub_type"))
        if kind not in KNOWN:
            print("Note: category %r is new; shown under Full papers (%s)." % (kind, d["title"][:60]))
        p = {"title": d["title"], "authors": d.get("authors") or [], "group_author": d.get("group_author"),
             "journal": d.get("journal"), "year": d["year"], "volume": d.get("volume"), "issue": d.get("issue"),
             "pages": d.get("pages"), "doi": d.get("doi"), "pmid": d.get("pmid"), "pmcid": d.get("pmcid"),
             "type": kind, "topics": d.get("topics") or [], "citations": d.get("citation_count"),
             "date": d.get("date_pub")}
        if isinstance(d.get("my_index"), int) and d["my_index"] >= 0:
            p["my_index"] = d["my_index"]
        out.append({k: v for k, v in p.items() if v not in (None, "")})
    out.sort(key=lambda p: (-p["year"], p["title"], p.get("doi", "")))
    return out


def write_json(path, value):
    text = json.dumps(value, ensure_ascii=False, indent=1) + "\n"
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")


def bump(page, file, note):
    """Give a changed page its next version number in README's register, with a line in the history."""
    text = README.read_text(encoding="utf-8")
    today = datetime.date.today()
    row = re.search(r"^\| %s \|[^|]*\| v(\d+)\.(\d+) \|[^|]*\| `%s`" % (re.escape(page), re.escape(file)), text, re.M)
    heading = "### Amendment history\n\n"
    if not row or heading not in text:
        sys.exit("The register row for %s or the amendment history was not found in README.md" % page)
    version = "v%s.%d" % (row.group(1), int(row.group(2)) + 1)
    day = "%d %s" % (today.day, today.strftime("%b %Y"))
    new = re.sub(r"\| v[\d.]+ \|[^|]*\|", "| %s | %s |" % (version, day), row.group(0), count=1)
    text = text.replace(row.group(0), new, 1)
    text = text.replace(heading, heading + "- **%s %s, %s**: updated automatically from A3 (%s).\n" % (page, version, day, note), 1)
    README.write_text(text, encoding="utf-8")
    print("%s is now %s." % (page, version))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--publications", nargs="+", required=True)
    ap.add_argument("--allow-shorter", action="store_true", help="accept a much shorter list, once Professor Lim has confirmed it")
    a = ap.parse_args()

    pubs = publications(read(a.publications))
    old = json.loads(PUBS.read_text(encoding="utf-8"))
    before = len(old["publications"])
    if not pubs or (len(pubs) < before * (1 - MAX_DROP) and not a.allow_shorter):
        sys.exit("A3 gave %d publications and the site has %d. Nothing changed; check A3 first." % (len(pubs), before))

    was = FORPROF.read_text(encoding="utf-8")
    if pubs != old["publications"]:
        write_json(PUBS, {"source": "A3 Academic Admin, master list", "updated": datetime.date.today().isoformat(), "publications": pubs})
    subprocess.run([sys.executable, str(ROOT / "tools" / "publications" / "build.py")], check=True)
    print("Publications: %d before, %d now." % (before, len(pubs)))
    if FORPROF.read_text(encoding="utf-8") != was:
        bump("For professionals", "for-professionals/index.html", "%d publications" % len(pubs))


if __name__ == "__main__":
    main()
