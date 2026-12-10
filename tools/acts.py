# -*- coding: utf-8 -*-
from parts1 import *
FP=lambda n=False: g("Freezing Pulse","b",n)
EP=lambda n=False: g("Elemental Proliferation","b",n)
AL=lambda n=False: g("Added Lightning Damage","b",n)
AC=lambda n=False: g("Added Cold Damage","g",n)
FB=lambda n=False: g("Frostblink","b",n)
AS=lambda n=False: g("Arcane Surge (keep low level)","b",n)
SC=lambda n=False: g("Shield Charge","r",n)
FA=lambda n=False: g("Faster Attacks","g",n)
HFT=lambda n=False: g("Holy Flame Totem","r",n)
FW=lambda n=False: g("Flame Wall (optional)","b",n)
FBo=lambda n=False: g("Frost Bomb","b",n)
CL=lambda n=False: g("Clarity","b",n)
HoT=lambda n=False: g("Herald of Thunder","b",n)
AA=lambda n=False: g("Arctic Armour (optional)","g",n)
EW=lambda n=False: g("Elemental Weakness","b",n)
FS=lambda n=False: g("Firestorm","b",n)
CB=lambda n=False: g("Combustion","b",n)
CR=lambda n=False: g("Cruelty","r",n)
PB=lambda n=False: g("Penance Brand","b",n)
IP=lambda n=False: g("Ignite Proliferation","b",n)
INS=lambda n=False: g("Inspiration","r",n)
SB=lambda n=False: g("Spellblade (only with a high-DPS weapon)","b",n)
ANG=lambda n=False: g("Anger","r",n)
SS=lambda n=False: g("Steelskin","r",n)
CWDT=lambda n=False: g("Cast when Damage Taken","r",n)
GOL=lambda n=False: [g("Summon Chaos Golem","b",n),g("Summon Flame Golem","r",n),g("Summon Stone Golem","r",n),g("Summon Lightning Golem","b",n)]

MAIN="Main links (your best-linked item)"
def movement(fbnew=False, asnew=False): return card("Frostblink (any 2-link)","2-link",[FB(fbnew),AS(asnew)])
def charge(scnew=False, fanew=False):
    return card("Shield (Shield Charge needs one)","2-link" ,[SC(scnew),FA(fanew)]) if fanew or True else None
def utils(new=set()):
    return card("Any sockets","Unlinked",[x(x.__name__ in new) if False else x for x in []],True)

acts=[]
# ---------------- ACT 1
b=[]
b.append(route(1,[
 "Twilight Strand: kill Hillock. Enter Lioneye’s Watch.",
 "Hand in Enemy at the Gate to Tarkleigh — take <strong>Freezing Pulse</strong>. Buy <strong>Arcane Surge</strong> from Nessa (it is on her list for Witch after this quest).",
]))
b.append(setup("after Enemy at the Gate",[
 card(MAIN,"1–2 socket",[FP(True)]),
 card("Spare socket (for later)","Unlinked",[AS(True)],True)],
 "Arcane Surge pairs with Frostblink after Breaking Some Eggs. The guide says to leave Arcane Surge at a low level: right-click it to disable level-ups. The guide calls Elemental Proliferation “the free support you start with.” If you don’t have it, it’s the Mercy Mission reward a few steps later."))
b.append(route(1,[
 "The Coast (take waypoint) → Mud Flats (3 Glyphs; rhoa nests usually form a triangle) → Submerged Passage.",
 "Waypoint back to The Coast → Tidal Island: kill Hailrake, take the Medicine Chest (Exile Leveling recommended level: 4). Logout.",
 "Hand in Breaking Some Eggs. Take <strong>Frost Bomb</strong> (Flame Wall is also offered) and the second reward, <strong>Frostblink</strong>. From Nessa, buy <strong>Holy Flame Totem</strong> and <strong>Shield Charge</strong>, plus <strong>Flame Wall</strong> if you want it. Hand in Mercy Mission and take <strong>Elemental Proliferation</strong> if you don’t already have it.",
]))
b.append(setup("after Breaking Some Eggs and Mercy Mission",[
 card(MAIN,"2-link",[FP(),EP(True)]),
 card("Frostblink (any 2-link)","2-link",[FB(True),AS()]),
 card("Shield","1 socket",[SC(True)]),
 card("Any sockets","Unlinked",[HFT(True),FBo(True),FW(True)],True)],
 "Guide notes: Holy Flame Totem is “great damage,” it tanks boss hits, and its consecrated ground heals you. Flame Wall: cast it under a pack and shoot Freezing Pulse through it. It’s optional and can be dropped at any time. Frost Bomb is “good boss damage.” Shield Charge needs a shield equipped."))
