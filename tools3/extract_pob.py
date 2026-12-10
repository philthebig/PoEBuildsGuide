#!/usr/bin/env python3
"""Decode PoB XML (pobb.in/<id>/raw, already decoded to /workspace/pob/<id>.xml) into data/<slug>-pob.json.
Uses PoB itself (headless, lupa) so item tooltips/stats are the real PoB output.
Run: /workspace/pob/venv/bin/python extract_pob.py [slug ...]   (needs /workspace/pob/pobsrc + lupa)"""
import os, sys, re, json, html
import xml.etree.ElementTree as ET
from lupa import luajit21

POB = '/workspace/pob'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
os.makedirs(OUT, exist_ok=True)

# ---- per build config: sources (PoB files) and which stages (specs) to export
BUILDS = {
  'earthshatter-berserker': [
    dict(id='lvl', name='Library_IT_guy campaign trees (LEVELING 1–6)', file='qaBw-u7dKYl', url='https://pobb.in/-qaBw-u7dKYl', include_prefix='LEVELING'),
    dict(id='lit', name='Library_IT_guy progression (Early Mapping to Uber)', file='qaBw-u7dKYl', url='https://pobb.in/-qaBw-u7dKYl', exclude_prefix='LEVELING'),
    dict(id='imx', name='ImExile (3.28 leveling PoB, reference)', file='EYzf3BsJemAt', url='https://pobb.in/EYzf3BsJemAt', stages='all'),
  ],
  'boneshatter-juggernaut': [
    dict(id='ziz', name='Zizaran (3.29 PoB, 3.30 notes)', file='ziz', url='https://pobb.in/qRFk_VlQJyRx', stages='all'),
  ],
  'penance-brand-elementalist': [
    dict(id='day1', name='animeprincess Day 1 PoB', file='CIOiseTzGrbX', url='https://pobb.in/CIOiseTzGrbX', stages='all', titles=['Day 1']),
    dict(id='dot', name='animeprincess DoT-cap PoB', file='7w6PsIVeeguZ', url='https://pobb.in/7w6PsIVeeguZ', stages='all', titles=['DoT cap (endgame)']),
  ],
}

LUA_BOOT = r'''
package.path = "./?.lua;../runtime/lua/?.lua;../runtime/lua/?/init.lua;/workspace/pob/?.lua;" .. package.path
package.preload["lua-utf8"] = function() return dofile("/workspace/pob/utf8stub.lua") end
arg = {}
dofile("HeadlessWrapper.lua")
function recalc() build.buildFlag = true; runCallback("OnFrame"); build.calcsTab:BuildOutput(); runCallback("OnFrame") end
function stageData(specIdx, itemSetId, skillSetId)
  local res = { items = {}, stats = {}, cluster = {} }
  pcall(function() build.treeTab:SetActiveSpec(specIdx) end)
  if skillSetId then pcall(function() build.skillsTab:SetActiveSkillSet(skillSetId) end) end
  if itemSetId then pcall(function() build.itemsTab:SetActiveItemSet(itemSetId) end) end
  recalc()
  pcall(function() build.spec:BuildClusterJewelGraphs() end)
  recalc()
  local o = build.calcsTab.mainOutput or {}
  for _, k in ipairs({"Life","EnergyShield","Armour","Evasion","FireResist","ColdResist","LightningResist","ChaosResist","BlockChance","SpellBlockChance","EffectiveMovementSpeedMod","TotalEHP","CombinedDPS","TotalDPS","FullDPS","Str","Dex","Int","Mana","PhysicalDamageReduction","AttackDodgeChance","EffectiveSpellSuppressionChance"}) do
    if o[k] then res.stats[k] = o[k] end
  end
  if itemSetId then
    local set = build.itemsTab.itemSets[itemSetId]
    for name, sl in pairs(set) do
      if type(sl) == "table" and sl.selItemId and sl.selItemId > 0 and build.itemsTab.items[sl.selItemId] then
        local it = build.itemsTab.items[sl.selItemId]
        local tt = new("Tooltip"):Tooltip()
        local ok = pcall(function() build.itemsTab:AddItemTooltip(tt, it) end)
        local lines = {}
        if ok then
          for _, l in ipairs(tt.lines) do
            if l.text and (l.text:find("Tip: Press Ctrl") or l.text:find("Equipping this item") ) then break end
            lines[#lines+1] = l.text or false
          end
        end
        res.items[#res.items+1] = { slot = name, id = sl.selItemId, rarity = it.rarity, title = it.title, name = it.name, base = it.baseName, itype = it.type, corrupted = it.corrupted and true or false, lines = lines, ok = ok }
      end
    end
  end
  for id, node in pairs(build.spec.nodes) do
    if type(id) == "number" and id >= 65536 and (build.spec.allocNodes[id] or build.spec.nodes[id]) then
      res.cluster[#res.cluster+1] = { id = id, name = node.dn, stats = node.sd, type = node.type }
    end
  end
  return res
end
'''

def parse_braces(title):
    """Tokens inside { } kept as written (e.g. L1, 1), so {L1} does not match {1}."""
    tokens = set()
    for chunk in re.findall(r'\{([^}]*)\}', title or ''):
        for part in re.split(r'[,\s]+', chunk):
            part = part.strip()
            if part:
                tokens.add(part)
    return tokens

