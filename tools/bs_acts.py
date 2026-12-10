# -*- coding: utf-8 -*-
# Boneshatter Juggernaut act-by-act plan. Starts from the Earthshatter page's act route (same Marauder campaign,
# Exile Leveling zone order) and rewrites every build-specific line from Zizaran's PoB (pobb.in/qRFk_VlQJyRx).
import json,re
from es_lib import *
import copy as _c; copy=_c
ES=json.load(open('/workspace/poe-guide-330/builds/earthshatter-berserker.json'))
ACTS=copy.deepcopy(ES['leveling']['acts'])
BYN={x['n']:x for x in ACTS}
ZPOB="https://pobb.in/qRFk_VlQJyRx"
def find_step(act,sid):
    for b in BYN[act]['blocks']:
        if b['type']=='route':
            for s in b['steps']:
                if s['id']==sid: return s
    raise KeyError(sid)
def settext(act,sid,t): find_step(act,sid)['text']=t
def delstep(act,sid):
    for b in BYN[act]['blocks']:
        if b['type']=='route':
            b['steps']=[s for s in b['steps'] if s['id']!=sid]
def setblock(act,idx,blk): BYN[act]['blocks'][idx]=blk
def blocks_of(act,typ): return [(i,b) for i,b in enumerate(BYN[act]['blocks']) if b['type']==typ]
def tweak_setup(act,kicker_prefix,new):
    for i,b in blocks_of(act,'setup'):
        if b['kicker'].startswith(kicker_prefix):
            BYN[act]['blocks'][i]=new; return
    raise KeyError((act,kicker_prefix))
def tweak_cp(act,new):
    for i,b in blocks_of(act,'checkpoint'):
        BYN[act]['blocks'][i]=new; return
    raise KeyError(act)
def loadout(act,html,pos=0):
    BYN[act]['blocks'].insert(pos,{"type":"html","html":'<div class="callout info"><p class="lead">PoB loadout to follow</p><p>'+html+'</p></div>'})

# ---------------- ACT 1
a=BYN[1]; a['meta']="Ground Slam · Sunder at 12 · Leap Slam"
a['intro']="Marauder start. Use the leveling vendor strings below. Weapon: a two-handed axe if you can; a mace is fine for a while. Zizaran’s PoB leveling loadouts (Level 1–4, Level 4–12, Level 12–16) are the source for every link on this page. Check your item filter for axes and sockets."
loadout(1,'Ziz’s PoB loadouts <strong>“Level 1 - 4”</strong> (Ground Slam – Ruthless) and <strong>“Level 4 - 12”</strong> (Ground Slam, or Spectral Throw if you like it; Leap Slam at level 10). The first tree loadout is <strong>“Level 12”</strong> (15 nodes, see the Tree section).')
settext(1,'a1s2',"Hand in Enemy at the Gate to Tarkleigh — take <strong>Ground Slam</strong>. Buy <strong>Ruthless Support</strong> from Nessa (both are level 1 and on her list after this quest). Maxroll (written by Zizaran): “From level 1 to 4 you use Ground Slam, simply walk up the the monsters and slam.”")
tweak_setup(1,'after Enemy at the Gate',setup("after Enemy at the Gate (PoB “Level 1 - 4”)",[card("Main links (your best-linked item)","2 sockets",[g("Ground Slam"),g("Ruthless")])],"Ziz’s PoB “Level 1 - 4” set: Ground Slam – Ruthless. Ground Slam deals more damage to enemies up close (Maxroll)."))
settext(1,'a1s5',"Hand in Breaking Some Eggs to Tarkleigh. The Marauder reward list is Decoy Totem, Shield Charge or Steelskin. Ziz’s PoB uses <strong>Decoy Totem</strong> and <strong>Steelskin</strong> (and not Shield Charge), and Nessa sells both, so take either as the reward and buy the other. From Nessa also buy <strong>Blood and Sand</strong> and <strong>Frostblink</strong>. Hand in Mercy Mission to Nessa: take <strong>Chance to Bleed</strong> (or Momentum) and buy the other. <strong>Volley Support</strong> (level 4, green) is on Nessa’s list too if you want Spectral Throw.")
tweak_setup(1,'after Breaking Some Eggs',setup("level 4–12 (PoB “Level 4 - 12”)",[
 card("Main links — Ground Slam (our pick)","3-link",[g("Ground Slam"),g("Ruthless"),g("Chance to Bleed")]),
 card("Main links — Spectral Throw (Ziz’s “most efficient”)","3-link",[g("Spectral Throw"),g("Volley"),g("Chance to Bleed")]),
 card("Frostblink (any socket)","1 socket",[g("Frostblink")]),
 card("Utility","Unlinked",[g("Decoy Totem"),g("Steelskin"),g("Blood and Sand")],True)],
 "Maxroll: “The most efficient way to play is using Spectral Throw, try to keep enemies at just under the maximum range…”; “you’re completely free to keep using Ground Slam. This costs you a couple of minutes at most.” Ziz’s PoB labels Blood and Sand “(if Ground Slam)”, at gem level 6. Frostblink needs Dexterity or Intelligence on gear: “Don’t level much if no int on gear” (PoB)."))
