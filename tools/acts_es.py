"""STALE as of 13 Nov 2026 afternoon — see builds/earthshatter-berserker.json. Do not regenerate over it without porting those edits."""
# -*- coding: utf-8 -*-
import json,re
from es_lib import *
PB=json.load(open('/workspace/poe-guide-330/builds/penance-brand-elementalist.json'))
PBACTS={x['n']:x for x in PB['leveling']['acts']}
PBSTEP={}
for x in PBACTS.values():
    for blk in x['blocks']:
        if blk['type']=='route':
            for s in blk['steps']: PBSTEP[s['id']]=s
OV={}   # id -> new text
def ov(i,t): OV[i]=t
# ---------- overrides of caster/Witch-specific lines ----------
ov('a1s2',"Hand in Enemy at the Gate to Tarkleigh — take <strong>Ground Slam</strong>. Buy <strong>Ruthless Support</strong> from Nessa (both are level 1 and on her list after this quest).")
ov('a1s5',"Hand in Breaking Some Eggs to Tarkleigh. Marauder’s reward list is Decoy Totem, Shield Charge, or Steelskin: take <strong>Shield Charge</strong> (Nessa doesn’t sell it). From Nessa buy <strong>Decoy Totem</strong>, <strong>Blood and Sand</strong>, and <strong>Frostblink</strong>. Hand in Mercy Mission to Nessa: take <strong>Chance to Bleed</strong> or <strong>Momentum</strong> as the reward and buy the other from her.")
ov('a1s8',"Hand in The Dweller of the Deep (Skill Book). Hand in The Caged Brute to Nessa (support rewards): take <strong>Faster Attacks</strong> (level 8; she also sells it). Lifetap, Added Fire Damage and Melee Splash are on the same list; this build’s early links don’t need them.")
ov('a1s11',"Hand in The Caged Brute to Tarkleigh. Take <strong>Leap Slam</strong> (level 10) and buy <strong>Intimidating Cry</strong> and <strong>Enduring Cry</strong> (also level 10) from Nessa.")
ov('a1s13',"Waypoint to town. Hand in The Marooned Mariner (Skill Book). Hand in The Siren’s Cadence to Nessa: take <strong>Sunder</strong> (level 12). <strong>Earthshatter</strong> (level 12) is on her list after this quest too. Sunder replaces Ground Slam at level 12. Levelling Earthshatter in a spare socket or the weapon swap is Maxroll’s tip for its Scion version, not the Reddit guide’s.")
ov('a2s4',"Hand in Intruders in Black. Take <strong>Herald of Ash</strong> as the quest reward (level 16). From Yeena buy <strong>Blood Rage</strong> (level 16). <strong>Seismic Cry</strong> (16), Herald of Purity (16) and Flesh and Stone (16) are on the same list for later groups.")
ov('a2s9',"Hand in Sharp and Cruel to Silk. Take <strong>Melee Physical Damage</strong> (level 18): it replaces Chance to Bleed in the Sunder link. Close Combat and Cruelty (both level 18) are on the same list and on Yeena’s vendor list. ImExile’s Normal Lab link uses both.")
ov('a3s3',"Talk to Clarissa, take the Sewer Keys. Hand in Lost in Love to Maramoa: Marauder’s rewards (level 24) include Infernal Cry, Vulnerability and Pride. Take <strong>Infernal Cry</strong> (in every PoB set) and buy <strong>Autoexertion</strong>, <strong>Rallying Cry</strong>, and <strong>Battlemage’s Cry</strong> from Clarissa when you reach level 24.")
ov('a3s8',"Solaris Temple Level 1 (north-east) → Level 2. Waypoint Battlefront → The Docks (north-west): take the Thaumetic Sulphite. Logout. (The route’s <em>Added Fire Damage to Spells</em> sceptre recipe in the Dialla room is a caster craft; skip it.)")
ov('a3s12',"Hand in Piety’s Pets (Skill Book). Hand in Sever the Right Hand (no gem from this reward is on this build’s list).")
ov('a3o1',"Strongly recommended for this build: Library (north-west of Imperial Gardens): Loose Candle in a narrow corridor → Archives: find 4 Golden Pages. Hand in A Fixture of Fate to Siosa. Marauder’s rewards include <strong>Fortify</strong>, <strong>Pulverise</strong>, <strong>Impale</strong> and <strong>Urgent Orders</strong> (all level 31), and her vendor sells almost every gem, including Lifetap, Concentrated Effect, Close Combat and Cruelty. Since 3.30, level 28–33 gems cost an Orb of Alteration each (see Changes).")
ov('a4s2',"Break Deshret’s Seal. Hand in Breaking the Seal to Oyun. Marauder’s rewards include <strong>Berserk</strong> (level 34), which the Reddit PoB’s Week 1 set uses. Summon Flame Golem is also on the list; only the Day-1 set has one, at gem level 11.")
ov('a4s4',"Waypoint Sarn Encampment → Aspirants’ Plaza (take waypoint). Run Normal Lab. Take your first two Berserker points; start toward <strong>Crave the Slaughter</strong> (it is in every PoB set). Grab the Lab crafting recipe.")
ov('a4s5',"Back in Highgate: Petarus and Vanja now sell Berserk (level 34). Skip it until you have a spare socket; it’s only in the Reddit PoB’s Week 1 set.")
ov('a4s11',"Hand in The Eternal Nightmare (Dialla). Overexertion, Brutality, Fist of War, Multistrike, Increased Area of Effect and Cast when Damage Taken (each level 38) are now on Petarus and Vanja’s vendor list. Buy them now or in Act 6. <strong>The 3.30 gem-price lines cover only level 28–37 gems, so the price of level-38 gems is unconfirmed.</strong> The Ascent: activate The Resonator, use the Oriath Portal.")
ov('a6s1',"Lioneye’s Watch → Twilight Strand: kill everything. Logout. Hand in Fallen from Grace (Skill Book). Lilly Roth sells every gem. Buy what you skipped: Fortify and Pulverise (31), Overexertion, Brutality, Fist of War and Cast when Damage Taken (38), Concentrated Effect (18), Lifetap (8), Urgent Orders (31), Pride (24), Rallying Cry (24).")
ov('a6s11',"Kill Tsoagoth, the Brine King. Logout. Select Pantheons. The Reddit PoB’s Day-1 set uses Soul of the Brine King (major) and Soul of Tukohama (minor; you killed Tukohama in this act). Weeks 1–3 and God Tier swap the major god to Soul of Lunaris (Act 8).")
ov('a7s12',"Waypoint Aspirants’ Plaza. Run Cruel Lab. Take your next two Berserker points. Grab the Lab crafting recipe.")
ov('a8s8',"Waypoint Lunaris Concourse → Harbour Bridge (south-east) → Sky Shrine: activate the Statue of the Sisters. Kill Lunaris and Solaris. Then swap your major god to <strong>Soul of Lunaris</strong> (Reddit PoB Week 1 onward).")
ov('a10s5',"Waypoint Aspirants’ Plaza. Run Merciless Lab. Take your last two points for the 6-point Day-1 setup: <strong>Crave the Slaughter, Rite of Ruin, War Bringer</strong> plus the minor nodes (2× Rage on Hit, Warcry Speed). Grab the Lab crafting recipe. Which nodes you take at which lab isn’t specified by the guide.")
ov('a10s6',"Level Earthshatter in the weapon swap before Kitava. It has been on Nessa’s list since The Siren’s Cadence (level 12).")
ov('a10s11',"Hand in An End to Hunger (Skill Book). Type /passives to see how many quest passives you have; the number depends on your bandit choice.")
ov('a2s12',"Waypoint Western Forest (search opposite the encampment entrance): help Alira (ImExile’s early pick; torch touching the road, follow the trail), take The Apex.")
ov('a3s10',"Waypoint The Sewers: burn the Undying Blockage → Ebony Barracks (take waypoint). Kill General Gravicius (north-west).")
# extra
NEW={'a10s13':{"id":"a10s13","n":13,"text":"After Kitava: swap the main skill to <strong>Earthshatter</strong> (setup below). Maxroll’s Earthshatter guide (updated 11 Nov 2026, Scion version) says to wait for 20% gem quality before mapping; the Reddit Day-1 PoB runs Earthshatter at level 17 with 4% quality, so this is a conflict between sources. 20% is the safer target."}}
def S(i):
    s=dict(PBSTEP[i]); 
    if i in OV: s['text']=OV[i]
    return s