b.append(route(1,[
 "Waypoint Submerged Passage → Flooded Depths (right of the bridge): kill the Dweller of the Deep. Take the boat back.",
 "The Ledge → The Climb → Lower Prison. Waypoint to Lioneye’s Watch.",
 "Hand in The Dweller of the Deep (Skill Book). Hand in The Caged Brute to Nessa (support rewards): take <strong>Added Lightning Damage</strong>, then buy <strong>Added Cold Damage</strong> and <strong>Faster Attacks</strong> from her (all level 8). Combustion is on the same list; buy it now or later, because Firestorm needs it in Act 3.",
]))
b.append(setup("before Brutus: the big one",[
 card(MAIN,"4-link (3-link: drop Elemental Proliferation)",[FP(),EP(),AL(True),AC(True)]),
 card("Shield","2-link",[SC(),FA(True)]),
 card("Frostblink (any 2-link)","2-link",[FB(),AS()]),
 card("Any sockets","Unlinked",[HFT(),FBo(),FW()],True)],
 "Guide: “added lightning damage, and added cold damage are ABSOLUTELY MASSIVE power increases. you should be putting these on before the brutus boss fight, if possible. this is the most important thing to do in this act.” The guide’s second variant says to replace Elemental Proliferation with the two added-damage supports if possible. Momentum (Shield Charge – Faster Attacks – Momentum) is optional. The guide gets it by making a level-1 Ranger and killing Hillock. Siosa also sells it in Act 3."))
b.append(route(1,[
 "Waypoint Lower Prison. Complete the Lab trial (usually north-east). Enter Upper Prison.",
 ("a1o1","Optional: Chemist’s Strongbox (often a Quicksilver). Vendor recipe: Quicksilver + Orb of Augmentation + boots for movement-speed boots.",True),
 "Kill Brutus (Exile Leveling recommended level: 8). Logout.",
 "Hand in The Caged Brute to Tarkleigh. Take <strong>Clarity</strong> (requires level 10).",
]))
b.append(setup("after The Caged Brute (Tarkleigh)",[
 card(MAIN,"3–4 link",[FP(),EP(),AL(),AC()]),
 card("Shield","2-link",[SC(),FA()]),
 card("Frostblink (any 2-link)","2-link",[FB(),AS()]),
 card("Any sockets","Unlinked",[CL(True),HFT(),FBo(),FW()],True)],
 "Clarity is part of the guide’s Act 1 gem list. It doesn’t say what level to keep it at."))
b.append(route(1,[
 "Prisoner’s Gate → Ship Graveyard (down the ledge next to the road): kill Captain Fairgraves → Cavern of Wrath.",
 "Waypoint to town. Hand in The Marooned Mariner (Skill Book). The Siren’s Cadence: the guide’s list needs nothing from this reward.",
 "Cavern of Wrath → Cavern of Anger (follow the water). Kill Merveil (Exile Leveling recommended level: 12).",
]))
acts.append(act(1,"Lioneye’s Watch","Freezing Pulse · added damage before Brutus","Witch start. Pick up the Act 1 vendor regex below. Use the guide’s <a href=\"https://www.pathofexile.com/account/view-profile/xsnowingx-1952/item-filters\" target=\"_blank\" rel=\"noopener\">AP Leveling Spellcaster filter</a>. Wands and sceptres are your weapons; Shield Charge needs a shield.", b, True))

# ---------------- ACT 2
b=[]
b.append(route(2,[
 "Southern Forest → Forest Encampment → Old Fields (north-east). Find The Den and set a portal, then continue to The Crossroads (follow the road).",
 "Waypoint town, take the portal into The Den: kill the Great White Beast. Logout. Hand in The Great White Beast.",
 "Waypoint Crossroads → Chamber of Sins Level 1 (north-west) → Level 2 (same direction as the waypoint). Complete the Lab trial. Kill Fidelitas, take the Baleful Gem (Exile Leveling recommended level: 14–15). Logout.",
 "Hand in Intruders in Black. Take <strong>Herald of Thunder</strong> (level 16). <strong>Arctic Armour</strong> is optional; it’s on the same list and on Yeena’s vendor.",
]))
b.append(setup("after Intruders in Black",[
 card(MAIN,"3–4 link",[FP(),EP(),AL(),AC()]),
 card("Shield","2-link",[SC(),FA()]),
 card("Frostblink (any 2-link)","2-link",[FB(),AS()]),
 card("Any sockets","Unlinked",[HoT(True),AA(True),CL(),HFT(),FBo()],True)],
 "Guide: Herald of Thunder is “great supplementary damage.” Arctic Armour is an “optional defensive aura.”"))