settext(1,'a1s8',"Hand in The Dweller of the Deep (Skill Book). Hand in The Caged Brute to Nessa (support rewards): take <strong>Faster Attacks</strong> (level 8; she also sells it). Lifetap is on the same list and also on her vendor list.")
tweak_setup(1,'before Brutus',setup("before Brutus",[
 card("Main links","3-link",[g("Ground Slam"),g("Ruthless"),g("Chance to Bleed")]),
 card("Leap Slam (any 2-link)","2-link",[g("Leap Slam"),g("Faster Attacks")]),
 card("Utility","Unlinked",[g("Decoy Totem"),g("Steelskin"),g("Blood and Sand"),g("Frostblink")],True)],
 "Faster Attacks comes from The Caged Brute (Nessa) before Brutus; Leap Slam comes after Brutus from Tarkleigh (next step)."))
settext(1,'a1s11',"Hand in The Caged Brute to Tarkleigh. Take <strong>Leap Slam</strong> (level 10) and buy <strong>Intimidating Cry</strong> and <strong>Vitality</strong> (also level 10) from Nessa. Ziz’s PoB puts Leap Slam – Faster Attacks together “@ lvl 10”.")
tweak_setup(1,'after The Caged Brute',setup("after The Caged Brute (Tarkleigh)",[
 card("Leap Slam (any 2-link)","2-link",[g("Leap Slam"),g("Faster Attacks")]),
 card("Warcry","1 socket",[g("Intimidating Cry")]),
 card("Spare","Unlinked",[g("Vitality")],True)],
 "Maxroll: Intimidating Cry “doubles your single target damage for two attacks, use it whenever it’s off-cooldown during boss fights.” Ziz’s PoB first runs Intimidating Cry and Vitality in the Level 12–16 set."))
settext(1,'a1s13',"Waypoint to town. Hand in The Marooned Mariner (Skill Book). Hand in The Siren’s Cadence to Nessa: take <strong>Sunder</strong> (level 12). Sunder replaces Ground Slam or Spectral Throw at level 12. Maxroll: “From level 12 all the way through the campaign you use Sunder. A powerful slam with a lot of range.”")
tweak_setup(1,'level 12',setup("level 12: Sunder replaces Ground Slam (PoB “Level 12 - 16”)",[
 card("Main links (your best-linked item)","3-link",[g("Sunder"),g("Chance to Bleed"),g("Ruthless")]),
 card("Leap Slam","2-link",[g("Leap Slam"),g("Faster Attacks")]),
 card("Spare","Unlinked",[g("Frostblink"),g("Decoy Totem"),g("Blood and Sand"),g("Intimidating Cry"),g("Vitality")],True)],
 "PoB “Level 12 - 16”: Sunder – Chance to Bleed – Ruthless; Frostblink; Decoy Totem; Leap Slam – Faster Attacks; Blood and Sand; Intimidating Cry; Vitality. “Keep Blood and Sand in ‘blood’ stance, swapping stances is not worth it” (Maxroll)."))