def R(first,last):
    ids=[]; 
    pre=first[:first.index('s')+1] if 's' in first else ''
    # collect from PB blocks in order
    for x in PBACTS.values():
        for blk in x['blocks']:
            if blk['type']=='route':
                for s in blk['steps']:
                    ids.append(s['id'])
    i0=ids.index(first); i1=ids.index(last)
    return {"type":"route","steps":[S(i) for i in ids[i0:i1+1]]}
def routeblock(first,last,extra=None):
    blk=R(first,last)
    if extra: blk['steps'].extend(extra)
    return blk

RG="r"
# ------------ setup cards ------------
s1=setup("after Enemy at the Gate",[
 card("Main links (your best-linked item)","1–2 sockets",[g("Ground Slam",True),g("Ruthless",True)])],
 "ImExile’s 1–20 tab: Ground Slam – Ruthless – Chance to Bleed – Momentum. The Reddit guide’s only leveling line is “Ground Slam until level 12, then Sunder.”")
s2=setup("after Breaking Some Eggs and Mercy Mission",[
 card("Main links (your best-linked item)","3–4 link",[g("Ground Slam"),g("Ruthless"),g("Chance to Bleed",True),g("Momentum",True)]),
 card("Shield (weapon swap)","2-link",[g("Shield Charge",True),g("Momentum")]),
 card("Frostblink (any socket)","1 socket",[g("Frostblink",True)]),
 card("Any sockets","Unlinked",[g("Decoy Totem",True),g("Blood and Sand",True)],True)],
 "ImExile: “MELEE NEEDS A LOT OF SOCKETS: 3 sockets in most slots.” You want 3 red or 2 red and 1 green. Momentum needs a green socket. Frostblink needs Versatility on the tree to equip (or just walk); Blood and Sand stays on in Blood Stance. Shield Charge on a shield in the weapon swap is optional until Leap Slam. All of this is ImExile’s 3.29 text; the Reddit guide doesn’t cover it.")
