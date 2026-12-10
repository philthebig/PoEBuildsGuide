#!/usr/bin/env python3
"""Builds the static data files the guide pages lazy-load.
Inputs (cached under tools3/cache/, downloaded from RePoE-fork and GGG's skilltree-export on first run):
  gems.json, gem_tags.json, base_items.json, uniques.json  <- https://repoe-fork.github.io/  (game data as of 3.29; GGG has not yet shipped 3.30 data files)
  tree330.json <- grindinggear/skilltree-export 'data.json' ("3.30.0 preview" commit 550fb34)
  data/<slug>-pob.raw.json   <- extract_pob.py (decoded PoB specs, items, skills)
Outputs: data/<slug>-gems.json, data/<slug>-pob.json, data/tree.json, assets/art/*.webp
Run: python3 build_assets.py   (stdlib only)"""
import os, sys, re, json, glob, urllib.request, urllib.parse, hashlib, math

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(HERE, '..'))
CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True)
DATA = os.path.join(SITE, 'data'); ART = os.path.join(SITE, 'assets', 'art'); os.makedirs(ART, exist_ok=True)
REPOE = 'https://repoe-fork.github.io/'
TREE330 = 'https://raw.githubusercontent.com/grindinggear/skilltree-export/550fb34ae7fca9ec4d760a2ac845bb2ba1032ec3/data.json'

def fetch(url, dest, binary=False):
    if os.path.exists(dest) and os.path.getsize(dest) > 0: return True
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'poe-guide-330 build (personal)'})
        with urllib.request.urlopen(req, timeout=60) as r: open(dest, 'wb').write(r.read())
        return True
    except Exception as e:
        print('  fetch failed', url, e); return False

def load(name, url):
    p = os.path.join(CACHE, name); fetch(url, p); return json.load(open(p))

gems = load('gems.json', REPOE + 'gems.json'); gtags = load('gem_tags.json', REPOE + 'gem_tags.json')
base_items = load('base_items.json', REPOE + 'base_items.json'); uniques = load('uniques.json', REPOE + 'uniques.json')

# ---------------------------------------------------------------- 3.30 notes overlay (from forum threads 4013680 + 4013898)
NOTES330 = {
  'Flame Link': 'Added fire damage is now 3% of maximum life (was 5%).',
  'Summon Flame Golem': 'Flame Golem: damage at level 20 is now 24% (was 29%), 15% area of effect.',
  'Summon Stone Golem': 'Stone Golem: now grants 16% increased defences (was 20%).',
  'Summon Lightning Golem': 'Lightning Golem: now grants 8% attack and cast speed (was 10%).',
  'Pact of Beidat': 'Now 4 chains / projectiles (was 6).',
  'Winter Orb': 'Now 70% damage effectiveness, 307 to 460 cold damage, 2 projectiles.',
  'Transfusion': 'Changed in 3.30 (see the official New and Changed Gems post).',
  'Transfusion Support': 'Changed in 3.30 (see the official New and Changed Gems post).',
  'Vaal Sacrifice Support': 'Changed in 3.30: leaves 20% life/ES.',
  'Berserk': 'Berserk buff description was fixed in 3.30 (no numbers changed in the notes).',
}

def norm(n):
    n = (n or '').replace('’', "'").strip()
    n = re.sub(r'\s*\(.*?\)\s*$', '', n).strip()
    return n

by_name = {}
for k, v in gems.items():
    by_name.setdefault(v['display_name'], []).append(k)
def pick_key(keys, want_support=None):
    keys = sorted(keys, key=lambda k: (bool(re.search(r'Alt[XYZ]$', k)), 'Royale' in k, k.startswith('Vaal'), len(k)))
    return keys[0]
def resolve(name):
    n = norm(name)
    if not n: return None
    cands = by_name.get(n) or by_name.get(n + ' Support') or by_name.get(re.sub(r' Support$', '', n))
    return pick_key(cands) if cands else None

def clean(s):
    s = re.sub(r'\[([^\]|]+)\|([^\]]+)\]', r'\2', s)
    s = re.sub(r'\[([^\]]+)\]', r'\1', s)
    return s
def fmtnum(x):
    s = ('%.2f' % x).rstrip('0').rstrip('.'); return s