b.append(route(2,[
 "Waypoint Crossroads → Fellshrine Ruins (south-east) → Crypt Level 1 (follow the road). Complete the Lab trial. Crypt Level 2: take the Golden Hand from the Altar. Logout.",
 "Hand in Through Sacred Ground (Skill Book).",
 "Riverways (south-west of town; take waypoint, follow the road) → Western Forest (follow the road, take waypoint) → Weaver’s Chambers (side of the road opposite the waypoint).",
 "Kill the Weaver, take Maligaro’s Spike (Exile Leveling recommended level: 16). Logout.",
 "Hand in Sharp and Cruel. Take <strong>Cruelty</strong> (level 18) and keep it for the Act 3 Firestorm link. The guide doesn’t say where to get Cruelty; this is the earliest Witch quest source in the Exile Leveling data.",
 "Waypoint Crossroads → Broken Bridge (north-east, follow the road): kill Kraityn, take Kraityn’s Amulet. Logout.",
 "Waypoint Riverways → Wetlands (two pillars near the waypoint, follow the trail): kill Oak, take Oak’s Amulet.",
 "Waypoint Western Forest (search opposite the encampment entrance): <strong>help Alira</strong> (guide: +15% to all elemental resistances; torch touching the road, follow the trail), take The Apex.",
 "In Western Forest, follow the road south-west: kill Captain Arteri, take the Thaumetic Emblem, activate the Thaumetic Seal. Logout.",
 "Waypoint Lioneye’s Watch. Hand in The Way Forward (Skill Book).",
 "Waypoint Wetlands: poison the Tree Roots → Vaal Ruins → Northern Forest → The Caverns → Ancient Pyramid.",
 "Kill the Vaal Oversoul (Exile Leveling recommended level: 20–22).",
]))
acts.append(act(2,"The Forest Encampment","Herald of Thunder · help Alira","Freezing Pulse is still the main skill. Pick up Cruelty here for the Act 3 Firestorm swap.",b))

# ---------------- ACT 3
b=[]
b.append(route(3,[
 "City of Sarn: help and talk to Clarissa → Sarn Encampment.",
 "The Slums (north) → Crematorium (follow stairs). Complete the Lab trial. Kill Piety, take Tolman’s Bracelet. Logout.",
 "Talk to Clarissa, take the Sewer Keys. Hand in Lost in Love to Maramoa — take <strong>Elemental Weakness</strong> (level 24).",
]))
b.append(setup("after Lost in Love",[
 card(MAIN,"3–4 link",[FP(),EP(),AL(),AC()]),
 card("Shield","2-link",[SC(),FA()]),
 card("Frostblink (any 2-link)","2-link",[FB(),AS()]),
 card("Any sockets","Unlinked",[EW(True),HoT(),CL(),HFT(),FBo()],True)]))
b.append(cp("cp-act3","Act 3",[
 ("Weapon","A wand or sceptre. The guide’s campaign weapon craft is <em>Added Fire Damage to Spells</em> on the sceptre’s prefix. The recipe is in Solaris Temple Level 2, next to Lady Dialla (step 9 below)."),
 ("Links","A 3-link for Freezing Pulse – Added Lightning – Added Cold (blue-blue-green). A 4-link is a bonus. The Firestorm link later this act wants blue-blue-blue-red."),
 ("Boots","Any movement speed (10% is enough)."),
 ("Resists","No story penalty yet. If elemental hits aren’t killing you, it’s good enough. Don’t craft a perfect rare."),
 ("Vendor-check","Paste the Act 1 vendor string or the caster link strings below. Look for +1 fire or cold spell wands, sceptres, MS boots, and blue-heavy links.")],
 "If you have a 3-link for Freezing Pulse and MS boots, and you’re not dying to resists, leave town.",
 [("c3-link","3-link for the main skill"),("c3-boots","Movement-speed boots on"),("c3-res","Resists good enough (not dying)"),("c3-leave","Left town")]))