s3=setup("before Brutus",[
 card("Main links (your best-linked item)","3–4 link",[g("Ground Slam"),g("Ruthless"),g("Chance to Bleed"),g("Momentum")]),
 card("Leap Slam (any 2-link)","2-link",[g("Leap Slam",True),g("Faster Attacks",True)]),
 card("Any sockets","Unlinked",[g("Decoy Totem"),g("Blood and Sand"),g("Frostblink")],True)],
 "Faster Attacks comes from The Caged Brute (Nessa) before Brutus; Leap Slam comes after Brutus from Tarkleigh (next step).")
s4=setup("after The Caged Brute (Tarkleigh)",[
 card("Leap Slam (any 2-link)","2-link",[g("Leap Slam",True),g("Faster Attacks")]),
 card("Warcry","1 socket",[g("Intimidating Cry",True)]),
 card("Spare","Unlinked",[g("Enduring Cry",True)],True)],
 "ImExile: use Intimidating Cry as a burst button on bosses and very tanky rares. Maxroll (Scion Earthshatter guide): Intimidating Cry makes your next two Sunders deal double damage; don’t Leap Slam between them because it uses an exert, until you have the Warcry Mastery “Warcries do not Exert Travel Skills.”")
s5=setup("level 12: Sunder replaces Ground Slam",[
 card("Main links (your best-linked item)","3–4 link",[g("Sunder",True),g("Ruthless"),g("Chance to Bleed"),g("Momentum")]),
 card("Leap Slam","2-link",[g("Leap Slam"),g("Faster Attacks")]),
 card("Weapon swap","1+ sockets",[g("Earthshatter",True)],True)],
 "Reddit guide: “Sunder will absolutely demolish the campaign.” Earthshatter sits in the weapon swap to level, which is Maxroll’s tip for its Scion version.")