HANDLERS = {'locations_to_metres': 0.1, 'per_minute_to_per_second': 1/60, 'milliseconds_to_seconds': 0.001, 'divide_by_one_hundred': 0.01, 'divide_by_ten_1dp': 0.1, 'divide_by_one_thousand': 0.001}
def quality_lines(qs, qpct=20):
    out = []
    for q in qs or []:
        def sub(m):
            sid, *hs = m.group(1).split('/')
            val = q['stats'].get(sid)
            if val is None: raise KeyError
            v = val * qpct / 1000.0
            for h in hs:
                if h not in HANDLERS: raise KeyError
                v *= HANDLERS[h]
            return fmtnum(v)
        try: out.append(clean(re.sub(r'\{([^}]+)\}', sub, q['stat'])))
        except KeyError: pass
    return out

def art_for_gem(key):
    bi = base_items.get(gems[key]['base_item']['id'])
    vi = bi and bi.get('visual_identity')
    return vi and vi.get('dds_file')

def get_art(dds):
    """download Art/2DItems/... (repoe-fork exports png+webp) to assets/art/, return site path or None"""
    if not dds: return None
    rel = re.sub(r'\.dds$', '.webp', dds)
    fn = hashlib.md5(rel.encode()).hexdigest()[:12] + '.webp'
    dest = os.path.join(ART, fn)
    if os.path.exists(dest) and os.path.getsize(dest) > 0: return '/assets/art/' + fn
    url = REPOE + urllib.parse.quote(rel)
    return '/assets/art/' + fn if fetch(url, dest) else None

def compact_gem(key, display):
    v = gems[key]; st = v['static']; ap = v.get('active_skill') or {}
    levels = {}
    for lv, p in v['per_level'].items():
        if int(lv) > 21: continue
        sr = p.get('stat_requirements') or {}
        costs = {k: x for k, x in (p.get('costs') or {}).items() if x}
        res = {k: x for k, x in (p.get('reservations') or {}).items() if x}
        txt = []
        for t in (p.get('stat_text') or {}).values():
            txt += [clean(x) for x in t.split('\n')]
        levels[lv] = dict(rl=p.get('required_level'), s=sr.get('str') or 0, d=sr.get('dex') or 0, i=sr.get('int') or 0,
                          c=costs, rs=res, dm=p.get('damage_multiplier'), de=p.get('damage_effectiveness'), cd=p.get('cooldown'), t=txt)
    stat_txt = []
    for t in (st.get('stat_text') or {}).values(): stat_txt += [clean(x) for x in t.split('\n')]
    tags = [gtags.get(t) or None for t in v.get('tags', [])]
    tags = [t for t in tags if t]
    sg = v.get('support_gem') or {}
    out = dict(n=display, k=v['color'], sup=bool(v['is_support']), tags=tags, ct=v.get('cast_time'),
               desc=clean(ap.get('description') or ''), sdesc=sg.get('support_text') or '',
               crit=st.get('crit_chance'), stat=stat_txt, q=quality_lines(st.get('quality_stats')),
               atk='Attack' in (ap.get('types') or []), lv=levels, max=v['base_item'].get('max_level'),
               ico=get_art(art_for_gem(key)), key=key)
    n330 = NOTES330.get(v['display_name'])
    if n330: out['n330'] = n330
    return out

def gem_names_from_build(slug):
    names = set()
    b = json.load(open(os.path.join(SITE, 'builds', slug + '.json')))
    def walk(o):
        if isinstance(o, dict):
            if o.get('type') == 'setup':
                for c in o['cards']:
                    for g in c['gems']: names.add(g['name'])
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(b)
    raw = os.path.join(DATA, slug + '-pob.raw.json')
    if os.path.exists(raw):
        d = json.load(open(raw))
        for s in d['stages']:
            for g in s['skills']:
                for gm in g['gems']: names.add(gm['name'])
    return names

