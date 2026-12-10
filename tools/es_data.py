"""STALE campaign strings as of 13 Nov 2026 afternoon. The live campaign plan is in builds/earthshatter-berserker.json (new Library_IT_guy PoB). Do not run this over that JSON without porting those edits first."""
# -*- coding: utf-8 -*-
import json,re
from es_lib import *
from acts_es import ACTS
GUIDE="https://www.reddit.com/r/PathOfExileBuilds/comments/1vyxryl/329_earthshatter_berserker_new_player_friendly/"
POB="https://pobb.in/teCPY7qKHCed"
POB_OLD="https://pobb.in/Xn034Q4daDQC"
IMX="https://mobalytics.gg/poe/builds/imexile-earthshatter-berserker-slams"
IMXPOB="https://pobb.in/EYzf3BsJemAt"
MAXR="https://maxroll.gg/poe/build-guides/facebreaker-luminary-league-starter"
NOTES="https://www.pathofexile.com/forum/view-thread/4013680"
GEMSPOST="https://www.pathofexile.com/forum/view-thread/4013898"
FAQ="https://www.pathofexile.com/forum/view-thread/4013527"
AOEAH="https://pobb.in/CVRNN6PF4yyj"
RC="Library_IT_guy, r/PathOfExileBuilds, 26 Aug 2026 (updated 31 Aug 2026)"

_NAMES=["Ground Slam","Ruthless","Chance to Bleed","Momentum","Sunder","Earthshatter","Leap Slam","Faster Attacks","Intimidating Cry","Enduring Cry","Shield Charge","Decoy Totem","Blood and Sand","Frostblink","Blood Rage","Herald of Ash","Seismic Cry","Herald of Purity","Flesh and Stone","Molten Shell","Melee Physical Damage","Close Combat","Cruelty","Lifetap","Rallying Cry","Infernal Cry","Battlemage's Cry","Autoexertion","Vulnerability","Pride","Fortify","Pulverise","Urgent Orders","Concentrated Effect","Berserk","Overexertion","Brutality","Fist of War","Cast when Damage Taken","Summon Flame Golem"]
def _band(lo,hi): return ", ".join(n.replace("'","’")+" ("+str(lvl(n))+")" for n in _NAMES if lo<=lvl(n)<=hi)
GEMPRICE_TEXT=("By the gem’s starting level (from the Exile Leveling tables): <strong>levels 28–33 (Orb of Alteration):</strong> "+_band(28,33)+". <strong>Levels 34–37 (Orb of Alchemy):</strong> "+_band(34,37)+". <strong>Level 38 and up:</strong> "+_band(38,99)+". The notes state no price for level 38 and up, so check those at the Act 4 vendors. Gems below level 28 aren’t mentioned.")
def rq(t): return q(t,RC)
T329='<span class="tag-329">3.29</span>'; T330='<span class="tag-330">3.30</span>'

start={"id":"start","title":"How to use this guide","html":f'''
<p>This is your main-build page, for league start and the first weeks of mapping. It doesn’t replace the guide or Path of Building. Build data comes from {a(GUIDE,"Library_IT_guy’s Reddit guide")} “[3.29] Earthshatter Berserker – New Player Friendly! | League Start to Ubers” (posted 26 August 2026, updated 31 August 2026 with a “Final God Tier variant”) and its five-set PoB. It’s checked against the official 3.30.0 notes.</p>
<p>{T329} marks guide or PoB material. {T330} marks lines quoted from the official notes. Where the guide is silent (leveling links, act order, bandit, lab timing, regexes, prices) this page fills the gap from other sources and says which one. Leveling gems and their sources come from ImExile’s {a(IMX,"Mobalytics guide")} (3.29 text, 3.28 tag) and {a("https://github.com/HeartofPhos/exile-leveling","Exile Leveling")} quest and vendor tables for a Marauder. “Our suggestion” means no source says it.</p>
<p>The PoB has five sets, each with its own tree, gems, items and config: <strong>Day 1 (Lv 75)</strong>, <strong>Week 1 – Cluster + Echoes (Lv 96)</strong>, <strong>Week 2 – Mageblood + Impale swap (Lv 98)</strong>, <strong>Week 3 – Level 100 MinMax</strong>, and <strong>God Tier</strong>. (The post itself describes four snapshots plus the God Tier variant added 31 August.) In PoB switch sets from the dropdowns in the Tree, Skills, Items and Config tabs.</p>
<p class="copy-row"><span>Reddit PoB (5 sets):</span><code>{POB}</code><button class="btn btn-gold" type="button" data-copy="{POB}">Copy link</button><a class="btn" href="{POB}" target="_blank" rel="noopener">Open</a></p>
<p class="note">Search snippets of the same post still show the original PoB {POB_OLD} (four snapshots). This page uses the five-set PoB, which adds “God Tier.” The same post also links the PoB on {a("https://maxroll.gg/poe/pob/ycfcql0i","Maxroll")} and {a("https://pob.codes/b/teCPY7qKHCe","pob.codes")}. ImExile’s PoB with leveling tabs (1–20, Normal Lab, Cruel Lab, Maps…): {a(IMXPOB)}.</p>'''}