b.append(route(3,[
 "The Slums → The Sewers: find 3 Platinum Busts (take the waypoint when you see it) → Marketplace (take waypoint).",
 "Optional but on this league-start route: nearby Catacombs Lab trial, then logout.",
 "Hand in Victario’s Secrets (Skill Book).",
 "Waypoint Marketplace → Battlefront (search north, take waypoint): take the Ribbon Spool (north-west, then south-west).",
 "Solaris Temple Level 1 (north-east) → Level 2. <strong>Guide craft:</strong> in the room next to Lady Dialla, pick up the <em>Added Fire Damage to Spells</em> crafting recipe and use it on your sceptre’s prefix. Waypoint Battlefront → The Docks (north-west): take the Thaumetic Sulphite. Logout.",
 "Waypoint Solaris Temple Level 2. Talk to Lady Dialla. Hand in The Ribbon Spool and Fiery Dust — take Infernal Talc.",
 "Waypoint The Sewers: burn the Undying Blockage → Ebony Barracks (take waypoint). <strong>Kill General Gravicius</strong> (north-west). Firestorm is his quest reward.",
 "Lunaris Temple Level 1 → Level 2: kill Piety, take the Tower Key (follow stairs going up; at the wagon fork take the 1-wagon path). Logout.",
 "Hand in Piety’s Pets (Skill Book). Hand in Sever the Right Hand — take <strong>Firestorm</strong> (level 28). <strong>Penance Brand</strong> (level 28) is on the vendor for this quest too. The guide doesn’t say when to buy it. Buying it now and levelling it in a spare socket is our suggestion, not the guide’s.",
]))
b.append(setup("Firestorm swap (guide: “New Main Skill”)",[
 card(MAIN,"4-link",[FS(True),EP(),CB(True),CR(True)]),
 card("Shield","2-link",[SC(),FA()]),
 card("Frostblink (any 2-link)","2-link",[FB(),AS()]),
 card("Any sockets","Unlinked",[EW(),HoT(),CL(),HFT(),FBo()],True),
 card("Spare socket (optional)","Leveling",[PB(True)],True)],
 "Guide: “you need to kill Gravicius in act 3 to get this new skill. it is the quest reward.” Combustion comes from Nessa’s Caged Brute list (Act 1) or Siosa. Cruelty is from Sharp and Cruel (Act 2). <span class=\"tag-330\">3.30</span> “Skill Gems with a starting level requirement between level 28 and level 33 now sell for an Orb of Alteration (previously an Orb of Chance).” That covers Firestorm, Penance Brand, and Inspiration."))
b.append(route(3,[
 "Waypoint Ebony Barracks → Imperial Gardens (north-east, take waypoint, follow the road). Complete the Lab trial (north), then logout and waypoint back.",
 ("a3o1","Optional: Library (north-west of Imperial Gardens). Loose Candle in a narrow corridor → Archives: find 4 Golden Pages. Hand in A Fixture of Fate to Siosa. Her vendor sells almost every gem: Combustion, Momentum, or Inspiration (level 31) if you are missing them. Burning Damage is one of her quest rewards; the Day-1 endgame PoB uses it.",True),
 "Sceptre of God → Upper Sceptre of God (stairs in a corner). Kill Dominus (look for barricades).",
]))
acts.append(act(3,"The Sarn Encampment","Firestorm swap · gear checkpoint","Kill Gravicius for Firestorm. Pick up the Added Fire Damage to Spells recipe in Solaris Temple Level 2.",b))

# ---------------- ACT 4
b=[]
b.append(route(4,[
 "The Aqueduct → Highgate → Dried Lake: kill Voll, take Deshret’s Banner. Logout.",
 "Break Deshret’s Seal. Hand in Breaking the Seal. You can take one golem here as the free reward. The guide says to grab the golems after the first ascendancy.",
 "Mines Level 1 → Level 2: free Deshret → Crystal Veins. Waypoint Highgate. Hand in An Indomitable Spirit (Skill Book).",
 "Waypoint Sarn Encampment → Aspirants’ Plaza (take waypoint). Run <strong>Normal Lab</strong>. Take <strong>Liege of the Primordial</strong> (guide ascendancy order #1). Grab the Lab crafting recipe.",
 "Back in Highgate: buy the remaining golems from Petarus and Vanja: <strong>Summon Chaos, Flame, Stone, and Lightning Golem</strong> (each needs level 34).",
]))
b.append(setup("after Normal Lab (Liege of the Primordial)",[
 card(MAIN,"4-link",[FS(),EP(),CB(),CR()]),
 card("Golems (any sockets)","Unlinked",GOL(True),True),
 card("Shield","2-link",[SC(),FA()]),
 card("Frostblink (any 2-link)","2-link",[FB(),AS()]),
 card("Any sockets","Unlinked",[EW(),HoT(),CL(),HFT(),FBo()],True)],
 "Guide: “grab these golems after the first ascendancy is finished.” In every endgame PoB, the four golems sit in the gloves. <span class=\"tag-330\">3.30</span> “Skill Gems with a starting level requirement between level 34 and level 37 now sell for an Orb of Alchemy (previously an Orb of Chance).” The Flame, Lightning, and Stone Golem buffs were cut in 3.30; see “What 3.30 changed.”"))