s6=setup("after Intruders in Black and Sharp and Cruel",[
 card("Main links (your best-linked item)","4–6 link",[g("Sunder"),g("Ruthless"),g("Melee Physical Damage",True),g("Cruelty",True),g("Close Combat",True)]),
 card("Aura / buff","1–2 sockets",[g("Herald of Ash",True),g("Blood Rage",True)]),
 card("Warcries","3-link",[g("Seismic Cry",True),g("Intimidating Cry")]),
 card("Leap Slam","2–3 link",[g("Leap Slam"),g("Faster Attacks"),g("Momentum")])],
 "ImExile’s Normal Lab tab lists Ruthless – Sunder – Melee Physical Damage – Cruelty – Close Combat – Fist of War (six gems) as the main group, so use as many as your best item links. Fist of War can’t be bought before Act 4 (level 38). Herald of Ash is an aura; Press Blood Rage at the start of each map (ImExile).")
s7=setup("after Lost in Love (Act 3)",[
 card("Main links (your best-linked item)","4–6 link",[g("Sunder"),g("Ruthless"),g("Melee Physical Damage"),g("Cruelty"),g("Close Combat")]),
 card("Warcries (auto-exert)","3-link",[g("Autoexertion",True),g("Intimidating Cry"),g("Seismic Cry")]),
 card("Spare","Unlinked",[g("Infernal Cry",True),g("Rallying Cry",True)],True)],
 "The Autoexertion – Intimidating Cry – Seismic Cry group is ImExile’s Normal Lab and Cruel Lab tabs. Infernal Cry and Rallying Cry are in every Reddit PoB set; there’s no leveling advice for when to start them.")
s8=setup("after Normal Lab (Act 4) and The Eternal Nightmare",[
 card("Main links (your best-linked item)","5–6 link",[g("Sunder"),g("Ruthless"),g("Melee Physical Damage"),g("Fist of War",True),g("Close Combat")]),
 card("Defence","2-link",[g("Molten Shell"),g("Cast when Damage Taken",True)]),
 card("Warcries","3-link",[g("Autoexertion"),g("Intimidating Cry"),g("Seismic Cry")]),
 card("Leap Slam","3-link",[g("Leap Slam"),g("Faster Attacks"),g("Momentum")])],
 "ImExile’s Cruel Lab tab: Ruthless – Sunder – Melee Physical Damage – Fist of War; Molten Shell – Cast when Damage Taken; warcry group; Leap Slam – Faster Attacks – Momentum; Blood Rage; Herald of Ash with Blood and Sand. Gem levels: set Molten Shell low and Cast when Damage Taken low (Maxroll: levels 7 and 1).")
s9=setup("Act 6 (Lilly Roth)",[
 card("Buy now","Vendor",[g("Fortify",True),g("Pulverise",True),g("Overexertion",True),g("Brutality",True),g("Lifetap",True),g("Concentrated Effect",True)],True),
 card("Buy now","Vendor",[g("Rallying Cry"),g("Pride",True),g("Urgent Orders",True),g("Cast when Damage Taken")],True)],
 "These are the supports and warcries the Reddit PoB’s Day-1 to God-Tier sets use. Lilly Roth sells them all from the Fallen from Grace hand-in. Nothing here is a leveling recommendation from the guide.")