# ---------------- ACT 2
a=BYN[2]; a['meta']="Herald of Ash · Blood Rage · Melee Physical Damage"
a['intro']="Sunder is the main skill. Herald of Ash and Blood Rage arrive at level 16, Melee Physical Damage after the Weaver. <strong>Bandit:</strong> Ziz’s PoB header says bandit “None” (PoB’s kill-all setting). Maxroll’s Pantheon and Bandits tab is client-rendered and isn’t in the page text I could read, so no bandit advice is confirmed. This route kills Kraityn and Oak and helps Alira (the Earthshatter page’s choice, from ImExile). Change it if you know better."
loadout(2,'Ziz’s PoB loadouts <strong>“Level 22”</strong> (26 nodes; Resolute Technique, Barbarism, Versatility) and the <strong>“Level 16 - 24”</strong> skill set. Maxroll: “Getting Resolute Technique early makes sure accuracy is never an issue.”')
settext(2,'a2s4',"Hand in Intruders in Black. Take <strong>Herald of Ash</strong> as the quest reward (level 16; Ziz’s PoB links it with Vitality). From Yeena buy <strong>Blood Rage</strong> (level 16). <strong>Seismic Cry</strong>, Ancestral Cry and Molten Shell (all 16) are on the same list for later.")
settext(2,'a2s9',"Hand in Sharp and Cruel to Silk. Take <strong>Melee Physical Damage</strong> (level 18). It joins Sunder – Chance to Bleed – Ruthless as the 4th link in Ziz’s “Level 24 - 38” set. <strong>Volatility</strong> and <strong>Endurance Charge on Melee Stun</strong> (both level 18) are on the same list and Yeena sells them; you need them for Boneshatter later.")
tweak_setup(2,'after Intruders',setup("level 16–24 (PoB “Level 16 - 24”)",[
 card("Main links","3–4 link",[g("Sunder"),g("Chance to Bleed"),g("Ruthless")]),
 card("Aura + buff","1–2 sockets each",[g("Herald of Ash"),g("Vitality")]),
 card("Blood Rage","1 socket",[g("Blood Rage")]),
 card("Warcry","1 socket",[g("Intimidating Cry")]),
 card("Leap Slam","2-link",[g("Leap Slam"),g("Faster Attacks")])],
 "PoB “Level 16 - 24”: Sunder – Chance to Bleed – Ruthless; Frostblink; Decoy Totem; Leap Slam – Faster Attacks; Blood and Sand; Intimidating Cry; Herald of Ash – Vitality; Blood Rage."))
settext(2,'a2s12',"Waypoint Western Forest (search opposite the encampment entrance): help Alira (torch touching the road, follow the trail), take The Apex.")

# ---------------- ACT 3
a=BYN[3]; a['meta']="Autoexertion · Boneshatter gem · gear checkpoint"
a['intro']="Level 24 gems: Autoexertion and Vulnerability. The regular <strong>Boneshatter</strong> gem (level 28) is on Clarissa’s list after Sever the Right Hand, and on Siosa’s list if you do the Library. Bring it into every Labyrinth from the Normal Lab on (see Act 4)."
loadout(3,'Ziz’s PoB loadouts <strong>“Level 32 - Normal Lab”</strong> (41 nodes, adds Juggernaut, Slaughter, Cleaving) and the skill set <strong>“Level 24 - 38”</strong>. The Normal Lab itself is in Act 4 on this route.')
settext(3,'a3s3',"Talk to Clarissa, take the Sewer Keys. Hand in Lost in Love to Maramoa: Marauder rewards (level 24) include <strong>Vulnerability</strong> (in Ziz’s PoB), Pride and Determination. Take <strong>Vulnerability</strong> and buy <strong>Autoexertion</strong> and <strong>Battlemage’s Cry</strong> from Clarissa at level 24. Pride and Determination are Maramoa rewards too: Ziz’s PoB runs Pride, and his notes say you “likely want to run Determination as well” if you swap to Boneshatter early, to offset the self-damage.")
tweak_setup(3,'after Lost in Love',setup("level 24–38 (PoB “Level 24 - 38”)",[
 card("Main links (your best-linked item)","4-link",[g("Sunder"),g("Chance to Bleed"),g("Melee Physical Damage"),g("Ruthless")]),
 card("Warcries (auto-exert)","2-link",[g("Intimidating Cry"),g("Autoexertion")]),
 card("Aura + buff","2-link",[g("Herald of Ash"),g("Vitality")]),
 card("Blood Rage / Vulnerability","1 socket each",[g("Blood Rage"),g("Vulnerability")]),
 card("Spare","Unlinked",[g("Frostblink"),g("Decoy Totem"),g("Blood and Sand")],True),
 card("Leap Slam","2-link",[g("Leap Slam"),g("Faster Attacks")])],
 "PoB “Level 24 - 38”. Maxroll: “At level 24 you get Autoexertion, this means you don’t have to press your warcry anymore.” “Use Frostblink right after using Leap Slam to considerably speed up movement.”"))