b.append(route(4,[
 "Waypoint Crystal Veins → Daresso’s Dream → Grand Arena. Waypoint Crystal Veins → Kaom’s Dream → Kaom’s Stronghold (north-east, follow bridges).",
 "Caldera of the King: kill King Kaom, take the Eye of Fury. Use a portal. Waypoint Grand Arena → Ring of Blades: kill Daresso, take the Eye of Desire (follow exits westward). Logout.",
 "Waypoint Crystal Veins. Talk to Lady Dialla → Belly of the Beast Level 1 → Level 2 → Bowels of the Beast: kill Piety. Talk to Piety.",
 "The Harvest: kill Doedre (Malachai’s Lungs), Maligaro (Malachai’s Heart), and Shavronne (Malachai’s Entrails). Hand in Corpus Malachus.",
 "The Black Core: kill Malachai. Logout.",
 "Hand in The Eternal Nightmare. <strong>Ignite Proliferation</strong>, <strong>Spellblade</strong>, and <strong>Cast when Damage Taken</strong> (each level 38) are now on Petarus and Vanja’s vendor. Buy them now or in Act 6. The Ascent: activate The Resonator, use the Oriath Portal.",
]))
acts.append(act(4,"Highgate","Normal Lab · golems","Exile Leveling runs Normal Lab after Crystal Veins. The guide’s second variant is called “Normal Lab” but gives no level.",b))

# ---------------- ACT 5
b=[]
b.append(cp("cp-act5","Act 5",[
 ("Links","A 4-link for Firestorm – Elemental Proliferation – Combustion – Cruelty (blue-blue-blue-red) if you see one. A 3-link is still fine."),
 ("Boots","Movement speed."),
 ("Resists","The −30% to all resistances (including chaos) applies when you <em>complete</em> Act 5, not during the Kitava fight. Kill Kitava, then recap toward 75% on the sheet. A flask or a bench craft is enough."),
 ("Guide’s Act 5 “free 5-link”","<span class=\"tag-329\">3.29</span> The guide says to “do league mechanic in slave pens for a 5 link” (and again in the Act 6 Twilight Strand). That was the 3.29 league mechanic. Nothing in the 3.30 notes says Covens rites do the same. Don’t count on it."),
 ("Vendor-check","3B1R 4-links, MS boots, and resist gear for the post-Kitava recap.")],
 "If the main skill has at least a 3-link, boots have MS, and you can recap after Kitava, leave town.",
 [("c5-link","Main skill at least a 3-link (4-link if cheap)"),("c5-boots","Movement-speed boots on"),("c5-res","Recapped toward 75% after completing Act 5"),("c5-leave","Left town")]))
b.append(route(5,[
 "Slave Pens: kill Overseer Krow (south to the hanged Karui, then loop west). Enter Overseer’s Tower. Hand in Return to Oriath.",
 "Control Blocks: take the Miasmeter (go west as much as possible). Kill Justicar Casticus, take Eyes of Zeal (north-east from the Miasmeter).",
 "Oriath Square → Templar Courts (north-east) → Chamber of Innocence (loop clockwise).",
 "Sanctum of Innocence: kill High Templar Avarius (north-west, counter-clockwise spiral). Logout.",
 "Hand in The Key to Freedom, In Service to Science (Skill Book), and Death to Purity.",
 "Waypoint Chamber of Innocence → Torched Courts → Ruined Square (loop counter-clockwise, take waypoint, then north-west).",
 "The Ossuary: take the Sign of Purity. Logout.",
 "Waypoint Ruined Square → The Reliquary (south-west to the plaza, then south): find 3 Kitava’s Torments in the corners. Logout.",
 "Hand in Kitava’s Torments (Skill Book).",
 "Waypoint Ruined Square → Cathedral Rooftop (south-west) → Cathedral Apex: kill Kitava. Talk to Lilly Roth, sail to Wraeclast.",
 "After the act completes: recap elemental resists toward 75% for the −30% penalty.",
]))
acts.append(act(5,"Overseer’s Tower","Gear checkpoint · −30% after the act","No story resist penalty during the Kitava fight. The −30% to all resistances (including chaos) applies when you <em>complete</em> Act 5. Recap after the act.",b))

# ---------------- ACT 6
b=[]
b.append(route(6,[
 "Lioneye’s Watch → Twilight Strand: kill everything. Logout. Hand in Fallen from Grace (Skill Book). From Lilly Roth, buy <strong>Anger</strong>, <strong>Steelskin</strong>, and <strong>Cast when Damage Taken</strong>. Also buy <strong>Inspiration</strong> and <strong>Ignite Proliferation</strong> if you don’t have them yet; Penance Brand needs them in Act 10.",
]))
b.append(setup("Act 6 (Lilly Roth)",[
 card(MAIN,"4-link",[FS(),EP(),CB(),CR()]),
 card("Any 2-link","2-link",[SS(True),CWDT(True)]),
 card("Golems (any sockets)","Unlinked",GOL(),True),
 card("Shield","2-link",[SC(),FA()]),
 card("Frostblink (any 2-link)","2-link",[FB(),AS()]),
 card("Any sockets","Unlinked",[ANG(True),EW(),HoT(),CL(),HFT(),FBo()],True)],
 "The guide’s Act 6 list is Anger, plus Steelskin – Cast when Damage Taken. In the endgame PoBs, Steelskin – CwDT sits in the helmet. Anger needs level 24; CwDT needs 38. The guide doesn’t say whether to drop Clarity for mana when you add Anger. Watch your mana."))