s10=setup("Earthshatter swap (end of Act 10)",[
 card("Main links — Reddit Day-1 PoB, body armour","5-link",[g("Earthshatter",True),g("Fortify"),g("Overexertion"),g("Fist of War"),g("Pulverise")]),
 card("Warcries — Day-1 PoB, gloves","4-link",[g("Intimidating Cry"),g("Seismic Cry"),g("Infernal Cry"),g("Autoexertion")]),
 card("Boots — Day-1 PoB","4-link",[g("Rallying Cry"),g("Enduring Cry"),g("Lifetap")]),
 card("Helmet — Day-1 PoB","4-link",[g("Leap Slam"),g("Faster Attacks"),g("Frostblink"),g("Lifetap")]),
 card("Weapon (swap) — Day-1 PoB","4-link",[g("Blood Rage"),g("Vulnerability"),g("Battlemage's Cry",label="Battlemage’s Cry"),g("Lifetap")]),
 card("Spare","1 socket",[g("Herald of Purity")],True)],
 "Slot names are the PoB’s. The Day-1 set runs Earthshatter at gem level 17 with 4% quality; Maxroll wants 20%. The Reddit guide doesn’t say when to swap from Sunder. Maxroll (Scion version) says to swap on killing Kitava in Act 10. This page follows that.")

# ------------ checkpoints ------------
AXES="Two-handed axe bases in ImExile’s order: Stone Axe &gt; Jade Chopper &gt; Woodsplitter &gt; Poleaxe &gt; Double Axe (use until about 33 if the mods are decent) &gt; Gilded Axe &gt; Shadow Axe &gt; Jasper Chopper &gt; Headsman Axe &gt; Labrys. A mace is okay until about level 20."
cp3=cp("cp-act3","Act 3",[
 ("Weapon","A two-handed axe with flat physical, % physical and attack speed (ImExile; flat elemental is fine but physical is better). "+AXES),
 ("Links","A 3-link for Sunder – Ruthless – Melee Physical Damage, red-red-red or red-red-green with Momentum. A 4-link is a bonus. ImExile’s rule: 3 sockets in most slots, because melee swaps weapons often."),
 ("Boots","Any movement speed (10% is enough)."),
 ("Other slots","Life and resists. ImExile: Jade Amulet for dexterity, Leather Belt for life."),
 ("Vendor-check","Paste the leveling string or the red-link strings below. Look for movement-speed boots, 3-links, and a better axe base.")],
 "If you have a 3-link for Sunder, MS boots, and you’re not dying to resists, leave town.",
 [("c3-link","3-link on the main skill"),("c3-boots","Movement-speed boots on"),("c3-res","Resists good enough (not dying)"),("c3-leave","Left town")])
cp5=cp("cp-act5","Act 5",[
 ("Weapon","Upgrade the axe if your weapon is two or more bases behind. ImExile’s whetstone trick: sell a white or blue axe to a vendor with 1 Blacksmith’s Whetstone and 1 magic or rare Rustic Sash (rare gives more %). It guarantees %physical, and it’s “good enough to do the campaign” if you keep upgrading. Whetstones are scarcer now, so use drops, vendor axes, alchemy or essences if you have none."),
 ("Links","A 4-link (Sunder – Ruthless – Melee Physical Damage – Cruelty or Close Combat). Fist of War joins once bought."),
 ("Defence","Life on every piece and your elemental resists. Fortify and a Molten Shell – Cast when Damage Taken pair are in ImExile’s Cruel Lab tab."),
 ("Penalty","The −30% to all resistances applies when you complete this act, not during the Kitava fight. Recap afterwards.")],
 "Go into Kitava with resists capped and a 4-link if you can; don’t grind for a perfect item.",
 [("c5-weapon","Axe upgraded or a decent base"),("c5-link","4-link on the main skill"),("c5-res","Resists capped before Kitava"),("c5-leave","Left town")])
