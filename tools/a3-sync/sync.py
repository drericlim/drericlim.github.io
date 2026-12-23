#!/usr/bin/env python3
"""Bring Professor Lim's publications and chosen awards from A3 into the website.

A3 (his academic admin app) is the master record. Its lists are read with the
artifact database tools and saved as files, one JSON record per line; this
script turns those files into the website's own data and rebuilds the pages.

    python3 tools/a3-sync/sync.py --publications FILE [FILE ...] [--honours FILE [FILE ...]]

Only the fields listed below ever reach this public repository: A3's notes,
flags, sources and grant links stay in A3.

- Publications: every record on A3's master list (status "accepted").
- Awards: only accepted records ticked "Show on website" in A3 (website: true).
  With none ticked, the Awards list on the About page is left as it is.

Exits with an error, changing nothing, if the publications look incomplete.
"""
import argparse, datetime, html, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
PUBS = ROOT / "_data" / "publications.json"
AWARDS = ROOT / "_data" / "awards.json"
PICTURES = ROOT / "_data" / "award-pictures.json"
MEDAL = pathlib.Path(__file__).with_name("medal.svg")   # drawn stand-in when an award has no picture
ABOUT = ROOT / "about" / "index.html"
README = ROOT / "README.md"
FORPROF = ROOT / "for-professionals" / "index.html"
START = "<!-- AWARDS:START (built by tools/a3-sync/sync.py from A3; do not edit by hand) -->"
END = "<!-- AWARDS:END -->"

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


def years(records):
    """'2025', '2010 and 2011', '2007 to 2009', or 'From 2027' for an award that carries his name."""
    if any("endowed" in (d.get("position_type") or "") for d in records):
        return "From " + min(d["date_start"] for d in records)[:4]
    ys = sorted({int(d["date_start"][:4]) for d in records if d.get("date_start")})
    if len(ys) > 2 and ys[-1] - ys[0] == len(ys) - 1:
        return "%d to %d" % (ys[0], ys[-1])
    return " and ".join([", ".join(map(str, ys[:-1])), str(ys[-1])]) if len(ys) > 1 else "".join(map(str, ys))


def awards(rows):
    """The ticked awards, newest first; the same award won in several years is one entry."""
    groups = {}
    for key, d in accepted(rows).items():
        if d.get("website") is True:
            groups.setdefault((d.get("title"), d.get("organisation")), []).append((key, d))
    out = []
    for (title, organisation), items in groups.items():
        records = [d for _, d in items]
        latest = max(records, key=lambda d: d.get("date_start") or "")
        out.append({"ids": sorted(k for k, _ in items), "title": title, "organisation": organisation or "",
                    "detail": " ".join((latest.get("description") or "").split()), "when": years(records),
                    "sort": latest.get("date_start") or ""})
    out.sort(key=lambda a: (a["sort"], a["title"]), reverse=True)
    for a in out:
        del a["sort"]
    return out


def write_json(path, value):
    text = json.dumps(value, ensure_ascii=False, indent=1) + "\n"
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")


def build_awards(entries):
    page = ABOUT.read_text(encoding="utf-8")
    if START not in page or END not in page:
        sys.exit("Awards markers not found in about/index.html")
    pictures = json.loads(PICTURES.read_text(encoding="utf-8"))
    medal = MEDAL.read_text(encoding="utf-8").strip()
    e = html.escape
    rows = []
    for a in entries:
        pic = next((pictures[i] for i in a["ids"] if i in pictures), None)
        if pic:
            thumb = ('<img src="/assets/awards/%s" alt="%s" loading="lazy" onerror="this.hidden=true;this.nextElementSibling.hidden=false">'
                     '<span class="sq-ph" hidden>%s</span>') % (e(pic), e(a["title"]), medal)
        else:
            thumb = '<span class="sq-ph">%s</span>' % medal
        sub = ". ".join(x for x in (a["organisation"], a["detail"]) if x)
        rows.append('        <li class="rec"><span class="thumb award">%s</span><span class="rec-text"><span class="rec-kind">%s</span>'
                    '<span class="rec-title">%s</span><span class="rec-sub">%s</span></span></li>' % (thumb, e(a["when"]), e(a["title"]), e(sub)))
    i, j = page.index(START) + len(START), page.index(END)
    page = page[:i] + "\n" + "\n".join(rows) + "\n        " + page[j:]
    named = json.dumps(["%s, %s (%s)" % (a["title"], a["organisation"], a["when"]) for a in entries], ensure_ascii=False)
    page, n = re.subn(r'"award": \[[^\]]*\]', lambda _: '"award": ' + named.replace("<", "\\u003c"), page, count=1)
    if n != 1:
        sys.exit("The award list for search engines was not found in about/index.html")
    ABOUT.write_text(page, encoding="utf-8")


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
    ap.add_argument("--honours", nargs="+", default=[])
    ap.add_argument("--allow-shorter", action="store_true", help="accept a much shorter list, once Professor Lim has confirmed it")
    a = ap.parse_args()

    pubs = publications(read(a.publications))
    chosen = awards(read(a.honours))
    old = json.loads(PUBS.read_text(encoding="utf-8"))
    before = len(old["publications"])
    if not pubs or (len(pubs) < before * (1 - MAX_DROP) and not a.allow_shorter):
        sys.exit("A3 gave %d publications and the site has %d. Nothing changed; check A3 first." % (len(pubs), before))

    was = {f: f.read_text(encoding="utf-8") for f in (FORPROF, ABOUT)}
    if pubs != old["publications"]:
        write_json(PUBS, {"source": "A3 Academic Admin, master list", "updated": datetime.date.today().isoformat(), "publications": pubs})
    subprocess.run([sys.executable, str(ROOT / "tools" / "publications" / "build.py")], check=True)
    print("Publications: %d before, %d now." % (before, len(pubs)))
    if chosen:
        write_json(AWARDS, chosen)
        build_awards(chosen)
        print("Awards shown on the About page: %d." % len(chosen))
    else:
        print("No award is ticked for the website in A3: the About page is unchanged.")
    if FORPROF.read_text(encoding="utf-8") != was[FORPROF]:
        bump("For professionals", "for-professionals/index.html", "%d publications" % len(pubs))
    if ABOUT.read_text(encoding="utf-8") != was[ABOUT]:
        bump("About", "about/index.html", "%d awards" % len(chosen))


if __name__ == "__main__":
    main()