tweak_cp(3,cp("cp-act3","Act 3",[
 ("Weapon","A two-handed axe. Maxroll: “the Woodsplitter at level 13 is a real powerhouse for the level you get it at”; upgrade each time damage falls off. Vendor recipe (Maxroll): a Rare Rustic Sash + a Blacksmith’s Whetstone + a 2-handed axe of any rarity returns that axe base with 50–64% increased Physical Damage. Use useless low-level essences to make the Rare Rustic Sash."),
 ("Belt and rings","Two <strong>Iron Rings</strong> and a <strong>Rustic Sash</strong> as soon as possible: Maxroll says they raise your damage even at Normal rarity. From Act 3 look for decent Two-Stone Rings, since the Iron Ring bonus stops mattering."),
 ("Other slots","Life and resistances on every non-weapon item, but prioritise gem links. Crafting bench resists cost 1 Orb of Transmutation and work on Normal items (Maxroll). Jade or Lapis Amulet for the attributes you need."),
 ("Links","A 3-link for Sunder – Chance to Bleed – Ruthless (4th link Melee Physical Damage from level 18).")],
 "If you have a 3–4 link on the main skill, movement-speed boots, and you’re not dying to resists, leave town.",
 [("c3-link","3–4 link on the main skill"),("c3-gear","Iron Rings, Rustic Sash or better on"),("c3-res","Resists good enough (not dying)"),("c3-leave","Left town")]))
settext(3,'a3s12',"Hand in Piety’s Pets (Skill Book). Hand in <strong>Sever the Right Hand</strong> to Clarissa’s list: the regular <strong>Boneshatter</strong> gem (level 28) is now on her vendor list. Since 3.30, level 28–33 gems sell for an Orb of Alteration (see Changes).")
settext(3,'a3o1',"Optional Library (north-west of Imperial Gardens): Loose Candle in a narrow corridor → Archives: find 4 Golden Pages. Hand in A Fixture of Fate to Siosa. Her rewards (level 31) include <strong>More Duration</strong>, Pulverise, Fortify, and her vendor sells almost every gem, including Boneshatter (28), Forbidden Rite (16), Volatility (18), Lifetap and Endurance Charge on Melee Stun. Lilly Roth sells the same in Act 6, so this is optional. Since 3.30, level 28–33 gems cost an Orb of Alteration each.")

