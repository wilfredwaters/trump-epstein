"""Build data.js from the tables in data/.

  python3 tools/build.py

Reads places.csv, events.csv, flows.csv, people.csv, pageants.csv, figures.csv, flights.csv, scans.csv, airports.csv and overture.csv; checks that every reference resolves, every date
parses and every source has a link; writes data.js. Exits with a message on the first problem, so a bad row
never reaches the page.
"""
import csv, json, re, sys, math
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'

KINDS = {'epjudge', 'pageant', 'said', 'accused', 'court', 'network', 'files', 'press', 'property', 'travel'}
PEOPLE = {'convicted', 'charged', 'court', 'accuser', 'survivor', 'trump'}
PLACE_KINDS = {'property', 'trump', 'pageant', 'studio', 'state', 'court', 'jail', 'press', 'airport', 'place'}
PLACED = {'venue', 'town', 'none'}           # a pageant: at its mapped venue, at its town, or not placed
FIELDS = {'politics', 'business', 'science', 'stars'}   # the public figures on the flights, by field
TIERS = {'record', 'reported', 'unverified'}
LINES = {'network', 'custody'}
STEP_DEG = 0.02              # the jet's track: a point about every 2 km
COORD_DP = 5                 # footprint coordinates: about 1 m


def fail(msg):
    sys.exit('build.py: ' + msg)


