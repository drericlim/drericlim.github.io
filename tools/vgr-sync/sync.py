#!/usr/bin/env python3
"""Update the virtual Grand Rounds page from the programme sheet.

Reads _data/vgr-programme.csv (Date, Title, Speaker, Institution, Photo), which
Code.gs saves there daily from the vGR programme sheet (see README.md), and rewrites the parts of virtual-grand-rounds/index.html that come from it:
the upcoming sessions, the year's programme, the lecture count and the
search-engine event data (JSON-LD). Everything else on the page is left alone.

Usage:  python3 tools/vgr-sync/sync.py [path or URL of a CSV; default _data/vgr-programme.csv]
Speaker photos: the Photo column (from the sheet's "Photos" tab). A Google Drive
link (shared "anyone with the link") is downloaded, cropped square, resized to
400 by 400 and saved as assets/speakers/firstname-lastname.jpg. Any other link,
such as a university profile page, is listed as needing Claude, and the speaker
keeps the drawn placeholder until a photo is saved under that name.
Rows with a title but no speaker (conference weeks, holidays) are skipped.
A speaker of "TBC" shows as "Speaker to be confirmed". Talks are at 08:00 UK time.
"""
import csv, datetime, html, io, os, re, sys, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PAGE = os.path.join(ROOT, 'virtual-grand-rounds', 'index.html')
DATA = os.path.join(ROOT, '_data', 'vgr-programme.csv')
UK = ZoneInfo('Europe/London')
URL = 'https://www.drericlim.com/virtual-grand-rounds/'
REGISTER = 'https://events.zoom.us/ev/Atfk5Lw7Q5BLE9VBYSBBcOugQpjvpb2Hp1QrOvBb-7NGgZHX9O9x~Ajwl4rQ0tiJAd0SXOjsLJphkMhoDFN2sVE730wv1vcJAkRLuUhbe33SkyA'  # Zoom Events registration for the series (also in the How to join button)
SPEAKERS = os.path.join(ROOT, 'assets', 'speakers')
SOURCES = os.path.join(SPEAKERS, 'sources.csv')
UPCOMING = 7  # featured session plus the next six (Professor Lim: seven looked unbalanced)
e = lambda s: html.escape(s, quote=True)


def read_csv(src):
    if re.match(r'https?://', src):
        with urllib.request.urlopen(src, timeout=60) as r:
            text = r.read().decode('utf-8')
    else:
        text = open(src, encoding='utf-8').read()
    rows = list(csv.reader(io.StringIO(text)))
    head = [h.strip().lower() for h in rows[0]]
    for need in ('date', 'title', 'speaker', 'institution'):
        if need not in head:
            sys.exit(f'Column "{need}" is missing from the sheet (found: {rows[0]})')
    return text, [dict(zip(head, [c.strip() for c in r])) for r in rows[1:]]


def talks(rows):
    out = []
    for r in rows:
        if not r.get('date') or not r.get('title') or not r.get('speaker'):
            continue  # blank row, or a week with no session
        d = datetime.datetime.strptime(r['date'], '%d/%m/%Y').replace(hour=8, tzinfo=UK)
        sp = re.sub(r'\s*\(.*?\)', '', r['speaker']).strip()
        tbc = sp.upper() in ('TBC', 'TBA', '')
        out.append(dict(loc=d, utc=d.astimezone(datetime.timezone.utc), title=r['title'],
                        who='' if tbc else sp, inst='' if tbc else r.get('institution', ''),
                        photo='' if tbc else r.get('photo', '')))
    if not out:
        sys.exit('No talks found in the sheet; page left unchanged.')
    return sorted(out, key=lambda t: t['loc'])


def slug(name):
    import unicodedata
    n = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', n.lower()).strip('-')


def drive_id(link):
    m = re.search(r'drive\.google\.com/(?:file/d/|open\?id=|uc\?(?:export=\w+&)?id=)([\w-]{20,})', link)
    return m.group(1) if m else None