# ---------------- ACT 4
a=BYN[4]; a['meta']="Normal Lab · Unstoppable · level-38 supports"
a['intro']="Run the Normal Lab after Crystal Veins. Zizaran’s PoB labels this tree <strong>“Level 32 - Normal Lab”</strong> (character level 32), but the route here runs it later in Act 4; do it when Izaro feels easy. Bring the regular Boneshatter gem to the Divine Font (see below)."
loadout(4,'Ziz’s PoB loadout <strong>“Level 44”</strong> (56 nodes; Bloodless, Steadfast with the “Melee hits Fortify” mastery, Wrecking Ball) and the skill set <strong>“Level 38 - Maps”</strong>. Maxroll: Steadfast with that mastery “means you don’t need to use Fortify Support, allowing for a higher damage support gem.”',0)
settext(4,'a4s2',"Break Deshret’s Seal. Hand in Breaking the Seal to Oyun. No gem from this reward is in Ziz’s PoB.")
settext(4,'a4s4',"Waypoint Sarn Encampment → Aspirants’ Plaza (take waypoint). Run Normal Lab. Take <strong>Unstoppable</strong> (Ziz’s first notable: 10% increased Movement Speed, cannot be Stunned, Action Speed and Movement Speed can’t be modified below base, i.e. no slows) and the “Armour, Movement Speed” minor. <strong>Divine Font:</strong> after Izaro the Divine Font is the only way to get a transfigured gem (PoE Wiki). Offer your Boneshatter (level and quality carry over, so quality it first) and it always offers a transform into 3 random red transfigured gems; sometimes it instead offers the gem’s own transfigured form directly. Normal Lab = 1 craft, 2 options; Cruel = 1 craft, 3 options; Merciless = 1 craft, 4 options; Eternal = 2 crafts. So Complex Trauma is a lottery you may not win by Act 10; the fallback is to buy it. I haven’t verified that this is unchanged in 3.30 or what it costs. Grab the Lab crafting recipe.")
delstep(4,'a4s5')
settext(4,'a4s11',"Hand in The Eternal Nightmare (Dialla). <strong>Fist of War</strong>, <strong>Brutality</strong> and <strong>Cast when Damage Taken</strong> (each level 38) are now on Petarus and Vanja’s vendor list. Buy Fist of War now (it’s in Ziz’s “Level 38 - Maps” set) and the others by Act 6. <strong>The 3.30 gem-price change covers only level 28–33 gems; I found no price for level-38 gems.</strong> The Ascent: activate The Resonator, use the Oriath Portal.")
tweak_setup(4,'after Normal Lab',setup("level 38 – maps (PoB “Level 38 - Maps”)",[
 card("Main links (your best-linked item)","4–5 link",[g("Sunder"),g("Fist of War"),g("Melee Physical Damage"),g("Endurance Charge on Melee Stun")]),
 card("Warcries (auto-exert)","3-link",[g("Intimidating Cry"),g("Autoexertion"),g("Seismic Cry")]),
 card("Aura / buffs","1 socket each",[g("Herald of Ash"),g("Blood Rage"),g("Vulnerability")]),
 card("Leap Slam","2-link",[g("Leap Slam"),g("Faster Attacks")]),
 card("Spare","Unlinked",[g("Frostblink"),g("Decoy Totem"),g("Blood and Sand")],True)],
 "PoB “Level 38 - Maps”: Sunder – Fist of War – Melee Physical Damage – Endurance Charge on Melee Stun; Intimidating Cry – Autoexertion – Seismic Cry. Endurance Charge on Melee Stun is level 18 (Yeena, Act 2) and stays in the Boneshatter link later."))

# ---------------- ACT 5
a=BYN[5]; a['meta']="Gear checkpoint · −30% after the act"
tweak_cp(5,cp("cp-act5","Act 5",[
 ("Weapon","Upgrade the axe if it’s two or more bases behind. The Rustic Sash + Blacksmith’s Whetstone vendor recipe works at any level (Maxroll)."),
 ("Links","A 4-link: Sunder – Fist of War (or Chance to Bleed) – Melee Physical Damage – Ruthless."),
 ("Defence","Life on every piece and capped resistances. Resolute Technique (arrives in the Level 22 loadout) and Steadfast with the Melee-hits-Fortify mastery (Level 44 loadout) are the guide’s two campaign picks; Maxroll says Steadfast replaces Fortify Support."),
 ("Penalty","The −30% to all resistances applies when you complete this act, not during the Kitava fight. Recap afterwards.")],
 "Go into Kitava with resists capped and a 4-link if you can; don’t grind for a perfect item.",
 [("c5-weapon","Axe upgraded or a decent base"),("c5-link","4-link on the main skill"),("c5-res","Resists capped before Kitava"),("c5-leave","Left town")]))