why={"id":"why","title":"Why Earthshatter Berserker","html":f'''
<p>Your profile: softcore, limited playtime, about 2k hours. You want one character that is strong “all the way” and can do most content, Ubers included. On 12 November 2026 you made this your <strong>main build</strong>: you’ll play mostly on launch night and the days right after (and much less once GTA is out), so a smooth, tanky first night and weekend matters more than an Uber ceiling. Boneshatter Juggernaut is now the backup (see “Earthshatter vs Boneshatter Juggernaut”) and Penance Brand Elementalist the alternative. The comparison with the best guide alternatives is in the next section.</p>
<div class="verdict"><span class="verdict-dot"></span><div><p class="verdict-title">3.30 audit: GREEN, about 85% confidence</p><p>Nothing in the official 3.30.0 notes or the New and Changed Gems post names Earthshatter, any warcry, Autoexertion, Echoes of Creation, Mageblood, or any Berserker ascendancy node. The only Berserker line is a bug fix: “Fixed a bug where Berserk Buff had an outdated description.” The real risks are indirect: the guide’s Week-1 Mageblood farm, gear-base changes, and the Fates pool. Separate from the audit: the author says the build has an <strong>investment ceiling</strong> (see below).</p></div></div>
<h3>What the guide promises</h3>
<p>{T329} In the author’s words:</p>
{rq("My take on a classic build: Earthshatter Berserker from league start all the way through Ubers, level 100, and min/max.")}
{rq("Starting Budget: The random crap you pick up in campaign. Ending Budget: Mageblood + ~200 div if you want to absolutely min/max it and buy everything, including a GG 1300+ pDPS axe. Considerably cheaper if you craft your own gear; crafting guides are included.")}
{rq("Clears the atlas and reaches T16s with essentially no starting budget.")}
{rq("One-character-per-league build. Ubers, Wave 15 Simulacrum, juiced T16s, Nightmare Maps, 40/40, etc.")}
{rq("Very tanky and forgiving. Great for hitting level 100 or learning Uber fights because you can survive mistakes. Facetanks Uber Shaper beam with regen.")}
<p>The author’s situation matches yours: “I’m not a racer or a full-time PoE player. I work a fulltime job… most of my playtime is evenings and weekends,” and “I also really hate doing the campaign twice, so whatever I play has to either do everything or allow me to transition to a stronger build on the same character later.”</p>
<p>His listed cons, which matter for a limited-time player:</p>
{rq("Not a zoomer. There are much faster mapping builds.")}
{rq("Earthshatter + 2 manual Warcries + 2 movement skills. The Warcries are extremely fast and mostly amount to tapping them periodically while attacking, but this isn't a one-button build. They're also too powerful to ignore: roughly 25% more damage and 25% more armour.")}
{rq("Tanky does not mean immortal. Ubers can absolutely still kill you. Eater is particularly nasty, although I comfortably farmed Uber Sirus and Uber Uber Elder.")}
{rq("Eventually you hit an investment ceiling. Once you're sitting on Mageblood and genuinely GG rares, there isn't much left to buy. At that point I'd save currency toward transitioning into something with more endgame scaling like a Strength Stacker Juggernaut or a Chieftain build.")}
<p>Other sources agree on the ceiling. ImExile’s Mobalytics page lists “Outscaled by other builds at 30d+ budget” under weaknesses (3.28 Mirage tag). From my earlier notes, alkaizer’s 3.28 Mobalytics guide ({a("https://mobalytics.gg/poe/builds/alkaizer-earthshatter-berserker-live","link")}) says it “doesn’t scale that well into Uber content” and “gets outscaled with heavy investment.” That’s the honest answer to “strong all the way”: it gets you to Ubers (Uber Sirus and Uber Uber Elder per the author), but expect to want a different build for the top. The Penance page documents a DoT-cap path on the same character; this one doesn’t. See “Same-character respec path.”</p>
<h3>Numbers: the guide text and the PoB disagree</h3>
{tbl(["Source","DPS","EHP","Other"],[
["Guide text ("+T329+")","123M conservative (only 2 of 8 spike explosions hit); 339M maximum (8 spikes); “370mill+ dps for single target” with Perforate of Duality and Concentrated Effect","64K, no guard skill","“4k+ recovery per second between Life/ES regen and Leech”"],
["God Tier PoB, stored stats","Total 31.2M; combined 66.0M","53.6K","Life 4,028, ES 646, Armour 68,481, 90% resists (stored), 3.47 attacks per second"]])}
<p class="note">These don’t reconcile and I can’t tell why from the files (the spike and config settings may differ from what was saved). Don’t plan around either as a measured Uber DPS.</p>
<h3>Earthshatter Berserker vs Penance Brand Elementalist</h3>
{tbl(["","Earthshatter Berserker (main)","Penance Brand Elementalist (alternative)"],[
["Style","Melee slam. Earthshatter, 2 manual warcries, 2 movement skills (guide)","Caster; ignite, auto-explode clear, brand for bosses"],
["Campaign","Ground Slam, then Sunder at 12: “will absolutely demolish the campaign” (guide)","Freezing Pulse, Firestorm, Penance Brand in Act 10"],
["Defence","64K EHP and 4k+ recovery per second (guide text); armour-based","Armour, block and Mind over Matter (that page: 78% block, 899K simulated EHP in the DoT-cap PoB)"],
["Starting budget","“The random crap you pick up in campaign”","Budget mapper on Day 1, per that page"],
["Documented top end","Mageblood + ~200 div; the author expects an investment ceiling","Headhunter, then the DoT cap (the guide’s card shows 36M)"],
["Uber evidence in sources","Uber Sirus and Uber Uber Elder farmed; Eater nasty (guide). Counter-evidence: alkaizer 3.28 “outscaled”","No boss-kill claims on that page"],
["3.30 audit","Green, ~85%; nothing direct","Green, ~85%; only the golem-aura nerfs touch it"],
["Biggest 3.30 unknown","The guide’s Week-1 Mageblood farm; Fates pool","Fates pool; Headhunter, cluster and Grace of the Goddess prices"]])}
<h3>When to switch to Penance Brand instead</h3>
<ul>
<li>You keep playing past the first weeks and want a higher Uber ceiling: Penance documents a Headhunter and DoT-cap path on the same character.</li>
<li>Earthshatter goes red on launch day (a Fate, a changed Fate pool, or a missed nerf).</li>
<li>You find melee warcry-juggling tiring and prefer a caster. The tankier Marauder can later ascendancy-swap (see respec path).</li>
</ul>
<h3>Popularity (poe.ninja, previous league)</h3>
<p>{T329} From the poe.ninja Allflame snapshot 1728-20261110-00435 (3.29, softcore trade; Earthshatter main skill, Berserker): <strong>483</strong> characters in the late snapshot and <strong>1,102</strong> in the one labelled week 1. Of the 483: 92 (19%) wore Mageblood, 110 (23%) wore Echoes of Creation and 68 (14%) wore Ashes of the Stars. poe.ninja only lists the main skill, so this is a popularity proxy and not an Uber-kill count.</p>
<h3>Risks</h3>
<ul>
<li><strong>Week-1 Mageblood farm:</strong> likely changed. See Endgame.</li>
<li><strong>Echoes of Creation can kill you:</strong> it makes you take physical damage on each Earthshatter attack. ImExile’s PoB notes and Maxroll both warn about it. See Gear.</li>
<li><strong>Still a 3.29 guide:</strong> no 3.30 PoB, and gem and item prices will differ at a fresh league start.</li>
<li><strong>The ceiling:</strong> the reason Penance Brand is kept as the alternative.</li>
</ul>'''}