def build_gems(slug):
    out = {}; miss = []
    for n in sorted(gem_names_from_build(slug)):
        k = resolve(n)
        if not k:
            if norm(n): miss.append(n)
            continue
        c = compact_gem(k, gems[k]['display_name'])
        out[gems[k]['display_name']] = c
        out[norm(n)] = {'alias': gems[k]['display_name']} if norm(n) != gems[k]['display_name'] else out[gems[k]['display_name']]
    json.dump(out, open(os.path.join(DATA, slug + '-gems.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(slug, 'gems', len([v for v in out.values() if 'alias' not in v]), 'missing (not in 3.29 data):', miss, 'size', os.path.getsize(os.path.join(DATA, slug + '-gems.json')))

# ---------------------------------------------------------------- item art
uniq_by_name = {}
for k, u in uniques.items():
    if u.get('is_alternate_art'): continue
    uniq_by_name.setdefault(u['name'], u)
base_by_name = {}
for k, b in base_items.items():
    if b.get('release_state') == 'unreleased': continue
    base_by_name.setdefault(b['name'], b)

COLORS = {'0': '#000', '1': '#d02020', '2': '#20c020', '3': '#4060ff', '4': '#e0d020', '5': '#c040c0', '6': '#40d0d0', '7': '#c8c8c8', '8': '#8c8c8c', '9': '#666'}
def pob_color_html(s):
    """convert PoB ^xRRGGBB / ^N colour codes to html spans"""
    out = []; i = 0; open_ = False
    while i < len(s):
        if s[i] == '^' and i + 1 < len(s):
            m = re.match(r'\^x([0-9A-Fa-f]{6})', s[i:])
            if m: col = '#' + m.group(1); i += 8
            elif s[i + 1] in COLORS: col = COLORS[s[i + 1]]; i += 2
            else: out.append('^'); i += 1; continue
            if open_: out.append('</span>')
            out.append(f'<span style="color:{col}">'); open_ = True
        else:
            c = s[i]; out.append({'<': '&lt;', '>': '&gt;', '&': '&amp;'}.get(c, c)); i += 1
    if open_: out.append('</span>')
    return ''.join(out)
def strip_codes(s): return re.sub(r'\^x[0-9A-Fa-f]{6}|\^\d', '', s or '')

def build_pob(slug):
    raw = os.path.join(DATA, slug + '-pob.raw.json')
    d = json.load(open(raw)); items = {}
    miss = []
    for key, it in d['items'].items():
        lines = it['lines']
        # drop header lines (title / base / name) the viewer renders itself
        plain = [strip_codes(l) if l else None for l in lines]
        hdr = 0
        names = [it.get('title'), it.get('base')] if it.get('title') else [it.get('name')]
        for nm in names:
            if hdr < len(plain) and plain[hdr] and plain[hdr].strip() == (nm or '').strip(): hdr += 1
        body = lines[hdr:]
        while body and not body[0]: body = body[1:]
        art = None
        u = uniq_by_name.get(it.get('title') or it.get('name')) if it['rarity'] in ('UNIQUE', 'RELIC') else None
        dds = (u or {}).get('visual_identity', {}).get('dds_file')
        if not dds:
            b = base_by_name.get(it.get('base'))
            dds = b and (b.get('visual_identity') or {}).get('dds_file')
        art = get_art(dds)
        if not art: miss.append((it.get('title') or it.get('name'), it.get('base')))
        items[key] = dict(r=it['rarity'], t=it.get('title') or it.get('name'), b=it.get('base') if it.get('title') else None,
                          ty=it.get('itype'), cor=it.get('corrupted'), art=art,
                          html=['' if not l else pob_color_html(l) for l in body])
    d['items'] = items
    for s in d['stages']:
        s['overrides'] = {k: dict(name=v['name'], stats=[x.strip() for x in v['stats'] if x.strip()]) for k, v in s['overrides'].items()}
        for c in s['cluster']:
            c['stats'] = list((c.get('stats') or {}).values()) if isinstance(c.get('stats'), dict) else (c.get('stats') or [])
        st = s['stats']; s['stats'] = {k: round(v, 1) if isinstance(v, float) else v for k, v in st.items()}
    json.dump(d, open(os.path.join(DATA, slug + '-pob.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(slug, 'items', len(items), 'no-art:', miss, 'size', os.path.getsize(os.path.join(DATA, slug + '-pob.json')))

# ---------------------------------------------------------------- tree
def build_tree():
    t = load('tree330.json', TREE330)
    t29 = None
    c = t['constants']; radii = c['orbitRadii']; per = c['skillsPerOrbit']
    ang16 = [0,30,45,60,90,120,135,150,180,210,225,240,270,300,315,330]
    ang40 = [0,10,20,30,40,45,50,60,70,80,90,100,110,120,130,135,140,150,160,170,180,190,200,210,220,225,230,240,250,260,270,280,290,300,310,315,320,330,340,350]
    def angle(orbit, idx):
        n = per[orbit]
        if n == 16: return math.radians(ang16[idx])
        if n == 40: return math.radians(ang40[idx])
        return 2 * math.pi * idx / n
    groups = t['groups']
    def pos(n):
        g = groups[str(n['group'])]
        a = angle(n['orbit'], n['orbitIndex']); r = radii[n['orbit']]
        return g['x'] + r * math.sin(a), g['y'] - r * math.cos(a)
    nodes = {}; stats = {}; asc_names = {}
    def sidx(lines):
        res = []
        for l in lines:
            l = clean(l)
            if l not in stats: stats[l] = len(stats)
            res.append(stats[l])
        return res
    for nid, n in t['nodes'].items():
        if nid == 'root': continue
        if n.get('isProxy') or n.get('isBlighted') and False: pass
        if 'group' not in n: continue
        x, y = pos(n)
        typ = 'k' if n.get('isKeystone') else 'n' if n.get('isNotable') else 'm' if n.get('isMastery') else 'j' if n.get('isJewelSocket') else 'a' if n.get('isAscendancyStart') else 'x' if n.get('classStartIndex') is not None else 'o'
        rec = dict(i=int(nid), n=clean(n.get('name') or ''), x=round(x, 1), y=round(y, 1), t=typ, s=sidx(n.get('stats') or []),
                   o=[int(o) for o in n.get('out', []) if o != 'root'], g=n['group'], r=n['orbit'])
        if n.get('ascendancyName'): rec['asc'] = n['ascendancyName']
        if n.get('isMultipleChoiceOption') or n.get('isMultipleChoice'): rec['mc'] = 1
        if n.get('classStartIndex') is not None: rec['cs'] = n['classStartIndex']
        if n.get('isMastery'):
            rec['me'] = {str(e['effect']): sidx(e.get('stats', [])) for e in n.get('masteryEffects', [])}
        nodes[nid] = rec
    # arcs: edge between two nodes in the same group+orbit is drawn as an arc around the group centre
    out = dict(version='3.30.0 preview (GGG skilltree-export)', stats=[s for s, _ in sorted(stats.items(), key=lambda kv: kv[1])],
               nodes=list(nodes.values()),
               groups={gid: [round(g['x'], 1), round(g['y'], 1)] for gid, g in groups.items()},
               radii=radii, bounds=[t['min_x'], t['min_y'], t['max_x'], t['max_y']],
               classes=[dict(name=cl['name'], asc=[a['name'] for a in cl['ascendancies']]) for cl in t['classes']])
    json.dump(out, open(os.path.join(DATA, 'tree.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print('tree nodes', len(nodes), 'size', os.path.getsize(os.path.join(DATA, 'tree.json')))

def build_art_bundles():
    """One JSON of data-URIs per build (assets/art-<slug>.json): keeps the deploy to a handful of files and the page to one request."""
    import base64
    os.makedirs(os.path.join(SITE, 'assets'), exist_ok=True)
    for p in glob.glob(os.path.join(DATA, '*-gems.json')):
        slug = os.path.basename(p)[:-len('-gems.json')]
        paths = set(re.findall(r'/assets/art/[0-9a-f]+\.webp', open(p).read()))
        pp = os.path.join(DATA, slug + '-pob.json')
        if os.path.exists(pp): paths |= set(re.findall(r'/assets/art/[0-9a-f]+\.webp', open(pp).read()))
        bundle = {}
        for a in sorted(paths):
            f = os.path.join(SITE, a.lstrip('/'))
            if os.path.exists(f): bundle[a] = 'data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
        out = os.path.join(SITE, 'assets', f'art-{slug}.json')
        json.dump(bundle, open(out, 'w'), separators=(',', ':'))
        print(slug, 'art bundle', len(bundle), 'images', os.path.getsize(out), 'bytes')

if __name__ == '__main__':
    what = sys.argv[1:] or ['tree', 'gems', 'pob']
    slugs = [os.path.basename(p)[:-len('-pob.raw.json')] for p in glob.glob(os.path.join(DATA, '*-pob.raw.json'))]
    if 'tree' in what: build_tree()
    if 'gems' in what:
        for p in glob.glob(os.path.join(SITE, 'builds', '*.json')): build_gems(os.path.basename(p)[:-5])
    for s in slugs:
        if 'pob' in what: build_pob(s)
    if 'art' in what or not sys.argv[1:]: build_art_bundles()