# ---------------- ACT 6
a=BYN[6]; a['meta']="Lilly Roth gems · Boneshatter kit"
a['intro']="Buy what you skipped from Lilly Roth. Everything in Ziz’s PoB is on her list: Boneshatter, Volatility, Brutality, Endurance Charge on Melee Stun, Lifetap, More Duration, Cast when Damage Taken, Forbidden Rite, Battlemage’s Cry, Ancestral Cry, Pride, Determination."
loadout(6,'Ziz’s PoB loadouts <strong>“Level 54 - Cruel Lab”</strong> (72 nodes; adds Unflinching) and <strong>“Level 60”</strong> (84 nodes). The Cruel Lab is in Act 7 on this route.')
settext(6,'a6s1',"Lioneye’s Watch → Twilight Strand: kill everything. Logout. Hand in Fallen from Grace (Skill Book). Lilly Roth sells every gem. Buy what you skipped: <strong>Boneshatter</strong> (28), Volatility (18), Endurance Charge on Melee Stun (18), Brutality and Cast when Damage Taken (38), Lifetap (8), More Duration (31), <strong>Forbidden Rite</strong> (16), Battlemage’s Cry, Pride and Determination (24), Ancestral Cry (16).")
tweak_setup(6,'Act 6',setup("Act 6 (Lilly Roth) — the Boneshatter kit",[
 card("Buy now (main 6-link)","Vendor",[g("Boneshatter"),g("Volatility"),g("Brutality"),g("Endurance Charge on Melee Stun")]),
 card("Buy now (helmet group)","Vendor",[g("Cast when Damage Taken"),g("More Duration"),g("Lifetap")]),
 card("Buy now (utility)","Vendor",[g("Forbidden Rite"),g("Battlemage's Cry"),g("Ancestral Cry"),g("Pride"),g("Determination")])],
 "These are the gems Ziz’s PoB uses from Early Game {1} to Endgame. Vaal Molten Shell (the helmet group’s other gem) isn’t on any vendor list: it’s a Vaal gem from drops or a Vaal Orb outcome, so skip it until you have one. The PoB has Cast when Damage Taken at level 1 and Vaal Molten Shell at level 7."))
settext(6,'a6s11',"Kill Tsoagoth, the Brine King. Logout. Select Pantheons. Ziz’s PoB has <strong>Soul of Lunaris</strong> (major, Act 8) and <strong>Soul of Garukhan</strong> (minor, Act 9); neither exists yet. No source gives an interim choice. Our suggestion, which Ziz doesn’t make: leave it empty or take the Brine King soul as a stopgap.")

# ---------------- ACT 7
a=BYN[7]; a['meta']="Cruel Lab · Unflinching"
a['intro']="Run the Cruel Lab after the Vaal City hand-ins. Ziz’s PoB labels this tree “Level 54 - Cruel Lab”. <strong>Unflinching</strong> (your endurance-charge engine) comes from this lab, and Ziz says not to swap to Boneshatter before you have it."
settext(7,'a7s12',"Waypoint Aspirants’ Plaza. Run Cruel Lab. Take <strong>Unflinching</strong> (30% chance to gain an Endurance Charge when Hit; 25% chance a gained charge instead fills you to maximum; 1 charge every second if Hit recently; +1 maximum Endurance Charges; 3.29 tree data) and the “Armour, Endurance Charge Duration” minor. Use the Divine Font with Boneshatter again if you didn’t get Complex Trauma at Normal. Grab the Lab crafting recipe.")

# ---------------- ACT 8
a=BYN[8]; a['meta']="Gear checkpoint · sisters, then Yugul"
tweak_cp(8,cp("cp-act8","Act 8",[
 ("Weapon","The best axe you’ve found or bought. Ziz’s Early Game axe is a Sundering Axe with flat physical, 15% attack speed and a % physical craft (80–99%). Until then upgrade bases."),
 ("Links","A 5-link main skill, still Sunder. Bring the regular Boneshatter and any transfigured result along."),
 ("Resists","The Act 5 −30% is already on. Stay at or near 75% elemental. Chaos matters later: Ziz’s Early Game set shows −41% chaos on the sheet; the Midgame set shows 68%."),
 ("Pantheon","Soul of Lunaris after Lunaris and Solaris die (Ziz’s PoB).")],
 "If your resists are close to 75% and you have a 4–5 link, keep moving.",
 [("c8-link","4–5 link on the main skill"),("c8-res","Elemental resists near 75%"),("c8-pan","Soul of Lunaris (major) taken"),("c8-leave","Left town")]))
settext(8,'a8s8',"Waypoint Lunaris Concourse → Harbour Bridge (south-east) → Sky Shrine: activate the Statue of the Sisters. Kill Lunaris and Solaris. Then take <strong>Soul of Lunaris</strong> as your major god (Ziz’s PoB).")

# ---------------- ACT 9
a=BYN[9]; a['meta']="Shakari, Garukhan, Trinity"
a['intro']="No gem changes on Ziz’s list for this act. Killing Garukhan gives you his pantheon soul, which Ziz’s PoB uses as the minor god."
settext(9,'a9s6',"Shrine of the Winds: kill Garukhan, take the Sekhema Feather (north-east or south-west). Logout. Hand in The Ruler of Highgate (Skill Book). Take <strong>Soul of Garukhan</strong> as your minor god (Ziz’s PoB).")