b.append(route(6,[
 "The Coast → Mud Flats: kill the Dishonoured Queen, take the Eye of Conquest (north-east, often by a house).",
 "Karui Fortress → Tukohama’s Keep: kill Tukohama (north-east).",
 "The Ridge (north) → Lower Prison. Complete the Lab trial. → Shavronne’s Tower → Prison Rooftop: kill Shavronne the Returned and Reassembled Brutus.",
 "Prisoner’s Gate → Valley of the Fire Drinker (down the ledge next to the road): kill Abberath. Use a portal. Hand in The Cloven One (Skill Book).",
 "Waypoint Prisoner’s Gate → Western Forest (follow the road). At the torch that touches the road, follow that trail → Riverways (follow the road, take waypoint) → Wetlands (two pillars near the waypoint).",
 "The Spawning Ground: kill Ryslatha (north-west). Logout.",
 "Hand in The Father of War (Skill Book), Essence of Umbra, and The Puppet Mistress (Skill Book).",
 "Waypoint Riverways → Southern Forest (follow the road to the end, then south-east) → Cavern of Anger: take The Black Flag → The Beacon (follow the shore).",
 "Complete Pillar Push. Light the Beacon, throw in The Black Flag. Talk to Weylam Roth, sail to the Brine King’s Reef.",
 "Kill Tsoagoth, the Brine King. Logout. Select Pantheons. The guide’s PoBs use Soul of the Brine King as the major god.",
]))
acts.append(act(6,"Lioneye’s Watch","Lilly gems · Brine King pantheon","Buy whatever you skipped from Lilly Roth. The guide’s note: “At level 60 you have the option to start running heist and start farming currency.” <span class=\"tag-330\">3.30</span> changed Heist. See Endgame before you plan on that.",b))

# ---------------- ACT 7
b=[]
b.append(route(7,[
 "Bridge Encampment → Broken Bridge: take the Silver Locket (follow the road; look for the broken waypoint).",
 "The Crossroads (follow the road, take waypoint) → Fellshrine Ruins (south-east) → The Crypt (follow the road). Complete the Lab trial. Open the sarcophagus; take Maligaro’s Map. Logout.",
 "Waypoint Crossroads → Chamber of Sins Level 1 (north-west, take waypoint). Activate the Map Device with Maligaro’s Map → Maligaro’s Sanctum.",
 "Maligaro’s Workshop: kill Maligaro, take Black Venom (follow edges and corner bridges). Logout.",
 "Hand in Essence of the Artist and The Silver Locket.",
 "Waypoint Chamber of Sins Level 1. Hand in Web of Secrets — take the Obsidian Key. Enter Chamber of Sins Level 2 (same direction as the waypoint).",
 "Complete the Lab trial (switch hidden behind the Trial plaque; optional hidden quality gem). Open the Secret Passage → The Den → Ashen Fields.",
 "The Forest Encampment: kill Greust (south-west).",
 "Northern Forest (take waypoint) → The Causeway: take Kishara’s Star → Vaal City (find the waypoint).",
 "Waypoint Northern Forest → Dread Thicket: find 7 Fireflies. Den of Despair: kill Gruthkul. Use a portal.",
 "Hand in The Master of a Million Faces (Skill Book), Queen of Despair (Skill Book), and Kishara’s Star (Skill Book).",
 "Waypoint Aspirants’ Plaza. Run <strong>Cruel Lab</strong>. Take <strong>Shaper of Storms</strong> (guide ascendancy order #2). Grab the Lab crafting recipe.",
 "Waypoint Vaal City. Hand in Lighting the Way. Temple of Decay Level 1 → Level 2.",
 "Arakaali’s Web: kill Arakaali.",
]))
acts.append(act(7,"The Bridge Encampment","Cruel Lab · Shaper of Storms","Exile Leveling runs Cruel Lab after the Vaal City hand-ins, before the Temple of Decay. The guide’s third variant is called “Cruel Lab” but gives no level. If Izaro is still punishing, wait.",b))