# ---------- audit table ----------
def row(cat,what,res): return [cat,what,res]
AUD=[
 row("Main skill and supports","Earthshatter, Sunder, Ground Slam, Lifetap, Melee Physical Damage, Pulverise, Overexertion, Fortify, Fist of War, Brutality, Close Combat, Concentrated Effect, Ruthless, Chance to Bleed, Cruelty, Momentum","Not named in the notes or gems post for players. <strong>Mercenary-only</strong> lines mention Pulverise and Brutality (quoted below); they don’t apply to your character."),
 row("Warcries and buffs","Intimidating Cry, Seismic Cry, Infernal Cry, Battlemage’s Cry, Rallying Cry, Enduring Cry, Autoexertion, Urgent Orders, Vulnerability, Blood Rage, Herald of Ash, Pride","Not named."),
 row("Movement and utility","Leap Slam, Frostblink, Faster Attacks, Shield Charge, Decoy Totem, Blood and Sand, Flesh and Stone, Herald of Purity, Molten Shell, Cast when Damage Taken, Enlighten","Not named."),
 row("Berserk","Week 1 set (boots)","Bug fix only: “Fixed a bug where Berserk Buff had an outdated description.”"),
 row("Summon Flame Golem","Day-1 set only (gem level 11)","Notes: “Golems now grant 15% increased Area of Effect (previously 20%), and Golems now grant 15-24% increased Damage at gem levels 1-20 (previously 20-29%).” Only the Day-1 set has it, so negligible."),
 row("Ascendancy","Crave the Slaughter, Rite of Ruin, War Bringer, Aspect of Carnage, and the minor Physical Damage nodes","Not named. The only Berserker line is the Berserk Buff description fix."),
 row("Keystones","Resolute Technique, Unwavering Stance (Day 1–Week 1), Arsenal of Vengeance, Divine Shield","Not named."),
 row("Notables","Admonisher, Measured Fury, Deep Breaths, Cannibalistic Rite, Bastion Breaker, Martial Experience, Battle Trance, Bloodless, Juggernaut, Soul of Steel, Warrior’s Blood, Born to Fight, Heart of the Warrior, Barbarism, Slaughter, Cleaving, Harvester of Foes, Harpooner, Merciless Skewering, Savagery, Endurance, Stamina, Vigour, Golem’s Blood, Devotion, Sovereignty, Wrecking Ball, Butchery, Prismatic Skin, Diamond Skin, Steadfast, Hearty","Not named. (“Devotion” in the notes is the Hierophant’s Illuminated Devotion, a different node.)"),
 row("Cluster notables","Battle-Hardened, Furious Assault, Master the Fundamentals, Devastator, Feed the Fury, Fuel the Fight, Smite the Weak, Cry Wolf, Warning Call, Lead By Example, Mob Mentality","Not named. A bug fix may touch the socket (see Changes)."),
 row("Uniques and jewels","Echoes of Creation, Mageblood, Ashes of the Stars, Death Rush, Progenesis, The Writhing Jar, Forbidden Flame, Forbidden Flesh, Glorious Vanity (Doryani), Watcher’s Eye, The Light of Meaning, Stormshroud, Impossible Escape, Runegraft of Treachery, Tattoo of the Tukohama Warcaller","Not named (the notes’ “Runegraft of Suffering” line is a different runegraft). <strong>Amethyst Ring</strong> (Death Rush’s base and the rare rings) has a base chaos-resistance nerf (quoted below)."),
 row("Rare gear bases","Karui Chopper, Vaal Axe, Lordly Plate, Royal Plate, Steelscale Gauntlets, Leviathan gloves and boots, Hydrascale Boots, Lacquered Helmet, Royal Burgonet, Onyx and Turquoise amulets, Heavy Belt, Rustic Sash, Stygian Vise, Two-Stone and Amethyst rings, Cedar Tower Shield","Not named except Stygian Vise and Amethyst Ring (quoted below). Item Tier also changes base, quality and link chances for weapons and armour."),
 row("Pantheon","Soul of the Brine King, Soul of Lunaris, Soul of Tukohama","Not named. Divine Vessels now apply a Deified map enchant (quoted under Ascendancy)."),
]
audit={"id":"audit","title":"Everything in the PoB, checked against 3.30","html":f'''
<p>{T329} I decoded all five PoB sets and listed every gem, unique, jewel, keystone, notable, mastery, tattoo and ascendancy node, then searched the full text of the official {a(NOTES,"3.30.0 notes")} and the {a(GEMSPOST,"New and Changed Gems post")} for each name. The tree data is the 3.29.1 export (the 3.30 tree isn’t published as data), so keystone and notable wording is 3.29.</p>
{tbl(["Group","What I checked","Result"],AUD)}
<p><strong>Verdict: green, about 85% confidence.</strong> No direct change to anything the build runs. The 15% covers things I can’t see: the full Fates pool, unannounced hotfixes, unpublished tree changes, and whether the build’s real damage depends on the Week-1 farm and uniques whose prices will differ.</p>
<p class="note">Notes and gems post read on 10–11 November 2026. No 3.30.0a hotfix had been posted when I last checked (morning of 11 November, America/Toronto).</p>'''}

changes={"id":"changes","title":"What 3.30 changed around this build","html":f'''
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
<p>Death Rush and every rare ring in the PoB is an Amethyst Ring. Whether Death Rush’s unique roll changes isn’t stated. Chaos resistance still matters: Day 1 has +19% on body armour and a ring, and the later sets have 29–40% on the rare ring.</p>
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
<p>No Juggernaut line appears in the notes.</p>'''}

STAGES=[
 [a(POB,"Day 1"),"75","Earthshatter from the start of mapping. Rares only: Karui Chopper, Lordly Plate with no life mods, Steelscale Gauntlets, Hydrascale Boots, Lacquered Helmet, Rustic Sash belt, Turquoise amulet, Two-Stone and Amethyst rings. Resolute Technique and Unwavering Stance. 6 ascendancy points. No jewels. Summon Flame Golem.","“The random crap you pick up in campaign” (guide)"],
 [a(POB,"Week 1 – Cluster + Echoes"),"96","Large and two medium cluster jewels, Forbidden Flame and Flesh, Glorious Vanity (Doryani, seed 2859), Echoes of Creation helmet (without the 90% multiplier yet), Death Rush, Eater of Worlds gloves, boots and body armour, Stygian Vise belt, Arsenal of Vengeance and Divine Shield. 8 ascendancy points with Aspect of Carnage.","“Optimized pre-Mageblood” (guide). No price given"],
 [a(POB,"Week 2 – Mageblood + Impale swap"),"98","Mageblood replaces the belt and its four utility flasks (all with 25% increased effect). Ashes of the Stars, Watcher’s Eye, The Light of Meaning, 10 Tukohama tattoos, Impale gloves (25% chance to Impale), Echoes now with the 90% multiplier, Enlighten with Pride. Unwavering Stance dropped.","“Mageblood transition” (guide); the author’s week-1 Mageblood “for 240 divines” (3.29 price)"],
 [a(POB,"Week 3 – Level 100 MinMax"),"100","A 270% physical Vaal Axe (Blood Butcher), Progenesis flask, Death Rush with +1 maximum Endurance Charge, Close Combat replaces Fortify, Impale Mastery, 13 tattoos, Watcher’s Eye with 25% Impale chance.","“Level 100 / min-maxed” (guide)"],
 [a(POB,"God Tier"),"—","Final variant: a 316% physical Vaal Axe (Sol Gnash) with culling against bleeding enemies, The Writhing Jar, a large cluster with Feed the Fury, Glorious Vanity seed 1135 (“cannot be Maimed”), <strong>Concentrated Effect for Ubers, Pulverise for mapping</strong> (guide).","“Mageblood + ~200 div if you want to absolutely min/max it… GG 1300+ pDPS axe” (guide)"],
]
stages={"id":"stages","title":"Progression stages","html":f'''
<p>{T329} These are the guide’s five PoB sets in order; contents come from the PoB, and the “Char level” is the level saved in each tree set. <strong>The guide gives no chaos or divine prices for any stage except its start and end budgets and the week-1 Mageblood remark</strong>, and 3.29 prices won’t carry to a fresh league. The stored PoB stats are only for the God Tier set.</p>
{tbl(["Stage","Char level in PoB","What changes","Budget words, per the guide"],STAGES)}
<p>The post says it includes crafting guides for early-game armour and endgame “GG” axes, plus a Week-1 Mageblood farming video ({a("https://youtu.be/1gB0NgakUOs","YouTube")}). It adds that its God Tier update has “crafting video coming soon.” The PoB’s notes box is empty, so I couldn’t read any crafting guide; they’re presumably in the video or comments.</p>'''}