cp8=cp("cp-act8","Act 8",[
 ("Weapon","The best axe you’ve found or bought. ImExile: “Once you get to maps, gamble an axe on Faustus.” Until then upgrade bases (Jasper Chopper and Headsman Axe come late in his list)."),
 ("Links","A 5-link with the Act 6 supports (Fortify, Pulverise, Overexertion, Fist of War). The Reddit PoB’s Day-1 body armour is Earthshatter – Fortify – Overexertion – Fist of War – Pulverise; use any 5-link until then."),
 ("Resists","The Act 5 −30% is already on. Stay at or near 75% elemental. Chaos matters later; the Day-1 PoB has +19% on body armour and +19% on one ring."),
 ("Pantheon","Soul of Lunaris after Lunaris and Solaris die (Reddit PoB Week 1 onward).")],
 "If your resists are close to 75% and you have a 4–5 link, keep moving.",
 [("c8-link","4- or 5-link on the main skill"),("c8-res","Elemental resists at or near 75%"),("c8-pan","Pantheon set"),("c8-leave","Left town")])
cp10=cp("cp-act10","Act 10",[
 ("Links","A 5-link for the Earthshatter swap: Earthshatter – Fortify – Overexertion – Fist of War – Pulverise (Day-1 PoB, body armour). A 4-link is workable."),
 ("Warcries","Intimidating, Seismic, Infernal and Autoexertion in a linked 4 (Day-1 PoB gloves), plus Rallying Cry and Enduring Cry. In the Reddit PoB, Autoexertion makes the others auto-exert; Measured Fury and War Bringer from the tree and ascendancy raise the exerted attacks."),
 ("Quality","Earthshatter at 20% before mapping (Maxroll); the Day-1 PoB has 4%."),
 ("Resists","During Kitava you still have only the Act 5 −30%. Be at or near 75% before the fight. The second −30% applies after Act 10, for −60% total."),
 ("Mana","ImExile’s PoB notes: use an Enduring mana flask until you have a mana-leech jewel and an Elreon craft, “REQUIRED as soon as you start maps” or run one less auto-warcry.")],
 "If the Earthshatter link works, your resists are near 75% and you have the Enduring mana flask, you can map.",
 [("c10-link","Earthshatter link set"),("c10-wc","Warcry group linked"),("c10-q","Earthshatter quality at or near 20%"),("c10-res","Resists near 75% (before the −60%)"),("c10-flask","Enduring mana flask ready")])
cpm=cp("cp-maps","Early maps",[
 ("Day-1 PoB gear (level 75)","Karui Chopper with physical and lightning damage; Lordly Plate body armour with no life modifiers (the Life Mastery gives 15% more max life then); Steelscale Gauntlets; Lacquered Helmet with +120 life; Hydrascale Boots with 30% movement speed; Two-Stone and Amethyst rings; a Rustic Sash belt with 20% global physical damage; Turquoise amulet. These are rares, not uniques."),
 ("Flasks (Day-1 PoB)","Divine Life (bleed and corrupted-blood immunity), Granite “Hare”, Silver “Abalone” (armour), Quicksilver, and an Enduring Divine Mana flask. Mana is a known early-map problem (ImExile)."),
 ("Resists","The −60% total penalty is now on. Cap 75% elemental. Chaos matters: the Day-1 PoB has +19% on body armour and +19% on one Amethyst Ring."),
 ("Skills","Earthshatter at 20% quality, the four-warcry group, Rallying and Enduring Cry, Blood Rage at map start (ImExile), Leap Slam to move."),
 ("Tree","Resolute Technique and Unwavering Stance are the Day-1 PoB’s keystones. Unwavering Stance drops out at Week 2 (see Tree).")],
 "When Earthshatter, the warcries and the Enduring flask all work and you’re capped, start low-tier maps.",
 [("cm-link","Earthshatter and warcries linked"),("cm-res","Elemental resists capped (75%)"),("cm-mana","Mana flask working"),("cm-regex","Map regex saved")])