def photos(T):
    """Fetch Drive photos; return the speakers whose link needs Claude."""
    os.makedirs(SPEAKERS, exist_ok=True)
    done = {}
    if os.path.exists(SOURCES):
        done = {r[0]: r[1] for r in csv.reader(open(SOURCES, encoding='utf-8')) if len(r) == 2}
    need = []
    for t in T:
        link, name = t['photo'], t['who']
        if not link or not name:
            continue
        f, key = slug(name) + '.jpg', slug(name)
        if done.get(key) == link and os.path.exists(os.path.join(SPEAKERS, f)):
            continue
        fid = drive_id(link)
        if not fid:
            need.append((name, link))
            continue
        try:
            from PIL import Image, ImageOps
            req = urllib.request.Request(f'https://drive.google.com/uc?export=download&id={fid}', headers={'User-Agent': 'Mozilla/5.0'})
            data = urllib.request.urlopen(req, timeout=60).read()
            im = ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert('RGB')
            w, h = im.size; side = min(w, h)
            left, top = (w - side) // 2, int((h - side) * 0.2)  # keep a little more of the top, where the face is
            im.crop((left, top, left + side, top + side)).resize((400, 400), Image.LANCZOS).save(os.path.join(SPEAKERS, f), 'JPEG', quality=85, optimize=True)
            done[key] = link
            print(f'Saved photo for {name}: assets/speakers/{f}')
        except Exception as x:
            need.append((name, f'{link} (could not read it as a picture: {x}; check it is shared with "anyone with the link")'))
    with open(SOURCES, 'w', encoding='utf-8', newline='') as fh:
        csv.writer(fh).writerows(sorted(done.items()))
    return need


def end(t): return t['utc'] + datetime.timedelta(minutes=30)
def who_line(t, sep): return (t['who'] + (sep + t['inst'] if t['inst'] else '')) if t['who'] else 'Speaker to be confirmed'

SIL = ('<svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMax meet" aria-hidden="true">'
       '<g transform="translate(1.2,1.2)" fill="rgba(10,30,54,.14)"><circle cx="50" cy="41" r="17"/><path d="M14,104 C14,76 31,63 50,63 C69,63 86,76 86,104Z"/></g>'
       '<g transform="translate(-.8,-.8)" fill="rgba(255,255,255,.55)"><circle cx="50" cy="41" r="17"/><path d="M14,104 C14,76 31,63 50,63 C69,63 86,76 86,104Z"/></g>'
       '<g fill="#9DBBDA"><circle cx="50" cy="41" r="17"/><path d="M14,104 C14,76 31,63 50,63 C69,63 86,76 86,104Z"/></g></svg>')

def avatar(t, cls, spot=False):
    idattr = ' id="spot-photo"' if spot else ''
    if not t['who']:
        return f'<span{idattr} class="ph {cls} ini" role="img" aria-label="Speaker to be confirmed"><span>TBC</span></span>'
    f = slug(t['who']) + '.jpg'
    if os.path.exists(os.path.join(SPEAKERS, f)):
        return f'<span{idattr} class="ph {cls}" role="img" aria-label="Photo of {e(t["who"])}"><img src="/assets/speakers/{f}" alt="" width="400" height="400" loading="lazy"></span>'
    return f'<span{idattr} class="ph {cls}" role="img" aria-label="Photo of {e(t["who"])}" style="background:#C9DCEF">{SIL}</span>'