# ---------- vendor regex ----------
regex_note=f'The first string is copied exactly from ImExile’s Mobalytics page (“regex for links”). I regenerated it with the open-source <a href="https://poe.re/vendor" target="_blank" rel="noopener">poe.re</a> generator code (<span class="mono" style="border:0;background:none;padding:0">OutputString.ts</span>), run locally, and it matched character for character with these options: 3-link red-red-any and red-green-blue, 2-link red-red and green-red, and movement speed 10% and 15%. The other strings in the table were generated the same way, except the last one, which is copied from the notes box of ImExile’s PoB. Weapon-type strings come from the same generator; I haven’t tested them in game. The Reddit guide has no vendor regex.'
regex={"note":regex_note,"rows":[
 ["ImExile’s leveling string (copied from his guide)",r"r-r-|-r-r|r-.-r|:.*(?=\S*r)(?=\S*g)(?=\S*b)|r-r|g-r|r-g|Runn|rint"],
 ["3-link with 2 reds + MS boots (poe.re)",r"r-r-|-r-r|r-.-r|Runn|rint"],
 ["4-link, 3 red 1 green (Ground Slam / Sunder + Momentum)",r"ts:.+(?=(\S*r){3})(\S*g){1}"],
 ["4-link, all red",r"ts:.+(\S*r){4}"],
 ["5-link, 4 red 1 green",r"ts:.+(?=(\S*r){4})(\S*g){1}"],
 ["5-link, all red",r"ts:.+(\S*r){5}"],
 ["Any 4-link",r"-\w-.-"],
 ["Any 5-link",r"(-\w){4}"],
 ["MS boots 10% or 15%","Runn|rint"],
 ["Axes (poe.re weapon base)",r"s:.+ax"],
 ["Axes or maces (poe.re weapon base)",r"s:.+(mac|ax)"],
 ["ImExile’s PoB notes: “regex for lvling” (copied)",r"-[rgb]-.-|r-r-|-r-r|r-.-r|r-r|g-r|r-g|nne|g-g-r"],
]}
lev_intro=f'''<p id="checkpoints"><span class="tag-329">3.29</span> Play this act by act on a second monitor. Tick a line when you finish it; ticks are saved in this browser under this build only. Use <strong>I’m in Act</strong> to jump to and highlight your current act. Completed acts collapse on their own. Gear checkpoints (buy, leave) sit inside Acts 3, 5, 8 and 10, and the early-maps card is at the end of Act 10.</p>
<p><strong>What the guide gives and doesn’t.</strong> The Reddit post gives the PoB sets and one leveling line: “Ground Slam until level 12, then Sunder. Sunder will absolutely demolish the campaign.” <strong>It has no act-by-act plan.</strong> The link plan below is ImExile’s 3.29 Mobalytics leveling tabs (1–20, Normal Lab, Cruel Lab) plus the Reddit PoB’s endgame gems. Each gem’s Marauder quest or vendor source and level come from Exile Leveling’s tables. Zone order and quest hand-ins follow the Exile Leveling league-start route (the same one as the Penance page).</p>
<p><span class="tag-330">3.30</span> The notes don’t rewrite the campaign zone order, but they add Covens and Fates. Do rites, commit a Fate, and empower the area boss before you kill it. Gem vendor prices changed (see Changes).</p>
<p><span class="tag-330">3.30</span> <strong>3.30-dated cross-check (not used to rewrite the plan below).</strong> bananananna’s Sunder Berserker leveling sheet (last updated 10 November 2026; the author writes “PATCHNOTES look good!”) has a PoB with a gem set after each boss from Hillock through Malachai: <a href="https://pobb.in/3w71EwxJJwbR" target="_blank" rel="noopener">pobb.in/3w71EwxJJwbR</a>, sheet at <a href="https://docs.google.com/spreadsheets/d/1ClUgptA1BTg-yvMnYq9yhm3afzxq7I348JeOFuFilcE/" target="_blank" rel="noopener">Google Sheets</a>. It also says Ground Slam to 12, then Sunder, and mules Momentum from a Ranger, the same as this page. It keeps Sunder as the endgame skill instead of Earthshatter, so use it for leveling only. Dale and Dale’s “The BEST Leaguestarter of ALL TIME! (3.30)” video has a level-40 Berserker PoB with Sunder and Earthshatter gem sets: <a href="https://maxroll.gg/poe/pob/lx126g0g" target="_blank" rel="noopener">maxroll.gg/poe/pob/lx126g0g</a>. I read the PoB listing, not the video.</p>
<p><span class="tag-330">3.30</span> <strong>3.30-dated cross-check (not used to rewrite the plan below).</strong> bananananna’s Sunder Berserker leveling sheet (last updated 10 November 2026; the author writes “PATCHNOTES look good!”) has a PoB with a gem set after each boss from Hillock through Malachai: <a href="https://pobb.in/3w71EwxJJwbR" target="_blank" rel="noopener">pobb.in/3w71EwxJJwbR</a>, sheet at <a href="https://docs.google.com/spreadsheets/d/1ClUgptA1BTg-yvMnYq9yhm3afzxq7I348JeOFuFilcE/" target="_blank" rel="noopener">Google Sheets</a>. It also says Ground Slam to 12, then Sunder, and mules Momentum from a Ranger, the same as this page. It keeps Sunder as the endgame skill instead of Earthshatter, so use it for leveling only. Dale and Dale’s “The BEST Leaguestarter of ALL TIME! (3.30)” video has a level-40 Berserker PoB with Sunder and Earthshatter gem sets: <a href="https://maxroll.gg/poe/pob/lx126g0g" target="_blank" rel="noopener">maxroll.gg/poe/pob/lx126g0g</a>. I read the PoB listing, not the video.</p>
<p>Socket colours: red = strength, green = dexterity, blue = intelligence. This build is almost all red; green is Momentum, Faster Attacks and Close Combat, and blue is Frostblink and Concentrated Effect.</p>
<div class="callout info"><p class="lead">Anti over-leveling</p><p>Stay on the route. Don’t farm extra zones for experience or loot. Maxroll’s Earthshatter guide swaps to Earthshatter on killing Kitava in Act 10, so you stay on Sunder for the whole campaign. The Reddit guide doesn’t state a swap point.</p></div>'''