# ---------------- ACT 8
b=[]
b.append(cp("cp-act8","Act 8",[
 ("Links","A 4-link for Firestorm is the good-enough bar. Start eyeing a 5-link for the Act 10 Penance Brand link (four blue, one red)."),
 ("Boots","Movement speed."),
 ("Resists","The Act 5 −30% is already on the character sheet. Be at or near 75% elemental resists. Bench-craft if you’re short."),
 ("Vendor-check","A 4-link only if you still lack one. Resist or life gear only if you are uncapped or dying.")],
 "If you have a 4-link (or are still clearing fine on a 3-link), MS boots, and resists at or near cap, leave town.",
 [("c8-link","4-link on, or happy on the 3-link"),("c8-boots","Movement-speed boots on"),("c8-res","Elemental resists at or near 75%"),("c8-leave","Left town")]))
b.append(route(8,[
 "Sarn Ramparts → Sarn Encampment → Toxic Conduits (west) → Doedre’s Cesspool (follow black paint). The Cauldron: kill Doedre the Vile.",
 "The Quay (north-east): take the Ankh of Eternity (follow the west wall). Resurrection Site (south-east): talk to Clarissa, kill Tolman.",
 "Grain Gate: kill the Gemling Legionnaires (follow dead guards by doorways; look for a book icon) → Imperial Fields (follow dead guards) → Solaris Temple Level 1 (follow the road to the waypoint, then north-west).",
 "Solaris Temple Level 2: kill Dawn, take the Sun Orb. Logout.",
 "Hand in Essence of the Hag, The Gemling Legion (Skill Book), and Love is Dead (Skill Book).",
 "Waypoint Solaris Temple Level 1 → Solaris Concourse → Harbour Bridge (south-west) → Lunaris Concourse (take waypoint, then north-west).",
 "Lunaris Temple Level 1 → Level 2: kill Dusk, take the Moon Orb. Logout.",
 "Waypoint Lunaris Concourse → Harbour Bridge (south-east) → Sky Shrine: activate the Statue of the Sisters. Kill Lunaris and Solaris.",
 "Blood Aqueduct → Highgate.",
 "Waypoint Lunaris Concourse → Bath House (south). Complete the Lab trial (search the west side).",
 "The High Gardens (west side) → Pools of Terror: kill Yugul. Use a portal. Hand in Reflection of Terror (Skill Book).",
]))
acts.append(act(8,"The Sarn Encampment","Gear checkpoint · sisters, then Yugul","The Act 5 −30% resist penalty is already on the sheet. Stay at or near 75%.",b))

# ---------------- ACT 9
b=[route(9,[
 "Highgate → The Descent → Vastiri Desert (take waypoint, go east): take The Storm Blade.",
 "The Foothills (north-west, take waypoint; north-east to the cliff, then north-west) → Boiling Lake: kill the Basilisk, take Basilisk Acid (north-east, look for petrified soldiers). Logout.",
 "Talk to Sin. Hand in the Storm Blade / Bottled Storm quest steps — take the Bottled Storm.",
 "Waypoint Vastiri Desert → The Oasis (north-east) → Sand Pit: kill Shakari. Logout. Hand in Queen of the Sands (Skill Book).",
 "Waypoint Foothills → The Tunnel (north-west). Before the waypoint, complete the Lab trial (hidden switch halfway to the Trial plaque, opposite the entrance). → The Quarry (take waypoint).",
 "Shrine of the Winds: kill Garukhan, take the Sekhema Feather (north-east or south-west). Logout. Hand in The Ruler of Highgate (Skill Book).",
 "Waypoint The Quarry → The Refinery (north-west or north-east): kill General Adus, take Trarthan Powder (north-east, follow cart tracks). Logout.",
 "Waypoint The Quarry. Talk to Sin → Belly of the Beast → Rotting Core → Black Core. Talk to Sin.",
 "Kill Doedre, Maligaro, and Shavronne in their arenas. Talk to Sin → Black Heart: kill the Depraved Trinity. Use a portal.",
])]
acts.append(act(9,"Highgate","Shakari, Garukhan, Trinity","No gem changes in the guide for this act.",b))

# ---------------- ACT 10
b=[]
b.append(cp("cp-act10","Act 10",[
 ("Links","A 5-link (four blue, one red) is ideal for Penance Brand – Ignite Proliferation – Combustion – Inspiration – Spellblade. A 4-link without Spellblade works. The guide only uses Spellblade with a high-DPS weapon."),
 ("Weapon","The guide names Nycta’s Lantern, Rebuke of the Vaal, or Martyr of Innocence as the Spellblade weapons. Without one, skip Spellblade."),
 ("Boots","Movement speed."),
 ("Resists","During the Act 10 Kitava fight you still have only the Act 5 −30%. Be at or near 75% on the sheet before the kill run. After you complete Act 10, another −30% applies (−60% total). Recap in the epilogue before maps."),
 ("Vendor-check","Paste the 5-link 4B1R string below, plus resist gear for the post-Kitava recap.")],
 "If Penance Brand is linked to at least Ignite Proliferation – Combustion – Inspiration, boots have MS, and resists are capped or a craft away, leave town and kill Kitava.",
 [("c10-link","Penance Brand 4-link or 5-link"),("c10-boots","Movement-speed boots on"),("c10-res","At or near 75% before Kitava; recapped after the −60% total"),("c10-leave","Left town")]))