# ---------------- ACT 10
a=BYN[10]; a['meta']="Merciless Lab · Untiring · Boneshatter swap · Kitava"
a['intro']="Run the Merciless Lab before the Canals and Kitava (Ziz’s PoB: “Level 67 - Merc Lab & Respec”). During the Kitava fight you still have only the Act 5 −30%. After you complete Act 10, a second −30% applies (−60% total). Recap before maps."
loadout(10,'Ziz’s PoB loadout <strong>“Level 67 - Merc Lab & Respec”</strong> (96 nodes; adds Untiring, Bloodletting, Savage Wounds, Spirit of War, Hard Knocks) then <strong>“Early Game {1}”</strong> (114 nodes, level 81 in the PoB). Ziz’s PoB notes: “We level with the tried-and-tested Sunder all the way to Merciless lab.” Faustus can respec if a new gem or item leaves you short on attributes (Maxroll).')
settext(10,'a10s5',"Waypoint Aspirants’ Plaza. Run Merciless Lab. Take <strong>Untiring</strong> (40% increased Life Regeneration rate; 1.5% of Physical Damage prevented from Hits in the past 10 seconds is Regenerated as Life per second) and the “Armour, Life Regeneration” minor. This is how you out-heal Boneshatter’s self-hit (Maxroll). <strong>Unrelenting</strong> (1% additional physical and elemental damage reduction per Endurance Charge) is the fourth notable; in Ziz’s PoB it appears first in “Early Game {1}” (character level 81), so it needs the Eternal Lab (area level 75+). Divine Font: go for Boneshatter of Complex Trauma here if you still don’t have it. Grab the Lab crafting recipe.")
settext(10,'a10s6',"Check you’re ready for the swap: <strong>Unflinching</strong> allocated (Cruel Lab), at least 7 Endurance Charges when you fight (Maxroll FAQ), a decent armour body armour (Ziz, video: “you really got to make sure you have a decent armor chest”), no −% physical damage reduction Eater altars, and Determination or Pride linked. Ziz’s PoB note: “don’t do so before picking up either ‘Unflinching’ on your ascendancy or ‘Inexorable’ on the tree. You likely want to run Determination as well to mitigate the self-damage.”")
settext(10,'a10s13',"After Kitava (or whenever you have the gem and the checks above): swap the main skill to <strong>Boneshatter of Complex Trauma</strong> (setup below) and apply Ziz’s “Early Game {1}” loadout. If you don’t have the transfigured gem yet, keep Sunder: it’s a strong skill and Ziz’s PoB levels with it to the Merciless Lab. Ziz’s PoB has Forbidden Rite and Cast when Damage Taken both at gem level 1.")
for i,b in blocks_of(10,'setup'):
    BYN[10]['blocks'][i]=setup("Boneshatter swap (PoB “Early Game {1}”)",[
     card("Main links — body armour (6-link)","6-link",[g("Boneshatter of Complex Trauma" if False else "Boneshatter",label="Boneshatter of Complex Trauma"),g("Volatility"),g("Melee Physical Damage"),g("Brutality"),g("Ruthless"),g("Lifetap")]),
     card("Warcries — weapon (PoB: “Autoexertion setup”)","4-link",[g("Autoexertion"),g("Battlemage's Cry",label="Battlemage’s Cry"),g("Vulnerability"),g("Ancestral Cry")]),
     card("Pride (weapon)","1 socket",[g("Pride")]),
     card("Boots","4-link",[g("Leap Slam"),g("Faster Attacks"),g("Momentum"),g("Blood Rage")]),
     card("Helmet","4-link",[g("Cast when Damage Taken"),g("Vaal Molten Shell"),g("Lifetap"),g("More Duration")]),
     card("Gloves","2 sockets",[g("Frostblink"),g("Forbidden Rite")]),
     card("Kaom’s Sign (ring)","Granted skill",[g("Enduring Cry")],True)],
     "Slot names are the PoB’s. Early Game {1} has Lifetap as the 6th link, “so you don’t have to rush mana nodes”; the Endgame set swaps it for Endurance Charge on Melee Stun. Autoexertion is disabled in the Early Game set. Frostblink and Forbidden Rite are blue (Intelligence) gems and Faster Attacks, Momentum and Blood Rage are green, so plan socket colours (the PoB doesn’t show them) before you buy or craft items.")
