p=open('es_data.py',encoding='utf8').read()
def region(start,end,new):
    global p
    i=p.index(start); j=p.index(end)
    assert i<j,(start,end)
    p=p[:i]+new+p[j:]
def rep(old,new):
    global p
    assert old in p, old[:90]
    p=p.replace(old,new)
import re as _re, json as _json
from rows_new import ROWS
for _n,_rows in ROWS.items():
    _m=_re.search(r'^ \["'+_re.escape(_n)+r'".*\n',p,_re.M)
    assert _m,_n
    _txt="".join(" "+_json.dumps(r,ensure_ascii=False)+",\n" for r in _rows)
    p=p[:_m.start()]+_txt+p[_m.end():]
# JEW
region('JEW=[','labs={"id":"labs"','''JEW=[["Forbidden Flame + Forbidden Flesh","A Crimson and a Cobalt jewel, each “Allocates Untiring if you have the matching modifier on” the other. Marauder-only and corrupted.","Week 1 onward"],
 ["Glorious Vanity","Timeless jewel: “Bathed in the blood of 2859 sacrificed in the name of Doryani” (Weeks 1–3); God Tier uses seed 1135 with “You cannot be Maimed” and “Corrupted Blood cannot be inflicted on you.”","Week 1 onward"],
 ["Large cluster jewel","Week 1: physical damage, 8 passives, 2 sockets, 12% increased Physical Damage smalls, Battle-Hardened, Furious Assault, Master the Fundamentals. Weeks 2–3: axe and sword damage, Devastator, Fuel the Fight, Smite the Weak. God Tier: Feed the Fury, Fuel the Fight, Smite the Weak.","Week 1 onward"],
 ["Medium cluster jewels","All have “Exerted Attacks deal 20% increased Damage” smalls and a socket. Week 1: Cry Wolf + Warning Call (4 passives), and Lead By Example + Mob Mentality (5). Weeks 2–3: Lead By Example + Mob Mentality, and Mob Mentality + Warning Call. God Tier uses the same two.","Week 1 onward"],
 ["Stormshroud","+12% to Lightning Resistance; modifiers to chance to avoid being Shocked apply to all Elemental Ailments.","Week 1 onward"],
 ["Impossible Escape","Corrupted. The PoB has one for the radius of Unwavering Stance and one for Crimson Dance: those passives can be allocated without being connected to your tree.","Week 1 onward"],
 ["Damnation Glisten","Rare Viridian jewel, corrupted: 2% increased Reservation Efficiency of Skills, You cannot be Hindered, 16% increased Cold Damage, 7% increased maximum Life, 0.2% of Physical Attack Damage Leeched as Mana.","Week 1 only"],
 ["Watcher’s Eye","Week 2: 60% increased Physical Damage while using Pride; Impales you inflict last 2 additional Hits while using Pride. Weeks 3 and God Tier: 25% chance to Impale Enemies on Hit while using Pride, the same Impale duration, and Damage Penetrates 15% Cold Resistance while affected by Hatred.","Week 2 onward"],
 ["The Light of Meaning","Passive Skills in Radius also grant 6% increased Physical Damage.","Week 2 onward"],
 ["Tattoo of the Tukohama Warcaller","8% increased Warcry Cooldown Recovery Rate each: 10 in Week 2, 13 in Week 3 and God Tier.","Week 2 onward"],
 ["Runegraft of Treachery","15% increased Reservation Efficiency of Skills; Auras from your Skills which affect Allies also affect Enemies; Limited to 1.","Week 1 onward"]]
''')
# labs html tweaks
rep('''<p>The guide doesn’t give a lab order. The older Odealo 3.27 order was Crave the Slaughter, Aspect of Carnage, Rite of Ruin, War Bringer, which conflicts with the Day-1 PoB leaving Aspect of Carnage out at level 75. <strong>Our suggestion:</strong> follow the Day-1 PoB for the campaign labs and add Aspect of Carnage with your last two points.</p>''','''<p>The guide doesn’t give a lab order or say which node to take at which lab. <strong>Our suggestion:</strong> take the Day-1 set’s three notables and three minors across Normal, Cruel and Merciless (Crave the Slaughter first), then add Aspect of Carnage and the Attack Speed minor with the last two points when you run Uber Lab. Aspect of Carnage costs you “10% increased Damage taken” for “40% more Damage,” which is why it’s a late pick.</p>''')
rep("The minors are 2× Gain 1 Rage on Attack Hit, Warcry Speed, and from Week 1 Attack Speed (each with 10% increased Physical Damage).","The minors are 2× “Gain 1 Rage on Attack Hit,” one “20% increased Warcry Speed,” and from Week 1 one “5% increased Attack Speed,” each with 10% increased Physical Damage.")
rep('''["Uber","Not specified","Aspect of Carnage appears by Week 1"]''','''["Uber","Not specified","Aspect of Carnage and the Attack Speed minor appear in the 8-point sets (Week 1 onward)"]''')
rep('''<p>The PoB’s config saves bandit <strong>“Eramir”</strong> in the four dated sets (that’s the kill-all choice, with the 2 extra passive points); the God Tier set doesn’t carry the field. ImExile’s PoB note says “Help alira early then respec lategame.” This page’s Act 2 route helps Alira. Whether and how to switch later isn’t covered by either source; check in game.</p>''','''<p>The Reddit PoB’s header says bandit “None” (PoB’s kill-all setting), and four sets save the config value “Eramir,” which I couldn’t map to a bandit choice; the God Tier set doesn’t carry the field. ImExile’s PoB note says “Help alira early then respec lategame.” This page’s Act 2 route helps Alira. Neither source says how or when to switch; check in game.</p>''')
rep("Day 1: <strong>Soul of the Brine King</strong> (major) and <strong>Soul of Tukohama</strong> (minor). Week 1 onward: <strong>Soul of Lunaris</strong> and Soul of Tukohama. The guide text doesn’t discuss pantheon.","The PoB header (God Tier) has <strong>Soul of Lunaris</strong> (major) and <strong>Soul of Tukohama</strong> (minor). The Day-1 set uses Soul of the Brine King as the major god (my read of that set’s config). The guide text doesn’t discuss pantheon.")
rep("The Reddit PoB’s five trees are on 3.29 data (tree version 3_29): 106 nodes (Day 1), 129, 131, 134, 134.","The Reddit PoB’s five trees are on 3.29 data (tree version 3_29): 106 nodes (Day 1), 129, 131, 134, 134 (counts include ascendancy nodes).")
# gems tweaks
p=p.replace("Molten Shell (unlinked)","Molten Shell (switched off in the PoB)").replace("Molten Shell (lvl 3, unlinked)","Molten Shell (lvl 3, switched off)")
p=p.replace("Molten Shell (unlinked) —","Molten Shell (switched off) —")
# gear
region('gear={"id":"gear"','endgame={"id":"endgame"','''gear={"id":"gear","title":"Endgame uniques, flasks, jewels","html":f\'\'\'
<div class="callout warn"><p class="lead">Echoes of Creation can kill you</p><p>Echoes makes you take physical damage on every Earthshatter attack. In the PoB: “When you Attack, take 20% of Life as Physical Damage for each Warcry Exerting the Attack” and “Skills deal 15% more Damage for each Warcry Exerting them.” ImExile’s PoB notes: “Do not use helmet until you have the full setup otherwise you will kill your character with self damage. Need timeless jewel + &gt;7% PDR on chest + implicit + Divine Shield keystone and general good gear/armour to reduce the self damage.” Maxroll: “You need sufficient Armour and Physical Damage Reduction to properly use this item, otherwise your character might kill itself.” Put it on only when the whole setup is there.</p></div>
<p>{T329} The guide has no gear list of its own; this is read from the PoB. “First in” is the earliest set that has it.</p>
{tbl(["Item","First in","What the PoB shows"],[
["Echoes of Creation (Royal Burgonet)","Week 1","Socketed Warcry Skills have +1 Cooldown Use; skills deal 15% more Damage for each Warcry Exerting them; self-hit 19% of Life (Week 1) or 20%. From Week 2 also a 90% Cost and Reservation Multiplier on socketed gems."],
["Mageblood (Heavy Belt)","Week 2","Leftmost 4 Magic Utility Flasks constantly apply. Guide: “Mageblood + ~200 div” as the end budget."],
["Ashes of the Stars (Onyx Amulet)","Week 2","+1 to Level of all Skill Gems; +30% to Quality of all Skill Gems; +19 to all Attributes."],
["Death Rush (Amethyst Ring)","Week 1","Recover 4% of Life on Kill and Gain Adrenaline for 3 seconds on Kill, with +23% chaos resistance. Week 3 onward: +1 Maximum Endurance Charges and Recover 5% instead."],
["Progenesis (Amethyst Flask)","Week 3","When Hit during effect, 25% of Life loss from Damage taken occurs over 4 seconds instead."],
["The Writhing Jar (Hallowed Hybrid Flask)","God Tier","Instant Recovery; 2 Enemy Writhing Worms escape the Flask when used."],
["Forbidden Flame + Forbidden Flesh, Glorious Vanity, Stormshroud, Impossible Escape","Week 1","See the Tree section."],
["Watcher’s Eye, The Light of Meaning","Week 2","See the Tree section."]])}
<p>Glorious Vanity: Maxroll’s Scion version uses it as “Doryani” for the Corrupted Soul keystone and says the seed “needs to say Doryani.” Which seeds are good and affordable in 3.30 isn’t researched here.</p>
<h3>Rare gear by set</h3>
{tbl(["Slot","Day 1","Week 1","Week 2–3 and God Tier"],[
["Weapon","Karui Chopper: 22–50 physical, 13–213 lightning, 16% attack speed","Vaal Axe: 56% physical, 47–81 added physical, 20% attack speed, 25% Maim","Same axe in Week 2. Week 3: 270% physical, 39–81 added, 24% attack speed. God Tier: 316% physical, 43–90 added, 30% attack speed, culling against Bleeding enemies"],
["Body armour","Lordly Plate with no life mods, +19% chaos","Royal Plate (Eater): +1% maximum resistances, +454 armour, 140% armour, 8% additional Physical Damage Reduction","Week 2: same. Week 3: +2% maximum resistances, +472 armour, 11% Fortify chance. God Tier: 10% Fortify chance, +536 armour, 150% armour"],
["Gloves","Steelscale Gauntlets with added physical and fire","Leviathan Gauntlets (Eater): 33% chance to ignore Physical Damage Reduction, 93% armour, +126 life","Leviathan Gauntlets: 25% chance to Impale, 15% attack speed, 98% armour, +87 life"],
["Boots","Hydrascale Boots, 30% movement speed","Leviathan Greaves (Eater): 4% physical as extra chaos, 5% damage per Endurance Charge, +113 life","Leviathan Greaves: 5% action speed, 5% physical as extra chaos, +88 life. God Tier: 11% increased Rallying Cry buff effect"],
["Belt","Rustic Sash: 20% global physical damage","Stygian Vise: +142 life, +58 intelligence, +32% chaos","Mageblood"],
["Amulet","Turquoise: added physical, life regeneration","Turquoise: +123 life, resists","Ashes of the Stars"],
["Rings","Two-Stone; Amethyst with +19% chaos","Death Rush; Amethyst rare with +66 life, +29% chaos","Death Rush; Amethyst rare. God Tier: +40% chaos and 1–34 added lightning"],
["Helmet","Lacquered Helmet, +120 life","Echoes of Creation","Echoes of Creation"],
["Weapon swap","Cedar Tower Shield with +1 to Level of Socketed Melee Gems","Same","Same"]])}
<h3>Flasks</h3>
<p>Day 1: Divine Life “Alleviation” (immunity to bleeding and corrupted blood), Granite “Hare”, Silver “Abalone” (armour), Quicksilver “Hare”, and an Enduring Divine Mana “Convection”. Week 1: Seething Divine Life “Alleviation”, Ruby “Craft”, Granite “Kakapo” (curse effect), Sapphire “Tortoise” (armour), Topaz “Lynx”. Weeks 2–3 and God Tier: with Mageblood the four utility flasks are a Granite or Basalt “Tenaciousness” (stun avoidance), Sapphire “Bog Moss” (shock avoidance), Topaz “Owl” (curse effect) and Ruby “Armadillo” (armour), all with 25% increased effect. The life flask is Progenesis (Week 3) or The Writhing Jar (God Tier).</p>
<ul class="checklist" data-group="uniques">
<li><label><input type="checkbox" id="u-ax"><span>A good two-handed axe (Karui Chopper or Vaal Axe base)</span></label></li>
<li><label><input type="checkbox" id="u-res"><span>Resists capped at 75% and chaos resistance well above 0 for the Echoes self-hit</span></label></li>
<li><label><input type="checkbox" id="u-eater"><span>Eater of Worlds gloves, boots and a no-life-mod chest with 8% additional physical damage reduction</span></label></li>
<li><label><input type="checkbox" id="u-gv"><span>Glorious Vanity (Doryani) and Divine Shield allocated before Echoes</span></label></li>
<li><label><input type="checkbox" id="u-echo"><span>Echoes of Creation (only after the full setup)</span></label></li>
<li><label><input type="checkbox" id="u-mb"><span>Mageblood</span></label></li>
<li><label><input type="checkbox" id="u-ashes"><span>Ashes of the Stars</span></label></li>
</ul>\'\'\'}

''')
# endgame
region('endgame={"id":"endgame"','respec={"id":"respec"','''endgame={"id":"endgame","title":"Endgame, Ubers and farming","html":f\'\'\'
<h3>What the sources say about bossing</h3>
<ul>
<li>{T329} Guide: Ubers, Wave 15 Simulacrum, juiced T16s and Nightmare Maps; “Facetanks Uber Shaper beam with regen”; farmed Uber Sirus and Uber Uber Elder; “Eater is particularly nasty”; “Ubers can absolutely still kill you.”</li>
<li>ImExile’s Mobalytics page links a video, “Eater and exarch run in sub 5 hours from level 1 (3.27)” ({a("https://youtu.be/ySYb3_uen5k","YouTube")}).</li>
<li>Counter-evidence (from my earlier notes): alkaizer’s 3.28 guide says it “doesn’t scale that well into Uber content” and “gets outscaled with heavy investment.”</li>
<li>Maxroll’s Earthshatter guide (updated 11 November 2026) is for a Scion Facebreaker Luminary with a mercenary, and says it can “instantly phase Pinnacle bosses.” That’s a different build, so it says nothing about Berserker.</li>
</ul>
<h3>Farming (the guide’s strategy)</h3>
<p>{T329} The author’s pros list: “Can farm Nightmare Map boss fragments surprisingly early. I started around day 3 and was making 20+ div/hour, which got me a week 1 mageblood for 240 divines.” His video ({a("https://youtu.be/1gB0NgakUOs","YouTube")}) has this summary, which I couldn’t audit beyond the text:</p>
{rq("TL;DW - Dextral/Sinistral/Interference/2x Sac frag. Any nm map (mods don't matter). Run Ziggurat or Abomination depending on fragment prices. I usually do Ziggurat. Boss rush. Quant nodes on atlas. Get devour/blazing frags and sell.")}
<p>{T330} <strong>This farm is probably broken or changed.</strong> Quoted from the notes:</p>
{q("As a result of Atziri's relocation, Sacrifice and Mortal Fragments have been removed. Existing Mortal Fragments will be converted to Royal Visages upon logging in, while Sacrifice Fragments will remain but have no functionality.")}
{q("Shaper, Elder and Conqueror Fragments no longer grant increased Item Quantity to Maps, and will no longer be consumed when used along with a Map.")}
{q("Item Rarity values on Nightmare and Originator-influenced Map modifiers that specifically augment Item Rarity have been lowered by approximately 40-50%.")}
{q("Replaced Item Quantity on Map Modifiers with Atlas Drops at the same values. This change affects pre-existing items.")}
<p>The “2x Sac frag” and “Quant nodes” pieces of the summary don’t work as written. Treat the 20–40 div per hour claim and the Week-1 Mageblood plan as <strong>unverified for 3.30</strong>.</p>
<h3>3.30 Atlas basics (official notes)</h3>
<p>Scarabs are gone. Threads replace them: use them at the Map Device to add a league mechanic, up to eight, with rising chances of strong transformative effects. Thread types: Abyss, Bestiary, Betrayal, Blight, Expedition, Incursion, Legion, Ritual, and Ultimatum, plus Frayed Thread. Shaped Regions grant free Threads, so use those first. The Atlas tree is rebuilt (start at the centre, 150 points). With limited time, pick one mechanic you enjoy, path to it from the centre, and take the generic map, pack and currency wheels on the way. The guide gives no 3.30 Atlas advice.</p>
<h3>Map mods to avoid (Maxroll, for the same skill)</h3>
<p>Maxroll’s Earthshatter FAQ says to paste this into the stash search to highlight the maps you can run, and otherwise to avoid: Players have (20-40)% less Cooldown Recovery Rate; Players have 60% less Recovery Rate of Life and Energy Shield; Buffs on Players expire (30-100)% faster; Players have (20-40)% reduced Chance to Block; Players have (20-30)% less Armour; Monsters cannot be Leeched from.</p>
{copy("Maxroll (copied; not tested)",'!te of|rate$|ur$|^buffs|from$')}
<p class="note">The Reddit guide gives no map regex. Map mod wording could change in 3.30, so test the string on your first map stack.</p>
<h3>Covens and Fates</h3>
<p>Do the rites in each area, pick a Fate (each one raises both rewards and difficulty), and empower the boss before you kill it. Viscera from empowered bosses go on your Wickerman. Per the official FAQ (9 November 2026), you have to choose at the last encounter before you’re shown a new set of Fates. No source I read says which Fates suit a slam build.</p>\'\'\'}

''')
# respec
region('respec={"id":"respec"','launch={"id":"launchday"','''respec={"id":"respec","title":"Same-character respec path (Juggernaut or Chieftain)","html":f\'\'\'
<p>{T329} The guide’s own answer to the ceiling is to “save currency toward transitioning into something with more endgame scaling like a Strength Stacker Juggernaut or a Chieftain build.” Both are Marauder ascendancies, so in principle you stay on the same character: change ascendancy at the Labyrinth, respec the tree and rebuy gear. Don’t treat this as a plan yet; here’s what is and isn’t known.</p>
<ul>
<li><strong>Cost of removing Berserker:</strong> Maxroll’s Ascendant → Luminary instructions say a full ascendancy respec costs “5 Per Ascendancy Node” in respec points or Orbs of Regret. Eight nodes is <strong>40 points</strong>. That’s Maxroll’s case; the Reddit author doesn’t describe the mechanics. Check in game before relying on it.</li>
<li><strong>No target build is documented here.</strong> The post links no PoB for a Strength-stacker Juggernaut or a Chieftain. Mobalytics lists “Brutus Of Divine Judgment Jugg - Str/Accuracy Stacker,” updated 10 November 2026, in its sidebar; I saw only the title and haven’t read or audited it.</li>
<li><strong>Chieftain:</strong> {T330} Tasalio’s fire-to-other-resistance conversion is now 25% (was 50%), and the minor nodes toward Tasalio and Valako give +10% fire resistance (was 15%). Check any Chieftain plan against that. No Juggernaut line exists in the notes.</li>
<li>Most of your investment wouldn’t carry: Earthshatter, Echoes and the warcry setup are Berserker-specific. Mageblood itself would.</li>
</ul>\'\'\'}

''')
# sources
region('sources={"id":"sources"','gaps={"id":"gaps"','''sources={"id":"sources","title":"Sources","html":'<div class="sources">'+''.join([
 src(GUIDE,"Library_IT_guy — Earthshatter Berserker, League Start to Ubers","Reddit · 3.29 · updated 31 Aug 2026"),
 src(POB,"Reddit PoB (5 sets)","pobb.in · Day 1, Week 1, Week 2, Week 3, God Tier"),
 src(IMX,"imexile — Earthshatter Berserker Slams","Mobalytics · 3.29 text, 3.28 tag · updated 24 Jul 2026"),
 src(IMXPOB,"imexile PoB (leveling tabs, notes)","pobb.in · tree 3.28"),
 src(MAXR,"Maxroll — Facebreaker Luminary League Starter","Earthshatter slam, Scion · updated 11 Nov 2026"),
 src(NOTES,"Official 3.30.0 patch notes","pathofexile.com · 10 Nov 2026"),
 src(GEMSPOST,"New and Changed Gems in 3.30","pathofexile.com · 10 Nov 2026"),
 src(FAQ,"Covens of Umbra FAQ","pathofexile.com · 9 Nov 2026"),
 src("https://github.com/HeartofPhos/exile-leveling","Exile Leveling route + gem tables (3.29)","GitHub"),
 src("https://poe.re/vendor","poe.re vendor regex","OutputString.ts"),
 src("https://poe.ninja/poe1/builds/allflame","poe.ninja Allflame builds","3.29 snapshot, 10 Nov 2026"),
 src("https://mobalytics.gg/poe/builds/alkaizer-earthshatter-berserker-live","alkaizer — Earthshatter Berserker","Mobalytics · 3.28 · counter-evidence, from earlier notes"),
 ])+'</div>'}

''')
# gaps
region('gaps={"id":"gaps"','fast_extra_list=fast_extra','''gaps={"id":"gaps","title":"Gaps: what this page can’t tell you","html":\'\'\'
<ul>
<li><strong>No 3.30 PoB or guide for Berserker.</strong> The newest build data is the 3.29 Reddit PoB (updated 31 August). A guide updated 11 November exists on Maxroll, but for a Scion Luminary with a mercenary, not Berserker.</li>
<li><strong>No act-by-act plan in the guide.</strong> The author says he plans “a more detailed leveling section” and asks for a Berserker Sunder leveling PoB. The links, quest sources and routes here are ImExile (3.29) plus Exile Leveling.</li>
<li><strong>When to swap to Earthshatter isn’t stated by the Reddit guide.</strong> This page follows Maxroll (after Kitava, with 20% quality). The Reddit Day-1 PoB runs Earthshatter at level 17 and 4% quality, which conflicts.</li>
<li><strong>No leveling trees</strong> in the Reddit PoB. ImExile’s are 3.28 data.</li>
<li><strong>Guide numbers and PoB stats disagree</strong> (123M vs 31.2M; 64K vs 53.6K EHP).</li>
<li><strong>The author’s large cluster is unfinished</strong>: his update says he “ran out of time” on Large Cluster configurations and Impale Mastery options.</li>
<li><strong>The farming strategy can’t be audited</strong> (video) and probably no longer works as described.</li>
<li><strong>Prices</strong> for any stage; level-38 gem prices; whether the Amethyst Ring change touches Death Rush.</li>
<li><strong>Full Fates and Grim Fates pool</strong> isn’t public.</li>
<li><strong>Doryani seeds</strong> and where to buy them in 3.30.</li>
<li><strong>Cluster alignment fix</strong> may change which nodes your Large socket reaches.</li>
<li><strong>Bandit:</strong> sources disagree (Alira early vs the PoB’s “None”/“Eramir”), and switching mechanics are unverified.</li>
<li><strong>Crafting guides</strong> mentioned in the post aren’t in the PoB notes; the axe crafting video was “coming soon.”</li>
<li><strong>Respec target</strong> (Juggernaut or Chieftain) has no build linked here.</li>
<li><strong>Lab order and timing</strong> aren’t given by the guide.</li>
</ul>\'\'\'}

''')
rep('"Earthshatter at 20% quality, the four-warcry group','"Earthshatter at 20% quality, the four-warcry group') if False else None
open('es_data.py','w',encoding='utf8').write(p)
print('ok3')