b.append(route(10,[
 "Oriath Docks → Cathedral Rooftop → Cathedral Apex: kill Plaguewing (north). Enter the Ravaged Square; set a portal in the plaza.",
 "The Control Blocks (south). Waypoint town. Hand in Safe Passage. Take the plaza portal, take the Ravaged Square waypoint (north-east).",
 "The Ossuary: complete the Lab trial (switch just before the zig-zag walls). Logout.",
 "Waypoint Control Blocks: kill Vilenta. Logout. Hand in Vilenta’s Vengeance (Skill Book).",
 "Waypoint Aspirants’ Plaza. Run <strong>Merciless Lab</strong>. Take <strong>Shaper of Flames</strong> (guide ascendancy order #3). Grab the Lab crafting recipe.",
 "<strong>Penance Brand swap</strong> (guide’s fifth variant, “Penance Brand Swap”; “Act 10 Skills”). Re-link as below.",
]))
b.append(setup("Penance Brand swap (Act 10)",[
 card(MAIN+" — body armour in the guide’s Day-1 PoB","5-link (4-link: drop Spellblade)",[PB(True),IP(True),CB(),INS(True),SB(True)]),
 card("Gloves (Day-1 PoB slot)","Unlinked",GOL(),True),
 card("Helmet (Day-1 PoB slot)","2-link",[SS(),CWDT()]),
 card("Shield","2-link",[SC(),FA()]),
 card("Frostblink (any 2-link)","2-link",[FB(),AS()]),
 card("Any sockets","Unlinked",[ANG(),EW(),HoT(),CL(),HFT(),FBo()],True)],
 "Guide: “only use Spellblade support if you have a high dps weapon such as Nycta’s Lantern, Rebuke of the Vaal, or Martyr of Innocence.” The guide doesn’t say what to do with Elemental Proliferation or Cruelty at the swap. In its Day-1 PoB, the 6-link body is Penance Brand – Burning Damage – Inspiration – Cruelty – Ignite Proliferation – Combustion. See Gem links. Which aura, herald, and curse to keep at this point isn’t spelled out either. The Act 1–6 gems above are the guide’s list."))
b.append(route(10,[
 "Waypoint Ravaged Square → Torched Courts (south-east) → Desecrated Chambers (loop clockwise) → Sanctum of Innocence: kill Avarius, Reassembled, take the Staff of Purity (north-west, counter-clockwise spiral). Logout.",
 "Talk to Bannon. Hand in Death and Rebirth.",
 "Waypoint Ravaged Square. Talk to Innocence (north-east) → The Canals → Feeding Trough. Talk to Sin.",
 "Altar of Hunger: kill Kitava. Talk to Sin → Oriath Docks. Talk to Lilly Roth, set sail from Oriath → Karui Shores.",
 "Hand in An End to Hunger (Skill Book). Type /passives to confirm 23 quest passives (Alira path).",
 "Recap elemental resists for the new −60% total penalty.",
]))
b.append(cp("cp-maps","Early maps",[
 ("Links","Penance Brand in a 5-link, or a 6-link with Burning Damage like the Day-1 PoB. Gem levels matter more than a perfect rare."),
 ("Defence","The guide’s Day-1 PoB already runs Aegis Aurora, Rumi’s Concoction, Mind Over Matter, and block. Those are early-mapping purchases, not campaign items."),
 ("Resists","The −60% total penalty is now in effect. Cap 75% elemental resists. Use the guide’s map regex (Endgame section) to skip Elemental Reflect, no regen, reduced block, and “Monsters Avoid Elemental Ailments.”"),
 ("Vendor-check","Don’t stall maps to perfect rares. Day-1 PoB uniques: Obliteration (clear), Aegis Aurora, Polaric Devastation, Mark of Submission, Rumi’s Concoction.")],
 "If resists are capped, Penance Brand is at least 5-linked, and trash maps aren’t killing you, go map.",
 [("cm-link","Penance Brand 5-link or better"),("cm-res","75% elemental resists"),("cm-regex","Map regex saved"),("cm-leave","Started mapping")]))
acts.append(act(10,"Oriath Docks","Merciless Lab · Penance Brand swap · Kitava","Run Merciless Lab before the Canals and Kitava. During the Kitava fight you still have only the Act 5 −30%. After you complete Act 10, a second −30% applies (−60% total). Recap before maps.",b))
ACTS=acts