# ------------ acts assembly ------------
def A(n,title,meta,intro,blocks): return act(n,title,meta,intro,blocks)
A1=A(1,"Lioneye’s Watch","Ground Slam · Sunder at 12 · Leap Slam",
 "Marauder start. Use the leveling vendor string below. Weapon: two-handed axe if you can (mace is fine until about level 20). Check your item filter for axes and sockets; the Reddit guide gives no filter.",
 [routeblock('a1s1','a1s2'),s1,routeblock('a1s3','a1s5'),s2,routeblock('a1s6','a1s8'),s3,routeblock('a1s9','a1s11'),s4,routeblock('a1s12','a1s14')])
A1['blocks'].append(s5)
A2=A(2,"The Forest Encampment","Herald of Ash · Blood Rage · Melee Physical",
 "Sunder is the main skill. Herald of Ash and Blood Rage arrive at level 16, Melee Physical Damage after the Weaver. <strong>Bandit:</strong> the route below kills Kraityn and Oak, then helps Alira (ImExile: “help Alira early then respec lategame”). The Reddit PoB’s header says bandit “None” and four sets save the config value “Eramir”, which I couldn’t map to a bandit choice; the guide text doesn’t say which to take.",
 [routeblock('a2s1','a2s4'),routeblock('a2s5','a2s9'),s6,routeblock('a2s10','a2s16')])
A3=A(3,"The Sarn Encampment","Autoexertion · optional Siosa · gear checkpoint",
 "Pick up the warcry gems at level 24. The Library is optional on the base route but gives Fortify, Pulverise and Urgent Orders; Lilly Roth sells them in Act 6 anyway.",
 [routeblock('a3s1','a3s3'),s7,cp3,routeblock('a3s4','a3s12'),routeblock('a3s13','a3s14',[ ]) ])
# put optional Library step with the right group: a3o1 is inside PB route a3s13..a3s14 range in ids order
A4=A(4,"Highgate","Normal Lab · Berserk · level-38 supports",
 "Exile Leveling runs Normal Lab after Crystal Veins. The guide gives no level for it.",
 [routeblock('a4s1','a4s5'),routeblock('a4s6','a4s11')])
A4['blocks'].append(s8)
A5=A(5,"Overseer’s Tower","Gear checkpoint · −30% after the act",
 "No story resist penalty during the Kitava fight. The −30% to all resistances (including chaos) applies when you complete Act 5. Recap after the act.",
 [cp5,routeblock('a5s1','a5s11')])
A6=A(6,"Lioneye’s Watch","Lilly Roth gems · Brine King pantheon",
 "Buy whatever you skipped from Lilly Roth. The Reddit PoB’s supports and warcries are all on her list.",
 [routeblock('a6s1','a6s1'),s9,routeblock('a6s2','a6s11')])
A7=A(7,"The Bridge Encampment","Cruel Lab",
 "Exile Leveling runs Cruel Lab after the Vaal City hand-ins, before the Temple of Decay. The guide gives no level. If Izaro is still punishing, wait.",
 [routeblock('a7s1','a7s14')])
A8=A(8,"The Sarn Encampment","Gear checkpoint · sisters, then Yugul",
 "The Act 5 −30% resist penalty is already on the sheet. Stay at or near 75%.",
 [cp8,routeblock('a8s1','a8s11')])
A9=A(9,"Highgate","Shakari, Garukhan, Trinity",
 "No gem changes in the sources for this act.",
 [routeblock('a9s1','a9s9')])
A10=A(10,"Oriath Docks","Merciless Lab · Earthshatter swap · Kitava",
 "Run Merciless Lab before the Canals and Kitava. During the Kitava fight you still have only the Act 5 −30%. After you complete Act 10, a second −30% applies (−60% total). Recap before maps.",
 [cp10,routeblock('a10s1','a10s6'),routeblock('a10s7','a10s12',[NEW['a10s13']]),s10,cpm])
ACTS=[A1,A2,A3,A4,A5,A6,A7,A8,A9,A10]
