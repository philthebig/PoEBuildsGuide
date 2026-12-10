#!/usr/bin/env python3
"""Writes ../highlight.json: keyword dictionary used by build.mjs to mark NPCs, bosses, zones, quests, key actions.
Zone names come from RePoE world_areas.json (campaign areas, acts 1-10); the rest is hand-curated."""
import json, re, os, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True)
p = os.path.join(CACHE, 'world_areas.json')
if not os.path.exists(p): open(p, 'wb').write(urllib.request.urlopen('https://repoe-fork.github.io/world_areas.json', timeout=120).read())
w = json.load(open(p))
zones = set()
for k, v in w.items():
    if re.match(r'^(10|[1-9])_', k) and not v.get('is_map_area'):
        n = v['name']
        if n in ('The Atlas of Worlds', "Aspirant's Trial", "Aspirants' Plaza"): continue
        zones.add(n)
extra_z = ['Twilight Strand', 'Lioneye’s Watch']
both = set()
for n in zones | set(extra_z):
    both.add(n); both.add(n.replace("'", '’'))
    m = re.match(r'^The (.+)$', n)
    if m and len(m.group(1).split()) >= 2:
        both.add(m.group(1)); both.add(m.group(1).replace("'", '’'))
npc = ['Tarkleigh', 'Nessa', 'Bestel', 'Greust', 'Helena', 'Yeena', 'Silk', 'Clarissa', 'Maramoa', 'Hargan', 'Grigor', 'Lady Dialla', 'Dialla',
       'Siosa', 'Petarus and Vanja', 'Petarus', 'Vanja', 'Lani', 'Irasha', 'Lilly Roth', 'Tasuni', 'Weylam Roth', 'Weylam', 'Bannon',
       'Navali', 'Oyun', 'Kira', 'Sin', 'Eramir', 'Deshret', 'Commander Kirac', 'Kirac', 'Sin', 'Zana', 'Lilly']
boss = ['Hillock', 'Brutus', 'Merveil', 'Hailrake', 'Captain Fairgraves', 'Dweller of the Deep', 'Great White Beast', 'Weaver', 'Captain Arteri',
        'Vaal Oversoul', 'Kraityn', 'Oak', 'Alira', 'Piety', 'General Gravicius', 'Gravicius', 'Dominus', 'Lunaris', 'Solaris', 'Doedre', 'Maligaro',
        'Gruthkul', 'Yugul', 'Arakaali', 'Daresso', 'Kaom', 'Ryslatha', 'Shavronne', 'Tsoagoth', 'Brine King', 'Vilenta', 'Plaguewing', 'Abberath',
        'Tukohama', 'Garukhan', 'Shakari', 'Depraved Trinity', 'Basilisk', 'Kitava', 'Malachai', 'Fidelitas', 'Voll', 'Avarius', 'General Adus', 'Adus',
        'Gemling Legion', 'Dishonoured Queen', 'Justicar', 'Baleful Gem', 'Eber', 'Eber and Gruthkul', 'Fidelitas, the Mourning', 'The Mourning']
quest = ['A Fixture of Fate', 'An End', 'An Indomitable Spirit', 'Breaking Some Eggs', 'Breaking the Seal', 'Corpus Malachus', 'Enemy at the Gate',
         'Essence of the Artist', 'Essence of the Hag', 'Fallen from Grace', 'Intruders in Black', 'Kitava’s Torments', 'Lighting the Way', 'Lost in Love',
         'Mercy Mission', 'Piety’s Pets', 'Queen of the Sands', 'Reflection of Terror', 'Safe Passage', 'Sever the Right Hand', 'Sharp and Cruel',
         'The Caged Brute', 'The Cloven One', 'The Dweller of the Deep', 'The Eternal Nightmare', 'The Father of War', 'The Great White Beast',
         'The Key to Freedom', 'The Marooned Mariner', 'The Master of a Million Faces', 'The Ribbon Spool', 'The Ruler of Highgate', 'The Siren’s Cadence',
         'The Way Forward', 'Through Sacred Ground', 'Victario’s Secrets', 'Vilenta’s Vengeance', 'Web of Secrets', 'The Root of the Problem',
         'Deal with the Bandits', 'In Service to Science', 'Death to Purity', 'Return to Oriath', 'No Love for Old Ghosts', 'The Gemling Legion',
         'A Dirty Job', 'The Slaver', 'The Black Heart', 'Lost in Love', 'The Silver Locket', 'Shadow of the Vaal', 'The Misplaced Notes']
quest = quest + [q.replace('’', "'") for q in quest if '’' in q]
key = ['Waypoint', 'waypoint', 'Waypoints', 'waypoints', 'Logout', 'logout', 'Log out', 'log out', 'Lab trial', 'Lab Trial', 'Labyrinth', 'Normal Lab', 'Cruel Lab',
       'Merciless Lab', 'Eternal Lab', 'Trial of Ascendancy', 'town portal', 'portal', 'Portal', 'Trial of Piercing Truth', 'Trial of Swirling Fear',
       'Trial of Crippling Grief', 'Trial of Burning Rage', 'Trial of Lingering Pain', 'Trial of Stinging Doubt', 'Trial of Burning Rage']
pts = ['Passive Skill Points', 'Passive Skill Point', 'passive skill points', 'passive skill point', 'passive points', 'passive point',
       'Book of Specialisation', 'Book of Skill', 'Books of Skill', 'Skill Book', 'skill book', 'respec points', 'respec point', 'Respec', 'respec',
       'bandit', 'Bandit', 'Bandits', 'bandits', 'Ascendancy', 'ascendancy points', 'ascendancy point', 'Pantheon', 'Passive points', 'Passive point']
rew = ['quest reward', 'Quest reward', 'quest rewards', 'Quest rewards', 'reward list', 'rewards']
out = dict(npc=sorted(set(npc)), boss=sorted(set(boss)), zone=sorted(both), quest=sorted(set(quest)), key=sorted(set(key)), pts=sorted(set(pts)), rew=sorted(set(rew)))
json.dump(out, open(os.path.join(HERE, '..', 'highlight.json'), 'w'), ensure_ascii=False, indent=0)
print({k: len(v) for k, v in out.items()})