def ics(t):
    s = ('BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//drericlim.com//virtual Grand Rounds//EN\r\nBEGIN:VEVENT\r\n'
         f'UID:vgr-{t["loc"]:%Y-%m-%d}@drericlim.com\r\nDTSTAMP:{t["utc"]:%Y%m%dT000000Z}\r\n'
         f'DTSTART:{t["utc"]:%Y%m%dT%H%M%SZ}\r\nDTEND:{end(t):%Y%m%dT%H%M%SZ}\r\n'
         f'SUMMARY:virtual Grand Rounds: {t["title"]}\r\n'
         f'DESCRIPTION:{who_line(t, ", ").replace(",", chr(92) + ",")}. Free. 1 CME point.\r\n'
         f'URL:{URL}\r\nEND:VEVENT\r\nEND:VCALENDAR')
    return 'data:text/calendar;charset=utf-8,' + urllib.parse.quote(s, safe='-/:')

def fname(t): return f'virtual-grand-rounds-{t["loc"]:%Y-%m-%d}.ics'


def upcoming(T):
    now = datetime.datetime.now(datetime.timezone.utc)
    up = [t for t in T if end(t) > now][:UPCOMING] or T[-1:]
    s = up[0]
    rows = []
    for k, t in enumerate(up):
        loc = t['loc']
        rows.append(f'      <li class="s4-row{" is-spot" if k == 0 else ""}" data-end="{end(t):%Y-%m-%dT%H:%M:%SZ}" '
                    f'data-when="{loc:%A} {loc.day} {loc:%B}" data-title="{e(t["title"])}" '
                    f'data-who="{e(t["who"] or "Speaker to be confirmed")}" data-inst="{e(t["inst"])}" '
                    f'data-ics="{ics(t)}" data-file="{fname(t)}">{avatar(t, "s4-avatar")}<span class="s4-text">'
                    f'<span class="s4-date">{loc:%A} {loc.day} {loc:%b}</span><span class="s4-rt">{e(t["title"])}</span>'
                    f'<span class="s4-rw">{e(who_line(t, ", "))}</span></span></li>')
    return f'''    <article class="s4-spot reveal" aria-labelledby="spot-title">
      <div class="s4-sbody">
        <p class="s-label" id="spot-when">Next session · {s["loc"]:%A} {s["loc"].day} {s["loc"]:%B}, 08:00 UK time</p>
        <h3 class="s4-title" id="spot-title">{e(s["title"])}</h3>
        <p class="s4-who"><strong id="spot-who">{e(s["who"] or "Speaker to be confirmed")}</strong><br><span id="spot-inst">{e(s["inst"])}</span></p>
        <div class="s4-act"><a class="btn-light" href="{REGISTER}" target="_blank" rel="noopener">Register free<span aria-hidden="true"> ↗</span><span class="sr-only"> (opens in a new tab)</span></a><a class="s-cal light" id="spot-cal" href="{ics(s)}" download="{fname(s)}">Add to calendar</a></div>
      </div>
      <div class="s4-pwrap">{avatar(s, "s4-photo", spot=True)}</div>
    </article>
    <p class="intro-lbl s4-lbl">Also coming up</p>
    <ol class="s4-list reveal" style="--ra:{max(1, (len(up) - 1 + 1) // 2)}">
''' + '\n'.join(rows) + '\n    </ol>\n'


def programme(T):
    months = {}
    for t in T:
        months.setdefault(t['loc'].month, []).append(t)
    def col(ms):
        out = '      <div class="p-col">\n'
        for m in ms:
            if m not in months:
                continue
            out += f'        <h3 class="p-month">{months[m][0]["loc"]:%B}</h3>\n        <ol class="p-list">\n'
            for t in months[m]:
                out += (f'          <li class="p-row" data-end="{end(t):%Y-%m-%dT%H:%M:%SZ}"><span class="p-date">{t["loc"].day} {t["loc"]:%b}</span>'
                        f'<span class="p-main"><span class="p-talk">{e(t["title"])}</span><span class="p-who">{e(who_line(t, " · "))}</span></span></li>\n')
            out += '        </ol>\n'
        return out + '      </div>\n'
    return '    <div class="programme">\n' + col(range(1, 7)) + col(range(7, 13)) + '    </div>\n'