def rows(name):
    with open(DATA / name, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def sources(text, where):
    # "label|url ;; label|url" -> [[label, url], ...]
    out = []
    for part in text.split(';;'):
        bits = part.strip().rsplit('|', 1)
        if len(bits) != 2 or not bits[1].startswith('http'):
            fail(f'{where}: a source without a link: {part!r}')
        out.append([bits[0].strip(), bits[1].strip()])
    return out


def places():
    out = {}
    for r in rows('places.csv'):
        if r['kind'] not in PLACE_KINDS:
            fail(f"place {r['key']}: unknown kind {r['kind']}")
        lat, lon = float(r['lat']), float(r['lon'])
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            fail(f"place {r['key']}: coordinates out of range")
        out[r['key']] = {'name': r['name'], 'lat': lat, 'lon': lon, 'kind': r['kind'], 'note': r['note']}
    return out


def local(path):
    """A file of the app's own, under media/: it must exist."""
    return bool(re.fullmatch(r'media/[\w.-]+', path)) and (ROOT / path).is_file()


def media(text, where):
    """Videos and pictures under a step's text, joined by ' ;; ':
    'video|YouTube id|label' (the id may end '?start=seconds'), 'page|url|label' (a document in a frame), 'tiktok|video id|label|page[|media/copy.mp4]' or 'image|url|caption|link'."""
    out = []
    for item in filter(None, (x.strip() for x in text.split(';;'))):
        f = [x.strip() for x in item.split('|')]
        if f[0] == 'video' and len(f) == 3 and (m := re.fullmatch(r'([\w-]{11})(?:\?start=(\d+))?', f[1])):
            out.append({'video': m[1], 'label': f[2], **({'start': int(m[2])} if m[2] else {})})
        elif f[0] == 'tiktok' and len(f) in (4, 5) and re.fullmatch(r'\d{15,22}', f[1]) and f[3].startswith('https://www.tiktok.com/') and (len(f) == 4 or local(f[4])):
            # TikTok's player is unreliable and sets cookies: a copy of our own plays here (fifth field), else a link out
            out.append({'tiktok': f[1], 'label': f[2], 'link': f[3], **({'file': f[4]} if len(f) == 5 else {})})
        elif f[0] == 'watch' and len(f) == 3 and f[1].startswith('https://www.youtube.com/watch?v='):
            out.append({'watch': f[1], 'label': f[2]})   # a video whose uploader blocks embedding: a button that opens it
        elif f[0] == 'page' and len(f) == 3 and f[1].startswith('https://'):
            out.append({'page': f[1], 'label': f[2]})   # a document or article shown in a frame: only sites that allow it
        elif f[0] == 'image' and len(f) == 4 and (f[1].startswith('https://') or local(f[1])) and (f[3].startswith('https://') or local(f[3])):
            out.append({'image': f[1], 'label': f[2], 'link': f[3]})
        else:
            fail(f'{where}: bad media item {item!r}')
    return out


def figures():
    out = []
    for r in rows('figures.csv'):
        where = f"figure {r['key']}"
        if r['field'] not in FIELDS | {''}:
            fail(f"{where}: unknown field {r['field']}")
        f = {k: r[k] for k in ('key', 'name', 'field', 'role', 'note', 'after', 'step', 'photo', 'credit')}
        f['page'] = r['photo_page']
        f['sources'] = sources(r['sources'], where) if r['field'] else []
        if r['after']:
            f['afterSrc'] = sources(r['after_source'], where)[0]
            f['afterDate'] = r['after_date'] and date.fromisoformat(r['after_date']).isoformat()
        if r['field'] and not (r['role'] and r['note']):
            fail(f'{where}: no role or no answer')
        out.append(f)
    return out


def events(pl, only):
    out, last = [], ''
    for r in rows('events.csv'):
        where = 'event ' + r['id']
        date.fromisoformat(r['date'])
        if r['date'] < last:
            fail(f'{where}: out of date order')
        last = r['date']
        if r['kind'] not in KINDS:
            fail(f"{where}: unknown kind {r['kind']}")
        if r['place'] not in pl:
            fail(f"{where}: unknown place {r['place']}")
        e = {k: r[k] for k in ('id', 'date', 'shown', 'kind', 'place', 'title', 'text')}
        e['sources'] = sources(r['sources'], where)
        e['media'] = media(r.get('media', ''), where)
        if r.get('transcript'):
            e['transcript'] = [x.strip() for x in r['transcript'].split(';;') if x.strip()]   # a note, then the passages
        if r.get('read'):   # the article shown in a frame under the sources: free, and a site that allows framing
            u, _, lab = r['read'].partition('|')
            if not (u.startswith('https://') and lab.strip()):
                fail(f'{where}: read needs an https link and a label, joined by |')
            e['read'] = {'page': u.strip(), 'label': lab.strip()}
        if r.get('gift'):   # NYT or WSJ gift links: those sites refuse frames, so a button opens them in a new tab
            e['gift'] = []
            for g in r['gift'].split(';;'):
                u, _, lab = g.strip().partition('|')
                if not (re.match(r'https://(www\.)?(nytimes|wsj)\.com/', u) and lab.strip()):
                    fail(f'{where}: a gift link must be an nytimes.com or wsj.com https link and a label, joined by |')
                e['gift'].append({'url': u.strip(), 'label': lab.strip()})
        if r.get('lead'):
            if r['lead'] != 'transcript':
                fail(f"{where}: lead can only be transcript")
            e['lead'] = r['lead']
        if r.get('quote'):
            q, _, q2 = r['quote'].partition(' ;; ')   # a second quote, shown under the first and stronger: 'words|who'
            if q2:
                w2, _, who2 = q2.rpartition('|')
                if not (w2 and who2):
                    fail(f'{where}: a second quote needs its words and who said them, joined by |')
                e['quote2'] = [w2.strip(), who2.strip()]
            words, _, who = q.rpartition('|')
            if not (words and who):
                fail(f'{where}: a quote needs its words and who said them, joined by |')
            head, _, words = words.rpartition('|')   # optional headline first: head|words|who
            e['quote'] = [words.strip(), who.strip()] + ([head.strip()] if head.strip() else [])
        e['also'] = (r.get('also') or '').split()
        bad = [k for k in e['also'] if k not in pl]
        if bad:
            fail(f'{where}: unknown also places {bad}')
        if r['logs'] == 'jet':
            e['jet'] = True
        elif r['logs']:
            span, _, who = r['logs'].partition(' +')
            e['logs'] = span.split('..')
            if who:
                if who not in only:
                    fail(f'{where}: unknown flight filter {who}')
                e['only'] = who
            if len(e['logs']) != 2 or not date.fromisoformat(e['logs'][0]) <= date.fromisoformat(e['logs'][1]):
                fail(f"{where}: bad log dates {r['logs']}")
        if r.get('group'):
            e['group'] = r['group']
        out.append(e)
    ids = [e['id'] for e in out]
    if len(set(ids)) != len(ids):
        fail('event ids repeat')
    return fold(out)


def ids_of(ev):
    """Every step id, a folded stop's members included: people, figures and flows may point at a member."""
    return {e['id'] for e in ev} | {x['id'] for e in ev for x in e.get('sub', [])}


def fold(ev):
    """Consecutive steps at one place, marked with one group, become one stop: it takes the first member's id,
    date and place, the group's title and text, and keeps every member whole in 'sub', in date order."""
    groups = {r['group']: r for r in rows('groups.csv')}
    out, at = [], {}
    for e in ev:
        g = e.pop('group', '')
        if not g:
            out.append(e)
            continue
        if g not in groups:
            fail(f"event {e['id']}: unknown group {g}")
        if g not in at:
            if e['id'] != g:
                fail(f"group {g}: must be named for its first member, not {e['id']}")
            r = groups[g]
            at[g] = {'id': g, 'date': e['date'], 'shown': r['shown'], 'kind': e['kind'], 'place': e['place'],
                     'title': r['title'], 'text': r['text'], 'own': r['own'], 'sources': [], 'media': [], 'also': [], 'sub': []}
            out.append(at[g])
        elif e['place'] != at[g]['place']:
            fail(f"event {e['id']}: group {g} is at {at[g]['place']}, not {e['place']}")
        at[g]['sub'].append(e)
    for g, x in at.items():
        if len(x['sub']) < 2:
            fail(f'group {g}: one member only')
    return out


def flows(pl, ev):
    ids, out = ids_of(ev), []
    for n, r in enumerate(rows('flows.csv'), 2):
        where = f'flows.csv line {n}'
        if r['event'] not in ids:
            fail(f"{where}: unknown event {r['event']}")
        legs = r['legs'].split('>')
        bad = [k for k in legs if k not in pl]
        if bad or len(legs) < 2:
            fail(f'{where}: bad legs {r["legs"]}')
        if r['tier'] not in TIERS or r['line'] not in LINES:
            fail(f'{where}: unknown tier or line')
        out.append({'event': r['event'], 'legs': legs, 'tier': r['tier'], 'line': r['line'], 'label': r['label'],
                    'tag': r.get('tag', ''), 'route': ''})
    return out


def people(ev):
    ids, out = ids_of(ev), []
    for r in rows('people.csv'):
        if r['group'] not in PEOPLE or r['step'] not in ids:
            fail(f"person {r['name']}: unknown group or step")
        out.append(r)
    return out


def teen_ages():
    """Miss Teen USA state titleholders' ages at the national pageant, by year: this map's own count (Wikipedia state pages)."""
    out = {}
    for r in rows('teen_state_ages.csv'):
        out.setdefault(r['year'], []).append([r['state'], r['age'], r['source']])
    return out

def pageants():
    # The pageants Trump owned, 1996-2015: [name, date (a day, or a year where the source gives only that), venue, city,
    # country, lat, lon, placed, contestants, under 18 (None: no ages published)]. Unplaced ones count but are not drawn.
    out = []
    for r in rows('pageants.csv'):
        where = f"pageant {r['pageant']} {r['date']}"
        if r['placed'] not in PLACED:
            fail(f'{where}: unknown placement {r["placed"]}')
        if len(r['date']) == 4:
            int(r['date'])
        else:
            date.fromisoformat(r['date'])
        ll = [float(r['lat']), float(r['lon'])] if r['placed'] != 'none' else [None, None]
        n = int(r['contestants'])
        u = int(r['under18']) if r['under18'] != '' else None   # blank: no ages published
        if u is not None and not 0 <= u <= n:
            fail(f'{where}: {u} under 18 of {n}')
        out.append([r['pageant'], r['date'], r['venue'], r['city'], r['country'], *ll, r['placed'], n, u])
    return out


def logs(fig):
    # Every logged flight: [date, from, to, Epstein listed (1 yes, 0 no, -1 no passenger list), the figures aboard (their
    # places in figures.csv), 1 if added from the scans or the press, 0 (no track), flight number, page of the scanned
    # logbook (0: none), hours in that logbook (null: not read)]. The last three only where a figure is aboard.
    ap, home = {}, {'US', 'VI', 'PR'}
    for r in rows('airports.csv') + rows('jet_airports.csv'):
        ap[r['code']] = [r['city'], float(r['lat']), float(r['lon']), int(r.get('country', 'US') not in home)]
    at = {f['key']: n for n, f in enumerate(fig)}
    scan = {(r['date'], r['flight'], r['from'], r['to']): (int(r['page']), float(r['hours']) if r['hours'] else None) for r in rows('scans.csv')}
    listed = {'yes': 1, 'no': 0, '': -1}
    legs, used = [], set()
    cols = {'date', 'aircraft', 'flight', 'from', 'to', 'epstein', 'with'}
    for r in rows('flights.csv') + rows('flights_added.csv'):
        date.fromisoformat(r['date'])
        who = r['with'].split()
        if set(r) - {'source'} != cols or set(who) - set(at) or r['epstein'] not in listed:
            fail(f'flights.csv: unexpected column or value in {r}')
        leg = [r['date'], r['from'], r['to'], listed[r['epstein']], [at[w] for w in who], int('source' in r)]
        if set(who) - {'maxwell'}:
            key = (r['date'], r['flight'], r['from'], r['to'])
            used.add(key)
            leg += [0, r['flight'], *scan.get(key, (0, None))]
        legs.append(leg)
    if set(scan) - used:
        fail(f'scans.csv: no such flight {sorted(set(scan) - used)[0]}')
    legs.sort(key=lambda l: l[0])
    return {'airports': ap, 'legs': legs}


def jet():
    # The campaign's day on Epstein's former jet: [date, from, to, -1, [], 0, [[lat, lon, meters above the airports], ...]].
    # The plane's own reports, evened out to a point every STEP_DEG so it moves steadily; gaps are joined straight.
    legs = {}
    for r in rows('jet.csv'):
        legs.setdefault((r['leg'], r['date'], r['from'], r['to']), []).append((float(r['lat']), float(r['lon']), int(r['alt_ft']) * 0.3048))
    out = []
    for (_, day, a, b), p in sorted(legs.items()):
        run = [0]
        for u, v in zip(p, p[1:]):
            run.append(run[-1] + math.hypot(v[0] - u[0], (v[1] - u[1]) * math.cos(math.radians(u[0]))))
        n, track, i = round(run[-1] / STEP_DEG), [], 0
        for k in range(n + 1):
            at = run[-1] * k / n
            while i < len(p) - 2 and run[i + 1] < at:
                i += 1
            f = (at - run[i]) / ((run[i + 1] - run[i]) or 1)
            lat, lon, alt = (u + (v - u) * f for u, v in zip(p[i], p[i + 1]))
            field = p[0][2] + (p[-1][2] - p[0][2]) * k / n
            track.append([round(lat, 4), round(lon, 4), max(0, round(alt - field))])
        out.append([day, a, b, -1, [], 0, track])
    return out


def footprints():
    # Overture footprints around the buildings the story stops at: outer rings, rounded; height where Overture has one.
    f = DATA / 'overture.csv'
    if not f.exists():
        return []
    out = []
    for r in rows('overture.csv'):
        g = json.loads(r['g'])
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        for p in polys:
            ring = [[round(x, COORD_DP), round(y, COORD_DP)] for x, y in p[0]]
            out.append({'r': ring, 'h': float(r['height']) if r['height'] else None})
    return out


def main():
    pl = places()
    fig = figures()
    ev = events(pl, FIELDS | {'commute'} | {f['key'] for f in fig})
    bad = [f['key'] for f in fig if f['step'] and f['step'] not in ids_of(ev)]
    if bad:
        fail(f'figures.csv: unknown step for {bad}')
    fl = flows(pl, ev)
    fp = footprints()
    lg = logs(fig)
    who = people(ev)
    jt = jet()
    body = json.dumps({'places': pl, 'events': ev, 'flows': fl, 'people': who, 'figures': fig, 'logs': lg, 'jet': jt, 'buildings': fp,
                       'pageants': pageants(), 'teenAges': teen_ages()},
                      ensure_ascii=False, separators=(',', ':'))
    (ROOT / 'data.js').write_text('// Built by tools/build.py from data/. Do not edit.\nwindow.DATA = ' + body + ';\n', encoding='utf-8')
    print(f'{len(ev)} events, {len(fl)} flows, {sum(not l[5] for l in lg['legs'])} flights, {len(fp)} footprints, {len(body)//1024} KB')


if __name__ == '__main__':
    main()