def clean_title(t):
    t = re.sub(r'\^x?[0-9A-Fa-f]{1,6}', lambda m: '' if len(m.group(0)) in (2, 8) else m.group(0), t or '')
    t = re.sub(r'\^\d', '', t)
    t = re.sub(r'\{[^}]*\}', '', t)
    return t.strip()

def main(only):
    os.chdir(os.path.join(POB, 'pobsrc/src'))
    L = luajit21.LuaRuntime(unpack_returned_tuples=True)
    L.execute(LUA_BOOT)
    L.execute('json = require("dkjson")')
    for slug, sources in BUILDS.items():
        if only and slug not in only: continue
        out = dict(slug=slug, sources=[], stages=[], items={}, )
        for src in sources:
            xml = open(f"{POB}/{src['file']}.xml", encoding='utf-8').read()
            root = ET.fromstring(xml)
            build = root.find('Build')
            out['sources'].append(dict(id=src['id'], name=src['name'], url=src['url'], level=build.get('level'), cls=build.get('className'), asc=build.get('ascendClassName')))
            L.globals().xmltext = xml
            L.execute('loadBuildFromXML(xmltext, "x"); recalc()')
            specs = root.find('Tree').findall('Spec')
            itemsets = root.find('Items').findall('ItemSet')
            skillsets = root.find('Skills').findall('SkillSet')
            xitems = {}
            used = 0
            for sp_i, sp in enumerate(specs):
                title = sp.get('title') or f'Spec {sp_i+1}'
                if src.get('titles'): title = src['titles'][sp_i] if sp_i < len(src['titles']) else title
                raw_title = title
                if src.get('include_prefix') and not (raw_title or '').startswith(src['include_prefix']):
                    continue
                if src.get('exclude_prefix') and (raw_title or '').startswith(src['exclude_prefix']):
                    continue
                used += 1
                nums = parse_braces(title)
                def pick(sets, label):
                    ids = [s.get('id') for s in sets]
                    ct = clean_title(title)
                    # 1) braces numbers
                    if nums:
                        for s in sets:
                            if nums & parse_braces(s.get('title')): return s
                    # 2) equal cleaned title
                    for s in sets:
                        if clean_title(s.get('title')) and clean_title(s.get('title')) == ct: return s
                    # 3) single set
                    if len(sets) == 1: return sets[0]
                    # 4) same index only if the lengths match
                    if len(sets) == len(specs): return sets[sp_i]
                    return None
                its = pick(itemsets, 'item'); sks = pick(skillsets, 'skill')
                spec_idx = sp_i + 1
                res = json.loads(L.eval(f'(function() return json.encode(stageData({spec_idx}, {int(its.get("id")) if its is not None else "nil"}, {int(sks.get("id")) if sks is not None else "nil"})) end)()'))
                # skills from XML
                groups = []
                if sks is not None:
                    for sk in sks.findall('Skill'):
                        gems = []
                        for g in sk.findall('Gem'):
                            gems.append(dict(name=g.get('nameSpec'), level=int(g.get('level') or 1), q=int(g.get('quality') or 0), on=g.get('enabled') != 'false', qid=g.get('qualityId')))
                        if gems:
                            groups.append(dict(slot=sk.get('slot'), label=sk.get('label'), on=sk.get('enabled') != 'false', gems=gems))
                mastery = {}
                for a, b in re.findall(r'\{(\d+),(\d+)\}', sp.get('masteryEffects') or ''): mastery[a] = int(b)
                sockets = {s.get('nodeId'): s.get('itemId') for s in sp.findall('Sockets/Socket')}
                overrides = {}
                for o in sp.findall('Overrides/*'):
                    overrides[o.get('nodeId')] = dict(name=o.get('dn'), stats=(o.text or '').strip().split('\n') if o.text and o.text.strip() else [])
                # items: dedupe into out['items'] with key src:itemId
                st_items = []
                for it in res['items']:
                    key = f"{src['id']}:{it['id']}"
                    if key not in out['items']:
                        out['items'][key] = {k: v for k, v in it.items() if k not in ('slot', 'id', 'ok')}
                    st_items.append(dict(slot=it['slot'], key=key))
                # jewels in tree sockets (by item id of the active item set)
                sock_items = {}
                for nid, iid in sockets.items():
                    key = f"{src['id']}:{iid}"
                    if key in out['items']: sock_items[nid] = key
                out['stages'].append(dict(
                    id=f"{src['id']}-{used}", source=src['id'], title=clean_title(title), spec=sp_i + 1,
                    treeVersion=sp.get('treeVersion'), classId=int(sp.get('classId')), ascendClassId=int(sp.get('ascendClassId') or 0),
                    nodes=[int(n) for n in sp.get('nodes').split(',') if n],
                    mastery=mastery, overrides=overrides, sockets=sock_items,
                    cluster=res['cluster'], items=st_items, skills=groups, stats=res['stats'],
                    gearFrom=clean_title(its.get('title')) if its is not None else None,
                    skillsFrom=clean_title(sks.get('title')) if sks is not None else None,
                ))
                print(slug, src['id'], title, '| items:', clean_title(its.get('title') or '') if its is not None else None, len(st_items), '| skills:', clean_title(sks.get('title') or '') if sks is not None else None, len(groups), '| nodes', len(res and sp.get('nodes').split(',')), 'cluster', len(res['cluster']))
        json.dump(out, open(os.path.join(OUT, f'{slug}-pob.raw.json'), 'w'), ensure_ascii=False)
if __name__ == '__main__':
    main(set(sys.argv[1:]))