def jstr(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'

def jsonld(T):
    subs = []
    for t in T:
        perf = ''
        if t['who']:
            aff = f', "affiliation": {{"@type": "Organization", "name": {jstr(t["inst"].rsplit(", ", 1)[0])}}}' if t['inst'] else ''
            perf = f',\n          "performer": {{"@type": "Person", "name": {jstr(t["who"])}{aff}}}'
        subs.append(f'''        {{
          "@type": "Event",
          "name": {jstr(t["title"])},
          "startDate": "{t["loc"].isoformat(timespec="minutes")}",
          "endDate": "{(t["loc"] + datetime.timedelta(minutes=30)).isoformat(timespec="minutes")}",
          "eventStatus": "https://schema.org/EventScheduled",
          "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
          "location": {{"@type": "VirtualLocation", "url": "{URL}"}},
          "isAccessibleForFree": true,
          "offers": {{"@type": "Offer", "price": "0", "priceCurrency": "GBP", "availability": "https://schema.org/InStock", "url": "{URL}"}},
          "organizer": {{"@id": "https://www.drericlim.com/#physician"}}{perf},
          "superEvent": {{"@id": "{URL}#series"}}
        }}''')
    return '\n' + ',\n'.join(subs)


def splice(src, start_mark, end_mark, new, after_start=False):
    a = src.index(start_mark) + (len(start_mark) if after_start else 0)
    b = src.index(end_mark, a)
    return src[:a] + new + src[b:]


def main():
    src_arg = sys.argv[1] if len(sys.argv) > 1 else DATA
    raw, rows = read_csv(src_arg)
    T = talks(rows)
    need = photos(T)
    N, year = len(T), T[0]['loc'].year
    page = open(PAGE, encoding='utf-8').read()
    page = splice(page, '    <article class="s4-spot', '    <p class="up-empty">', upcoming(T))
    page = splice(page, '    <div class="programme">', '    </details>', programme(T))
    page = splice(page, '"subEvent": [', '\n      ]\n    },', jsonld(T), after_start=True)
    page = re.sub(r'"name": "virtual Grand Rounds \d{4}"', f'"name": "virtual Grand Rounds {year}"', page)
    page = re.sub(r'("@id": "[^"]*#series",[^}]*?"startDate": ")[\d-]+(",\s*"endDate": ")[\d-]+', lambda m: f'{m.group(1)}{T[0]["loc"]:%Y-%m-%d}{m.group(2)}{T[-1]["loc"]:%Y-%m-%d}', page, count=1, flags=re.S)
    page = re.sub(r'\d{4} programme</', f'{year} programme</', page)
    page = re.sub(r'(<h2 id="programme-title">)\d+ lectures', rf'\g<1>{N} lectures', page)
    page = re.sub(r'See all \d+ lectures', f'See all {N} lectures', page)
    page = re.sub(r'The \d{4} programme: \d+ free', f'The {year} programme: {N} free', page)
    page = re.sub(r'virtual Grand Rounds \d{4}: Free Thoracic', f'virtual Grand Rounds {year}: Free Thoracic', page)
    page = re.sub(r'The \d{4} series has finished', f'The {year} series has finished', page)
    old = open(PAGE, encoding='utf-8').read()
    if os.path.abspath(src_arg) != DATA:
        open(DATA, 'w', encoding='utf-8').write(raw if raw.endswith('\n') else raw + '\n')
    if page != old:
        open(PAGE, 'w', encoding='utf-8').write(page)
        print(f'Updated the page: {N} talks in {year}.')
    else:
        print('No change to the page.')
    if need:
        msg = 'Photos that need Claude (the link is not a Google Drive picture):\n' + '\n'.join(f'- {n}: {l}' for n, l in need)
        print(msg)
        if os.environ.get('GITHUB_STEP_SUMMARY'):
            open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(msg + '\n')


if __name__ == '__main__':
    main()