tweak_cp(10,cp("cp-act10","Act 10",[
 ("Gem","<strong>Boneshatter of Complex Trauma</strong> (from the Divine Font) in a 5–6 link: Boneshatter – Volatility – Melee Physical Damage – Brutality – Ruthless – Lifetap. A 4-link is workable. Keep Sunder in a spare group until it works."),
 ("Defence","Unflinching and Untiring allocated; Endurance Charge uptime of 7+; Kaom’s Sign if you have one (Grants Enduring Cry; +1 maximum Endurance Charge); an armour body armour. Maxroll FAQ: “You should be taking some damage when attacking (that’s how the build works), but you should be regenerating the health almost immediately.” If you aren’t, check charges or get more armour."),
 ("Mana","Ziz’s PoB notes: the “10% of damage taken recouped as mana” mastery, Spirit of War and Lifetap as the 6th link cover most mana problems. Mana-cost mods on rings and amulet help."),
 ("Resists","During Kitava you still have only the Act 5 −30%. Be at or near 75% before the fight. The second −30% applies after Act 10, for −60% total."),
 ("Flask","Divine Life Flask of Alleviation (bleed and corrupted-blood immunity) and the other three Flagellant’s flasks from the PoB.")],
 "If Boneshatter works, your resists are near 75% and your Endurance Charges stay up, you can map.",
 [("c10-link","Boneshatter linked, charges staying up"),("c10-def","Unflinching + Untiring, armour chest"),("c10-res","Resists near 75% (recap for −60%)"),("c10-mana","Mana is fine while attacking")]))
# early maps card (last checkpoint)
cm=[b for b in BYN[10]['blocks'] if b['type']=='checkpoint'][-1]
cm.update(cp("cp-maps","Early maps",[
 ("PoB Early Game {1} gear (PoB level 81)","Six-socket Sundering Axe (Adds 31–64 physical, 15% attack speed, 80–99% increased physical from the craft, +20% bleed multiplier implicit); Astral Plate (938 armour, +141 life, +8–12% all res, two crafted res); Eternal Burgonet; Titan Gauntlets and Greaves (30% movement speed); Turquoise Amulet; Kaom’s Sign + an Amethyst Ring; Leather Belt. All rares except Kaom’s Sign. Normal Iron Rings and a Rustic Sash are fine earlier (Maxroll)."),
 ("What the PoB shows","Our headless recalculation of Ziz’s Early Game set (see Stages): about 4,500 life, 8,100 armour, 77% physical reduction, 7 maximum Endurance Charges, a 21K effective hit pool and 2.5M combined hit-plus-bleed DPS under the PoB’s own config. Chaos resistance is −41% on that sheet."),
 ("Tincture","Keep a <strong>Blood Sap Tincture</strong> up: Maxroll calls it “~30% more damage, equivalent to an additional Support Gem.” Ziz’s is Persevering Blood Sap Tincture of Dissolution (no increased effect roll, so the mana-recoup mastery sustains it)."),
 ("Map mods to reroll","Regex <code>!er,|tun|f ph|on,</code> in the stash highlights maps to reroll: monsters avoid bleed, monsters cannot be stunned (“destroys your clear”), monsters steal charges, extra monster life; never click an Eater altar with −% physical damage reduction (PoB notes and Maxroll)."),
 ("Skills","Boneshatter of Complex Trauma at 20% quality; check the character sheet shows 100% chance to bleed; Leap Slam then Frostblink to move; Forbidden Rite before packs or bosses to prime Endurance Charges.")],
 "When Boneshatter, your Endurance Charges and the tincture all work, you’re capped on resists and the map isn’t on the reroll list, start low-tier maps.",
 [("cm-link","Boneshatter linked, 100% bleed chance"),("cm-res","Resists capped (−60% applied)"),("cm-tinct","Blood Sap Tincture active"),("cm-regex","Map-mod regex saved in the stash")]))