fast_extra=[
 ["ef1","Ground Slam until level 12, then <strong>Sunder</strong> (guide). Sunder stays your main skill through Act 10, then Earthshatter takes over for maps."],
 ["ef2","Sunder is great in linear zones and lets you hit from range (Maxroll). Use Intimidating Cry only on bosses and tanky rares (ImExile). Don’t Leap Slam between the cry and your next two attacks until you have the Warcry Mastery “Warcries cannot Exert Travel Skills” (Maxroll; it’s in the Day-1 PoB tree)."],
 ["ef3","Movement: Leap Slam – Faster Attacks as soon as you have them, movement-speed boots, a Quicksilver flask. Shield Charge on a shield in the weapon swap until Leap Slam (ImExile). Frostblink needs Versatility or just walk."],
 ["ef4","Weapon: two-handed axe. Base order Stone Axe &gt; Jade Chopper &gt; Woodsplitter &gt; Poleaxe &gt; Double Axe &gt; Gilded Axe &gt; Shadow Axe &gt; Jasper Chopper &gt; Headsman Axe &gt; Labrys. Gamble an axe on Faustus once you’re in maps (ImExile)."],
 ["ef5","Sockets are the bottleneck: “MELEE NEEDS A LOT OF SOCKETS, 3 SOCKET IN MOST SLOTS” (ImExile). Mule on a Ranger at league start for 3-links and movement speed, and buy iron rings. Use the vendor strings."],
 ["ef6","Press Blood Rage at the start of each map; leap slam through maps and keep exerts up; spam Earthshatter while you have exerts; use Enduring Cry on bosses to keep endurance charges (ImExile, “How it plays”)."],
 ["ef7","Mana: use an Enduring mana flask from the moment you start maps, or run one fewer auto-warcry, until you have a mana-leech jewel (ImExile’s PoB notes)."],
 ["ef8","Before mapping, get Earthshatter to 20% quality (Maxroll), and level it in the weapon swap before the swap (Maxroll)."],
]

# ---------- after sections ----------
def treerows():
    # name, kind, stats, sets
    return None
KEYS=[["Resolute Technique","Your hits can’t be Evaded. Never deal Critical Strikes.","All 5 sets"],
 ["Unwavering Stance","Cannot Evade enemy Attacks. Cannot be Stunned.","Day 1, Week 1"],
 ["Arsenal of Vengeance","Damaging Retaliation Skills become Usable every sixth Hit from Enemies instead.","Week 1 onward"],
 ["Divine Shield","Cannot Recover Energy Shield to above Armour. 3% of Physical Damage prevented from Hits Recently is Regenerated as Energy Shield per second.","Week 1 onward"]]
NOT=[
 ["Heart of the Warrior","+20 to maximum Life; 10% increased maximum Life; +10 to Strength","All"],
 ["Born to Fight","4% increased Attack Speed; +20 to Strength; 26% increased Physical Damage","All"],
 ["Measured Fury","Warcries Exert 1 additional Attack","All"],
 ["Deep Breaths","35% increased Warcry Cooldown Recovery Rate; Warcry Skills have 40% increased Area of Effect","All"],
 ["Cannibalistic Rite","Attack Skills Cost Life instead of 10% of Mana Cost; 25% increased Cost Efficiency of Attacks","All"],
 ["Battle Trance","+10 to Maximum Rage","All"],
 ["Bloodless","10% increased maximum Life; Enemies Cannot Leech Life From you","All"],
 ["Juggernaut","24% increased Armour; 8% increased maximum Life","All"],
 ["Soul of Steel","+150 to Armour; 30% increased Armour; +1% to all maximum Elemental Resistances","All"],
 ["Warrior’s Blood","Regenerate 1.8% of Life per second; 20% increased Stun Threshold; +20 to Strength","All"],
 ["Barbarism","8% increased maximum Life; +1% to maximum Fire Resistance; +8% to Fire Resistance","All"],
 ["Admonisher", "50% increased Warcry Speed; 15% increased Damage for each time you’ve Warcried Recently", "Day 1, Week 2 onward (not Week 1)"],
 ["Devotion","10% increased maximum Life; 25% increased Effect of Consecrated Ground you create","Week 1 onward"],
 ["Golem’s Blood","10% increased maximum Life; Regenerate 1.6% of Life per second","Week 1 onward"],
 ["Endurance / Stamina / Vigour","+1 to Maximum Endurance Charges each","Week 1 onward"],
 ["Savagery","+1 to Maximum Frenzy Charges","Week 1 onward"],
 ["Harpooner","20% chance to Impale with Two Handed Weapons; 30% increased Effect of Impales on Non-Impaled Enemies; 50% increased Impale Duration","Week 1 onward"],
 ["Merciless Skewering","15% chance to Impale on Hit with Attacks; 12% increased Impale Effect","Week 1 onward"],
 ["Cleaving","30% increased Physical Damage with Axes; 30% increased Damage with Ailments; 15% chance to Intimidate for 4 s on Hit","Week 1, Week 3, God Tier"],
 ["Harvester of Foes","30% increased Physical Damage with Axes; Axe Attacks deal 30% increased Damage with Ailments; 12% increased Impale Effect","Weeks 2–3, God Tier"],
 ["Slaughter", "25% increased Physical Damage with Axes; Axe Attacks deal 25% increased Damage with Ailments; 8% increased Attack Speed with Axes; Gain 1 Rage on Hit with Axes", "Day 1, Weeks 2–3 (not God Tier)"],
 ["Sovereignty","12% increased Mana Reservation Efficiency of Skills; 10% increased effect of Non-Curse Auras from your Skills","Weeks 2–3, God Tier"],
 ["Martial Experience", "30% increased Physical Damage with Two Handed Melee Weapons; Attacks with Two Handed Melee Weapons deal 30% increased Damage with Ailments; 100% increased total Recovery per second from Life Leech; Hits have 30% chance to ignore Enemy Physical Damage Reduction", "Week 1 only"],
 ["Prismatic Skin","+2% to all maximum Elemental Resistances","Day 1, Week 1"],
 ["Bastion Breaker", "30% increased Attack Physical Damage; Hits have 50% chance to ignore Enemy Physical Damage Reduction", "Day 1 only"],
 ["Butchery", "25% increased Physical Damage with Two Handed Melee Weapons; Attacks with Two Handed Melee Weapons deal 25% increased Damage with Ailments; 5% increased Attack Speed with Two Handed Melee Weapons; +20 to Strength", "Day 1 only"],
 ["Wrecking Ball", "Attacks with Two Handed Melee Weapons deal 25% increased Damage with Hits and Ailments; 10% increased Attack Speed with Two Handed Melee Weapons; 40% increased Stun Duration with Two Handed Melee Weapons on Enemies", "Day 1 only"],
 ["Diamond Skin / Steadfast / Hearty", "Diamond Skin +15% to all Elemental Resistances; Steadfast +3 to maximum Fortification and Regenerate 0.1% of Life per second per Fortification; Hearty 15% increased Life Regeneration rate and Regenerate 1.8% of Life per second", "Day 1 only"],
]
MAST=[["Warcry Mastery","Warcries cannot Exert Travel Skills (Day 1); Warcries have a minimum of 10 Power (all)"],
 ["Rage Mastery","Warcries grant 1 Rage per 5 Enemy Power, up to 5"],
 ["Armour Mastery","+1% to all maximum Elemental Resistances if Helmet, Body Armour, Gloves and Boots all have Armour; You take 30% reduced Extra Damage from Critical Strikes (Weeks 1, 2, God Tier)"],
 ["Life Mastery","15% increased maximum Life if there are no Life Modifiers on Equipped Body Armour (so no life on the chest); 10% more Maximum Life if you have at least 6 Life Masteries allocated (Week 1 onward)"],
 ["Mana Mastery","12% increased Mana Reservation Efficiency of Skills"],
 ["Axe Mastery","30% increased Damage while in Blood Stance; 15% increased Area of Effect while in Sand Stance (not Week 3)"],
 ["Two Hand / Fortify / Physical / Protection (Day 1)","40% increased Damage with Hits against Rare and Unique Enemies; Melee Hits Fortify with −3 maximum Fortification; Hits have 50% chance to ignore Enemy Physical Damage Reduction; Elemental Resistances cannot be lowered by Curses"],
 ["Impale Mastery (Week 3)","10% chance on Hitting an Enemy for all Impales on that Enemy to last for an additional Hit"]]
