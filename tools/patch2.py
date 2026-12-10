import re
p=open('es_data.py',encoding='utf8').read()
def region(start,end,new):
    global p
    i=p.index(start); j=p.index(end)
    assert i<j
    p=p[:i]+new+p[j:]
# ---------- changes + stages ----------
new_changes='''changes={"id":"changes","title":"What 3.30 changed around this build","html":f\'\'\'
<p>Everything below is quoted from the official 3.30.0 notes unless marked. Ruthless-only lines don’t apply to softcore trade.</p>
<h3>Direct</h3>
{q("Fixed a bug where Berserk Buff had an outdated description.")}
<h3>Mercenary-only lines (not your character)</h3>
{q("Pulverise Support on Mercenaries now has Supported Skills deal 25% more Melee Area Damage (previously 20%).")}
{q("Brutality Supports on Mercenaries no longer have Supported Skills deal no Chaos Damage or Supported Skills deal no Elemental Damage.")}
<h3>Gem vendor prices (campaign)</h3>
{q("Skill Gems with a starting level requirement between level 28 and level 33 now sell for an Orb of Alteration (previously an Orb of Chance).")}
{q("Skill Gems with a starting level requirement between level 34 and level 37 now sell for an Orb of Alchemy (previously an Orb of Chance).")}
{q("Orbs of Chance are now much rarer, due to becoming much more effective at resulting in Unique items, and are no longer offered by Vendors.")}
<p>{GEMPRICE_TEXT}</p>
<h3>Gear</h3>
{q("Amethyst Ring now has +13-19% to Chaos Resistance (previously +17-23%).")}
{q("All the above items can be updated to the new values using Blessed Orbs.")}
<p>Death Rush and every rare ring in the PoB is an Amethyst Ring. Whether Death Rush’s unique roll changes isn’t stated. Chaos resistance still matters: Day 1 has +19% on body armour and a ring, and the later sets have 28–40% on rare rings.</p>
{q("In Act 6 onwards, Rare and Magic Items now have a change to generate with an Item Tier, ranging from 2 to 5.")}
{q("In addition, Item Tier will influence the chance for the item to be a higher level base type (for Weapons and Armours), chance to have Quality, chance for higher Quality, and chance to have more Sockets and Socket links.")}
{q("For example, Stygian Vise requires an Item Tier of 5 to drop, while Steel Ring requires an Item Tier of at least 3 to drop.")}
<p>The Reddit Week-1 belt is a Stygian Vise rare. The notes say Stygian Vise still drops from its older sources “with much lower drop chances,” so expect it to be scarcer. The upside is better bases, quality and links from Act 6 on.</p>
<h3>Cluster jewels</h3>
{q("Fixed a bug where Cluster Jewels socketed between the Templar and Marauder areas of the Passive Skill Tree could be slightly misaligned.")}
<p>In the 3.29.1 tree data the Large socket this PoB uses (node 55190) sits about equally far from the Templar and Marauder start positions (about 5,434 and 5,471 units). That makes it a likely candidate for this fix. The effect on the allocated notables is unknown; re-import the PoB once it’s updated.</p>
<h3>Pantheon</h3>
{q("Divine Vessels are now Currency items that can be used on Maps to apply the Deified Enchantment Modifier.")}
{q("Deified Areas empower all Map Bosses with 25% increased Damage, 25% increased Attack and Cast Speed, 100% increased Toughness, 25% increased Area of Effect, and 50% increased Rarity of items dropped. In Deified areas, you can capture the souls of certain Map Bosses, dropping a filled Divine Vessel on death which can be used to upgrade your Pantheon powers.")}
<h3>Chieftain (relevant if you respec)</h3>
{q("The Chieftain's Tasalio, Cleansing Water Notable Passive Skill now grants Modifiers to Fire Resistance also apply to Cold and Lightning Resistances at 25% of their Value. (previously 50%).")}
{q("The Chieftain's minor Passive Skills leading up to Tasalio, the Cleansing Water and Valako, Storm's Embrace now grant +10% to Fire Resistance (previously 15%).")}
<p>No Juggernaut line appears in the notes.</p>\'\'\'}

STAGES=[
 [a(POB,"Day 1"),"75","Earthshatter from the start of mapping. Rares only: Karui Chopper, Lordly Plate with no life mods, Steelscale Gauntlets, Hydrascale Boots, Lacquered Helmet, Rustic Sash belt, Turquoise amulet, Two-Stone and Amethyst rings. Resolute Technique and Unwavering Stance. 6 ascendancy points. No jewels. Summon Flame Golem.","“The random crap you pick up in campaign” (guide)"],
 [a(POB,"Week 1 – Cluster + Echoes"),"96","Large and two medium cluster jewels, Forbidden Flame and Flesh, Glorious Vanity (Doryani, seed 2859), Echoes of Creation helmet (without the 90% multiplier yet), Death Rush, Eater of Worlds gloves, boots and body armour, Stygian Vise belt, Arsenal of Vengeance and Divine Shield. 8 ascendancy points with Aspect of Carnage.","“Optimized pre-Mageblood” (guide). No price given"],
 [a(POB,"Week 2 – Mageblood + Impale swap"),"98","Mageblood replaces the belt and its four utility flasks (all with 25% increased effect). Ashes of the Stars, Watcher’s Eye, The Light of Meaning, 10 Tukohama tattoos, Impale gloves (25% chance to Impale), Echoes now with the 90% multiplier, Enlighten with Pride. Unwavering Stance dropped.","“Mageblood transition” (guide); the author’s week-1 Mageblood “for 240 divines” (3.29 price)"],
 [a(POB,"Week 3 – Level 100 MinMax"),"100","A 270% physical Vaal Axe (Blood Butcher), Progenesis flask, Death Rush with +1 maximum Endurance Charge, Close Combat replaces Fortify, Impale Mastery, 13 tattoos, Watcher’s Eye with 25% Impale chance.","“Level 100 / min-maxed” (guide)"],
 [a(POB,"God Tier"),"—","Final variant: a 316% physical Vaal Axe (Sol Gnash) with culling against bleeding enemies, The Writhing Jar, a large cluster with Feed the Fury, Glorious Vanity seed 1135 (“cannot be Maimed”), <strong>Concentrated Effect for Ubers, Pulverise for mapping</strong> (guide).","“Mageblood + ~200 div if you want to absolutely min/max it… GG 1300+ pDPS axe” (guide)"],
]
stages={"id":"stages","title":"Progression stages","html":f\'\'\'
<p>{T329} These are the guide’s five PoB sets in order; contents come from the PoB, and the “Char level” is the level saved in each tree set. <strong>The guide gives no chaos or divine prices for any stage except its start and end budgets and the week-1 Mageblood remark</strong>, and 3.29 prices won’t carry to a fresh league. The stored PoB stats are only for the God Tier set.</p>
{tbl(["Stage","Char level in PoB","What changes","Budget words, per the guide"],STAGES)}
<p>The post says it includes crafting guides for early-game armour and endgame “GG” axes, plus a Week-1 Mageblood farming video ({a("https://youtu.be/1gB0NgakUOs","YouTube")}). It adds that its God Tier update has “crafting video coming soon.” The PoB’s notes box is empty, so I couldn’t read any crafting guide; they’re presumably in the video or comments.</p>\'\'\'}

'''
region('changes={"id":"changes"','# ---------- vendor regex ----------',new_changes)
# vendor level-based text computed
p=p.replace("gems_src=gem_src_rows()\n","gems_src=gem_src_rows()\n",1)
open('es_data.py','w',encoding='utf8').write(p)