JEW=[["Forbidden Flame + Forbidden Flesh","A Crimson and a Cobalt jewel, each “Allocates Untiring if you have the matching modifier on” the other. Marauder-only and corrupted.","Week 1 onward"],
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
labs={"id":"labs","title":"Ascendancy, labs, bandit, pantheon, tree","html":f'''
<h3>Ascendancy</h3>
<p>{T329} The PoB takes four notables: <strong>Crave the Slaughter</strong> (every Rage grants 1% increased Attack Speed; rage loss starts 2 seconds later), <strong>Rite of Ruin</strong> (lose 0.1% of Life per second per Rage while not losing Rage; 50% increased Rage Effect), <strong>War Bringer</strong> (Warcries Exert twice as many Attacks) and <strong>Aspect of Carnage</strong> (10% increased Damage taken; 40% more Damage). The minors are 2× “Gain 1 Rage on Attack Hit,” one “20% increased Warcry Speed,” and from Week 1 one “5% increased Attack Speed,” each with 10% increased Physical Damage.</p>
{tbl(["Set","Points","Which"],[["Day 1 (Lv 75)","6 (+ the Berserker root)","Crave the Slaughter, Rite of Ruin, War Bringer, 2× Rage on Hit, Warcry Speed"],["Week 1 onward (Lv 96+)","8","Adds Aspect of Carnage and the Attack Speed minor"]])}
<p>The guide doesn’t give a lab order or say which node to take at which lab. <strong>Our suggestion:</strong> take the Day-1 set’s three notables and three minors across Normal, Cruel and Merciless (Crave the Slaughter first), then add Aspect of Carnage and the Attack Speed minor with the last two points when you run Uber Lab. Aspect of Carnage costs you “10% increased Damage taken” for “40% more Damage,” which is why it’s a late pick.</p>
<h3>Lab timing</h3>
<p>The guide and ImExile’s page give no character level or act per lab. This page uses the Exile Leveling route placement:</p>
{tbl(["Lab","When (Exile Leveling route)","Sources give"],[["Normal","Act 4, after Crystal Veins / An Indomitable Spirit","ImExile’s tab “Normal Lab” only"],["Cruel","Act 7, after the Vaal City hand-ins, before the Temple of Decay","ImExile’s tab “Cruel Lab” only"],["Merciless","Act 10, before the Canals and Kitava","Not specified"],["Uber","Not specified","Aspect of Carnage and the Attack Speed minor appear in the 8-point sets (Week 1 onward)"]])}
<h3>Bandit</h3>
<p>The Reddit PoB’s header says bandit “None” (PoB’s kill-all setting), and four sets save the config value “Eramir,” which I couldn’t map to a bandit choice; the God Tier set doesn’t carry the field. ImExile’s PoB note says “Help alira early then respec lategame.” This page’s Act 2 route helps Alira. Neither source says how or when to switch; check in game.</p>
<h3>Pantheon</h3>
<p>The PoB header (God Tier) has <strong>Soul of Lunaris</strong> (major) and <strong>Soul of Tukohama</strong> (minor). The Day-1 set uses Soul of the Brine King as the major god (my read of that set’s config). The guide text doesn’t discuss pantheon. Upgrade with Divine Vessels in Deified maps (3.30 quote under Changes).</p>
<h3>Tree</h3>
<p>{T329} The Reddit PoB’s five trees are on 3.29 data (tree version 3_29): 106 nodes (Day 1), 129, 131, 134, 134 (counts include ascendancy nodes). ImExile’s leveling tabs are tree version 3_28. <strong>The guide has no leveling trees</strong> and the Day-1 tree is a Lv-75 end state, so for levels 1–74 use ImExile’s tabs, then the Day-1 tree. The cluster keystones and notables below are listed from the 3.29.1 tree export.</p>
<h3>Keystones</h3>
{tbl(["Keystone","Effect (3.29.1 data)","In"],KEYS)}
<h3>Notables on the tree</h3>
{tbl(["Notable","Effect (3.29.1 data)","In sets"],NOT)}
<h3>Masteries</h3>
{tbl(["Mastery","Chosen effect"],MAST)}
<h3>Jewels, tattoos, runegraft</h3>
{tbl(["Item","What the PoB has","From"],JEW)}'''}

def gem_src_rows():
    names=["Ground Slam","Ruthless","Chance to Bleed","Momentum","Sunder","Earthshatter","Leap Slam","Faster Attacks","Intimidating Cry","Enduring Cry","Shield Charge","Decoy Totem","Blood and Sand","Frostblink","Blood Rage","Herald of Ash","Seismic Cry","Herald of Purity","Flesh and Stone","Molten Shell","Melee Physical Damage","Close Combat","Cruelty","Lifetap","Rallying Cry","Infernal Cry","Battlemage's Cry","Autoexertion","Vulnerability","Pride","Fortify","Pulverise","Urgent Orders","Concentrated Effect","Berserk","Overexertion","Brutality","Fist of War","Cast when Damage Taken","Enlighten","Summon Flame Golem"]
    rows=[]
    cn={'r':'red','g':'green','b':'blue'}
    for n in names:
        k=gid(n); lv=lvl(n); c=cn[col(n)]
        s=sources(n)
        q=[x for x in s if x[2]=='quest']; v=[x for x in s if x[2]=='vendor']
        if n=="Enlighten": src="Not on any campaign vendor or quest list in the Exile Leveling tables (it’s a drop). Used from Week 2 in the PoB."
        else:
            parts=[]
            if q: parts.append(f"Act {q[0][0]} {q[0][1]}: quest reward ({q[0][3]})")
            if v:
                vv=[x for x in v if x[0]==min(y[0] for y in v)][0]
                parts.append(f"Act {vv[0]} {vv[1]}: vendor ({vv[3]})")
            src="; ".join(parts) if parts else "—"
        price="Orb of Alteration (3.30)" if 28<=lv<=33 else ("Orb of Alchemy (3.30)" if 34<=lv<=37 else "Not stated in the notes")
        rows.append([n.replace("'","’"),str(lv),c,src,price])
    return rows
gems_src=gem_src_rows()
def G6(*n): return " — ".join(n)
gems={"id":"gems","title":"Gem links by stage","html":f'''
<p>{T329} Leveling stages come from ImExile’s Mobalytics tabs (1–20, Normal Lab, Cruel Lab). Endgame stages come straight from the Reddit PoB skill groups (slot names are the PoB’s). Gem levels and quality in the PoB are 17–21 and up to 23%.</p>
<div class="tabs" role="tablist" aria-label="Gem stages">
<button type="button" role="tab" aria-selected="true" aria-controls="gem-lv">Leveling (ImExile)</button>
<button type="button" role="tab" aria-selected="false" aria-controls="gem-d1">Day 1</button>
<button type="button" role="tab" aria-selected="false" aria-controls="gem-w1">Week 1</button>
<button type="button" role="tab" aria-selected="false" aria-controls="gem-w2">Week 2–3</button>
<button type="button" role="tab" aria-selected="false" aria-controls="gem-gt">God Tier</button>
</div>
<div class="gem-panel" id="gem-lv" role="tabpanel"><p class="caption">ImExile’s tabs: 1–20, Normal Lab and Cruel Lab.</p>{gtable([
 ["1–20 main","Ground Slam — Ruthless — Chance to Bleed — Momentum (Sunder replaces Ground Slam at 12)"],
 ["Movement","Leap Slam — Faster Attacks; Shield Charge — Momentum (weapon swap, optional); Frostblink"],
 ["Utility","Decoy Totem; Blood and Sand; Intimidating Cry (burst)"],
 ["Normal Lab main","Ruthless — Sunder — Melee Physical Damage — Cruelty — Close Combat — Fist of War"],
 ["Normal Lab other","Blood and Sand — Herald of Ash; Intimidating Cry; Leap Slam — Faster Attacks — Momentum; Blood Rage; Autoexertion — Intimidating Cry — Seismic Cry"],
 ["Cruel Lab main","Ruthless — Sunder — Melee Physical Damage — Fist of War"],
 ["Cruel Lab other","Autoexertion — Intimidating Cry — Seismic Cry; Molten Shell — Cast when Damage Taken; plus the Normal Lab extras"]])}</div>
<div class="gem-panel" id="gem-d1" role="tabpanel" hidden><p class="caption">Day 1 (Lv 75) skill groups.</p>{gtable([
 ["Body Armour","Earthshatter (lvl 17, 4% quality) — Fortify — Overexertion — Fist of War — Pulverise"],
 ["Gloves","Intimidating Cry — Seismic Cry — Infernal Cry — Autoexertion"],
 ["Boots","Summon Flame Golem — Lifetap — Rallying Cry — Enduring Cry"],
 ["Helmet","Frostblink — Faster Attacks — Leap Slam — Lifetap"],
 ["Weapon 1","Battlemage’s Cry — Blood Rage — Lifetap — Vulnerability"],
 ["Body Armour (second group)","Herald of Purity"]])}</div>
<div class="gem-panel" id="gem-w1" role="tabpanel" hidden><p class="caption">Week 1 (Lv 96): Echoes of Creation helmet.</p>{gtable([
 ["Weapon 1 (main, 6-link)","Earthshatter (lvl 20, 20% quality) — Overexertion — Lifetap — Fortify — Melee Physical Damage — Pulverise"],
 ["Body Armour","Infernal Cry — Vulnerability — Intimidating Cry — Herald of Purity — Battlemage’s Cry — Autoexertion (23% quality on the warcries)"],
 ["Helmet (Echoes)","Seismic Cry — Rallying Cry — Enduring Cry — Urgent Orders"],
 ["Boots","Frostblink — Faster Attacks — Berserk — Leap Slam"],
 ["Gloves","Molten Shell (switched off in the PoB) — Cast when Damage Taken — Blood and Sand — Flesh and Stone"]])}</div>
<div class="gem-panel" id="gem-w2" role="tabpanel" hidden><p class="caption">Week 2 (Lv 98) and Week 3 (Lv 100). Differences are noted.</p>{gtable([
 ["Weapon 1 (main)","Earthshatter — Overexertion — Lifetap — Fortify (Week 2) or Close Combat (Week 3) — Pulverise — Melee Physical Damage"],
 ["Body Armour","Infernal Cry — Vulnerability — Intimidating Cry — Molten Shell (switched off in the PoB) — Battlemage’s Cry — Autoexertion"],
 ["Helmet (Echoes, 90% reservation multiplier)","Herald of Purity — Flesh and Stone — Enlighten (lvl 4) — Pride"],
 ["Gloves","Seismic Cry — Lifetap — Urgent Orders — Rallying Cry"],
 ["Boots","Week 2: Berserk — Frostblink — Blood and Sand — Leap Slam. Week 3: Faster Attacks — Frostblink — Blood and Sand — Leap Slam"]])}</div>
<div class="gem-panel" id="gem-gt" role="tabpanel" hidden><p class="caption">God Tier. “Conc Effect for Ubers, Pulverise for mapping” (guide).</p>{gtable([
 ["Weapon 1 (main, 6-link)","Earthshatter — Lifetap — Melee Physical Damage — Concentrated Effect — Overexertion — Brutality"],
 ["Body Armour","Battlemage’s Cry — Intimidating Cry — Autoexertion — Infernal Cry — Vulnerability — Molten Shell (lvl 3, switched off)"],
 ["Helmet (Echoes)","Herald of Purity — Flesh and Stone — Enlighten — Pride"],
 ["Gloves","Seismic Cry — Lifetap — Urgent Orders — Rallying Cry"],
 ["Boots","Faster Attacks — Frostblink — Leap Slam — Blood and Sand"]])}</div>
<h3>Where to get each gem (Marauder)</h3>
<p>Sources and levels are from the Exile Leveling quest and vendor tables (3.29). “Vendor” sources unlock after the quest. Prices are the 3.30 lines quoted under Changes; “not stated” means the notes don’t give one, so check the vendor.</p>
{tbl(["Gem","Level","Colour","Earliest source","3.30 vendor price"],gems_src)}'''}

gear={"id":"gear","title":"Endgame uniques, flasks, jewels","html":f'''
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
</ul>'''}

endgame={"id":"endgame","title":"Endgame, Ubers and farming","html":f'''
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
<p>Do the rites in each area, pick a Fate (each one raises both rewards and difficulty), and empower the boss before you kill it. Viscera from empowered bosses go on your Wickerman. Per the official FAQ (9 November 2026), you have to choose at the last encounter before you’re shown a new set of Fates. No source I read says which Fates suit a slam build.</p>'''}

respec={"id":"respec","title":"Same-character respec path (Juggernaut or Chieftain)","html":f'''
<p>{T329} The guide’s own answer to the ceiling is to “save currency toward transitioning into something with more endgame scaling like a Strength Stacker Juggernaut or a Chieftain build.” Both are Marauder ascendancies, so in principle you stay on the same character: change ascendancy at the Labyrinth, respec the tree and rebuy gear. Don’t treat this as a plan yet; here’s what is and isn’t known.</p>
<ul>
<li><strong>Cost of removing Berserker:</strong> Maxroll’s Ascendant → Luminary instructions say a full ascendancy respec costs “5 Per Ascendancy Node” in respec points or Orbs of Regret. Eight nodes is <strong>40 points</strong>. That’s Maxroll’s case; the Reddit author doesn’t describe the mechanics. Check in game before relying on it.</li>
<li><strong>No target build is documented here.</strong> The post links no PoB for a Strength-stacker Juggernaut or a Chieftain. Mobalytics lists “Brutus Of Divine Judgment Jugg - Str/Accuracy Stacker,” updated 10 November 2026, in its sidebar; I saw only the title and haven’t read or audited it.</li>
<li><strong>Chieftain:</strong> {T330} Tasalio’s fire-to-other-resistance conversion is now 25% (was 50%), and the minor nodes toward Tasalio and Valako give +10% fire resistance (was 15%). Check any Chieftain plan against that. No Juggernaut line exists in the notes.</li>
<li>Most of your investment wouldn’t carry: Earthshatter, Echoes and the warcry setup are Berserker-specific. Mageblood itself would.</li>
</ul>'''}

launch={"id":"launchday","title":"Check on launch day","html":f'''
<p>Written 11 November 2026, America/Toronto. Run through this before your first session. Ticks are saved in this browser only.</p>
<p><button class="btn btn-ghost" type="button" id="reset-progress">Clear this build’s checked steps</button></p>
{checklist("launch",[
("l1","Fates and Grim Fates list: read the full pool (pathofexile.com/covens, poewiki, poedb). Look for any armour, physical reduction, leech, stun or warcry-cooldown penalty, ailment or extra boss life. That is the main thing that could turn the audit red."),
("l2",f'Reddit guide: open the {a(GUIDE,"post")} and its comments. Is there a 3.30 version, a changed tree, or a PoB with leveling trees? Prefer the author’s new version over this page.'),
("l3","A 3.30 PoB: once Path of Building Community ships 3.30 data, re-import the Reddit PoB. Check that the large cluster at socket 55190 still allocates what the sets expect (the Templar/Marauder alignment fix) and compare stats."),
("l4","Launch hour: Friday 13 November 2026, 2:00 PM ET (11:00 AM PT), per the official X post. Check pathofexile.com/covens for delays."),
("l5","Gem prices: at Petarus and Vanja in Act 4, check what level-38 gems (Overexertion, Fist of War, Brutality, Cast when Damage Taken) cost. The notes only state prices for level 28–37."),
("l6","Farming: don’t plan on the guide’s Nightmare-map fragment farm until someone confirms it still works. See Endgame."),
("l7","Create a Marauder. Paste ImExile’s vendor string. Ground Slam and Ruthless from Enemy at the Gate. Sunder at level 12."),
("l8","Bandit: this page helps Alira. Labs: Normal in Act 4, Cruel in Act 7, Merciless in Act 10. Berserker nodes: Crave the Slaughter first."),
("l9","After Kitava: swap to Earthshatter, get it to 20% quality, recap resists for −60%, get an Enduring mana flask, and save a map regex."),
("l10","Don’t wear Echoes of Creation until you have the Doryani jewel, Divine Shield, a chest with 8% additional physical damage reduction, and good armour and chaos resistance."),
])}'''}

def src(u,t,s): return f'<a class="source-card" href="{u}" target="_blank" rel="noopener"><strong>{t}</strong><span>{s}</span></a>'
sources={"id":"sources","title":"Sources","html":'<div class="sources">'+''.join([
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
 src("https://x.com/Tytykiller_/status/2120307205190869499","Tytykiller — updated 3.30 tier list","X · 10 Nov 2026 · “Zerker slams” #1"),
 src("https://pobb.in/3w71EwxJJwbR","bananananna — Sunder Berserker PoB","pobb.in · updated 10 Nov 2026 · leveling cross-check"),
 src("https://docs.google.com/spreadsheets/d/1ClUgptA1BTg-yvMnYq9yhm3afzxq7I348JeOFuFilcE/","bananananna — 3.30 Sunder Berserker cheat sheet","Google Sheets · 10 Nov 2026"),
 src("https://maxroll.gg/poe/pob/lx126g0g","Dale and Dale — level-40 Berserker PoB (3.30 video)","Maxroll PoB · 12 Nov 2026"),
 src("https://maxroll.gg/poe/build-guides/earthshatter-slayer-league-starter","Maxroll — Earthshatter Slayer League Starter","Maxroll · updated 17 Sep 2026"),
 src("https://www.pathofexile.com/forum/view-forum/patch-notes","Patch Notes forum list (hotfix check)","pathofexile.com · 12 Nov 2026, about 8 a.m."),
 ])+'</div>'}

gaps={"id":"gaps","title":"Gaps: what this page can’t tell you","html":'''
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
</ul>'''}

from es_gchoice import make as _mk_gchoice
gchoice=_mk_gchoice(GUIDE,IMX,IMXPOB,AOEAH)

fast_extra_list=fast_extra
data={"slug":"earthshatter-berserker","name":"Earthshatter Berserker","class":"Marauder","ascendancy":"Berserker","status":"Main 3.30",
 "statusNote":"Phil’s main since 12 Nov 2026: most of his playtime is launch night and the next few days, so a smooth, tanky first night beats an Uber ceiling. Boneshatter Juggernaut is the backup and Penance Brand an alternative (12 Nov head-to-head: Earthshatter stays the main, about 60% confidence). 3.30 audit: green, about 85%. The author expects an investment ceiling.",
 "featured":True,"order":1,"storageKey":"poe-es-bers-330","pob":POB,
 "summary":"Melee slam from Library_IT_guy’s 3.29 Reddit guide. Ground Slam, Sunder at 12, Earthshatter after Act 10. Warcry-exerted spikes, huge armour and life; farmed Uber Sirus and Uber Uber Elder per the author, who also expects an investment ceiling.",
 "guideCredit":"Library_IT_guy (Reddit, 3.29, updated 31 Aug 2026); leveling from ImExile (Mobalytics)",
 "hero":{"eyebrow":"Path of Exile 1 · League start reference · Main build","title":"Earthshatter Berserker: 3.30 launch guide","lede":"A personal guide for GreySky: softcore, limited playtime, most of the playing on launch night and the days right after. You chose this on 12 November 2026 for a smooth first night; Boneshatter Juggernaut is the backup (the head-to-head is below) and Penance Brand the alternative if you later want a higher Uber ceiling. Build data comes from Library_IT_guy’s 3.29 Reddit guide and its five-set PoB, with leveling from ImExile, all checked against the official 3.30.0 notes. Audit: green, about 85% confidence. The author’s own caveat: an investment ceiling at Mageblood and GG gear.","pills":["Softcore trade","Marauder → Berserker","3.29 guide · checked vs 3.30.0","Launch Fri 13 Nov 2026 · 2:00 PM ET"]},
 "callouts":[
  {"kind":"warn","title":"This is a 3.29 guide checked against the 3.30.0 notes","html":f'The Reddit guide is titled “[3.29]” (updated 31 August 2026) and no 3.30 PoB exists yet. Everything build-specific here is the 3.29 guide plus our check against the <a href="{NOTES}">official 3.30.0 notes</a> (no 3.30.0a hotfix seen as of about 8 a.m. on 12 November 2026, America/Toronto; the official patch-notes forum list still ends at 3.30.0). If the author posts a 3.30 version, use it over this page.'},
  {"kind":"info","title":"What the guide doesn’t cover","html":"The Reddit post has no act-by-act plan, vendor regex, lab timing or bandit advice. This page fills those from ImExile’s Mobalytics guide and Exile Leveling, and marks each one. See Gaps at the bottom."}],
 "before":[start,why,gchoice,audit,changes,stages],
 "leveling":{"introHtml":lev_intro,"regex":regex,"acts":ACTS},
 "fastExtra":fast_extra_list,
 "after":[labs,gems,gear,endgame,respec,launch,gaps,sources]}
json.dump(data,open('/workspace/poe-guide-330/builds/earthshatter-berserker.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("ok")
