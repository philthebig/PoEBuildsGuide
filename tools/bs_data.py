# -*- coding: utf-8 -*-
# Generates builds/boneshatter-juggernaut.json (Backup 3.30). Run: python3 tools/bs_data.py
import json,re,html as H
from es_lib import tbl,q,a,copy as copyrow,checklist,g,card,setup,gtable
from bs_acts import ACTS,ES
import bs_tree
NOTES="https://www.pathofexile.com/forum/view-thread/4013680"
GEMSPOST="https://www.pathofexile.com/forum/view-thread/4013898"
MAXR="https://maxroll.gg/poe/build-guides/boneshatter-juggernaut-league-starter"
ZPOB="https://pobb.in/qRFk_VlQJyRx"
ZVID="https://www.youtube.com/results?search_query=Zizaran+Boneshatter+Juggernaut+3.30"
TYTY="https://x.com/Tytykiller_/status/2120307205190869499"
NINJA="https://poe.ninja/poe1/builds/allflame"
ESURL="/builds/earthshatter-berserker"
T9='<span class="tag-329">3.29</span>'; T0='<span class="tag-330">3.30</span>'
n3=lambda s:q(s,"Official 3.30.0 notes")

# ---------- PoB stage numbers (computed headlessly from the PoB; see tools/notes)
ST=[("Early Game {1}","81","4,527","8,141","77%","21,046","7","79/78/79/−41","2.46M","0"),
    ("Midgame {2}","92","5,458","25,400","90%","55,520","8","83/81/82/68","3.26M","154"),
    ("Endgame {3}","99","5,890","33,724","90%","71,294","10","84/82/83/76","9.65M","0")]

start={"id":"start","title":"How to use this guide","html":f'''
<p>This is the <strong>backup</strong> page for league start. Your main is <a href="{ESURL}">Earthshatter Berserker</a>. Both builds are Marauder and use <strong>Sunder through Act 10</strong>, so you don’t have to choose before the first Labyrinth (Act 4, Normal Lab, where you take your first ascendancy node). Switch to this page if Earthshatter feels weak or squishy in the first hours, or if you’d rather have the tanky option. See “Why Boneshatter Juggernaut” for the head-to-head.</p>
<p>Build data comes from <a href="{ZPOB}" target="_blank" rel="noopener">Zizaran’s PoB</a> (pobb.in; header bandit “None”, 12 tree loadouts, 8 skill sets, 3 item sets, a “3.30 CHANGES” note) and the <a href="{MAXR}" target="_blank" rel="noopener">Maxroll guide</a>. <strong>The Maxroll guide itself is still a 3.29 guide:</strong> its header says “3.29, Updated November 3, 2026”, and its newest changelog line (21 July 2026) reads “Updated to 3.29: No changes required.” The 3.30 awareness is in the PoB notes and Ziz’s video, not in the Maxroll text. Maxroll’s passive tree widgets are labelled “3.28 Passive Skill Tree”, and the PoB’s tree data is 3.29. 3.30 tree data isn’t published, so every node was read against the official notes by name.</p>
<p>{T9} marks guide or PoB material. {T0} marks lines quoted from the <a href="{NOTES}" target="_blank" rel="noopener">official 3.30.0 notes</a>. “Our suggestion” means no source says it. Gem sources and levels come from Exile Leveling’s Marauder quest and vendor tables (3.29).</p>
<p class="copy-row"><span>Zizaran’s PoB:</span><code>{ZPOB}</code><button class="btn btn-gold" type="button" data-copy="{ZPOB}">Copy link</button><a class="btn" href="{ZPOB}" target="_blank" rel="noopener">Open</a></p>
<p class="note">Path of Building tabs: loadouts are named in the Tree tab (“Level 12” to “Endgame {{3}}”), the Skills tab (“Level 1 - 4” to “Level 38 - Maps”, then “Early Game {{1}}” and “Endgame”), and the Items tab (“Early Game”, “Midgame”, “Endgame”). Switch all three together.</p>'''}

# ---------- head to head
vs_rows=[
 ("Campaign speed","Same Marauder route and the same skills to Act 10: Ground Slam (1–4), Spectral Throw or Ground Slam (4–12), Sunder from 12. Ziz: “We level with the tried-and-tested Sunder all the way to Merciless lab” (PoB notes).","Ground Slam, then Sunder at 12: “will absolutely demolish the campaign” (Reddit guide). Earthshatter takes over after Act 10.","<strong>Tie.</strong> They only diverge at the first lab and again at Act 10."),
 ("Launch-night mapping","Maxroll tags: “Average clear speed”, “Fast to 4 watchstones”. Needs the transfigured gem (a random lab roll or a purchase). Ziz in the video: “it really gets the job done” and “it comes online so fast”.","Earthshatter from Act 10, wait for 20% quality (Maxroll’s Scion page). Maxroll’s Earthshatter guide is for a different build.","<strong>Slight edge Earthshatter</strong> on clear, <strong>edge Boneshatter</strong> on not dying. No clear-speed numbers exist for either."),
 ("Defence","Stored in the PoB: Endgame {3} has 90% physical reduction, 10 Endurance Charges, 33.7K armour, 71K effective hit pool (our recalculation matches its stored stats). At level 81 (Early Game): 77% reduction, 21K. Maxroll: “one of the tankiest league starters.”","Guide text 64K EHP and 4k+ recovery per second, PoB God Tier 53.6K; armour-based. Different PoB configs, so not like-for-like.","<strong>Edge Boneshatter.</strong> The PoB configs aren’t comparable, but Maxroll (“one of the tankiest league starters”) and Tyty (“unkillable”) both call it tanky."),
 ("Single target","Maxroll tag “Uber boss viable”, with “Less late game scaling”. PoB Endgame combined (hit + bleed) 9.65M.","Guide: Uber Sirus and Uber Uber Elder were farmed. PoB God Tier 31.2M/66.0M vs 123M/339M in the text (unreconciled).","<strong>Unknown.</strong> The DPS figures come from different PoB configs and shouldn’t be compared."),
 ("Budget and weapon dependence","Maxroll: “cheap”, no uniques required; Kaom’s Sign helps; Ryslatha’s Coil (“about 40% more damage, number 1 priority”) “could be hard to get”. Needs a good Sundering Axe (≥16% attack speed, high average physical damage). Recombinator rules changed in 3.30.","The author’s own con is an investment ceiling at Mageblood and GG gear. Needs a good axe too. poe.ninja 3.29: 19% of Earthshatter Berserkers wore Mageblood.","<strong>Edge Boneshatter</strong> for a cheap start (poe.ninja 3.29: only 6% had Mageblood). Both are weapon-dependent."),
 ("Guide quality","Zizaran/Maxroll plus a 12-loadout PoB with leveling skill sets, a 3.30 notes box, and a video. But the Maxroll text is 3.29, not 3.30.","Reddit 3.29 guide (31 Aug) with no act plan and no 3.30 PoB; we filled the campaign from ImExile (3.28) and Exile Leveling.","<strong>Edge Boneshatter</strong> for completeness and 3.30 awareness."),
 ("Ceiling","Maxroll: “Uber boss viable” but “Less late game scaling”.","Author expects an investment ceiling; no Uber-kill data for either build was found.","<strong>Unknown.</strong> Maxroll’s own con for Boneshatter is “Less late game scaling”; Earthshatter’s author concedes an investment ceiling."),
 ("Ease of play (buttons)","Boneshatter; Leap Slam + Frostblink; Forbidden Rite before pinnacles; warcries via Autoexertion; Cast when Damage Taken triggers Vaal Molten Shell. You must watch Trauma stacks and Endurance Charges, and avoid the map mods in the regex.","Earthshatter, two manual warcries, two movement skills (guide).","<strong>Roughly even</strong>; Boneshatter has more things that can silently go wrong (self-damage, stun immunity)."),
 ("Community signal",f"Tyty’s 3.30 list ({a(TYTY,'X, 10 Nov')}): #13, “Boneshatter Jugg or Glad (Jugg if you want to be unkillable, otherwise glad)”. poe.ninja 3.29 softcore trade: Boneshatter of Complex Trauma / Juggernaut 561 characters late (987 in week 1).","Tyty: #1, “Zerker slams or Bleed Slayer Slams or Slams -> Bannerman”. poe.ninja 3.29: Earthshatter / Berserker 483 late (1,102 week 1).","<strong>Edge Earthshatter</strong> on the 3.30 list. Equal on 3.29 popularity."),
]
vs_tbl=tbl(["","Boneshatter Juggernaut (this page)","Earthshatter Berserker (main)","Verdict"],[list(r) for r in vs_rows])
why={"id":"why","title":"Why Boneshatter Juggernaut (as the backup)","html":f'''
<div class="verdict"><span class="verdict-dot"></span><div><p class="verdict-title">Head-to-head result, 12 November 2026: Earthshatter Berserker stays the main (about 60% confidence). Boneshatter Juggernaut is the backup.</p><p>It lost on the 3.30 community signal (Tyty #13 vs #1), on a gem you can’t buy at a vendor, and on self-damage that fails quietly. It wins on defence, cost and a PoB that already carries 3.30 notes.</p></div></div>
<p>You asked for the best build for a smooth launch night and the first days. The case for the backup is real: Ziz’s build is built around not dying, and 3.30 doesn’t touch it. The case against it is one gem you can’t simply buy from a vendor, a damage engine that needs you to hit yourself on purpose, and weaker 3.30 community backing.</p>
{vs_tbl}
<h3>The stats we could actually check</h3>
<p>{T9} Our headless recalculation of Ziz’s PoB reproduced its stored stats exactly when each loadout’s tree, skill set and item set are loaded together. The sheet values are under the PoB’s own config (Fortification, Lifetap, moving and maimed enemy, recent hits), so treat them as that PoB’s view, not a measured result.</p>
{tbl(["PoB loadout","PoB level","Life","Armour","Phys reduction","Eff. hit pool","Endurance Charges","Fire/Cold/Light/Chaos res","Combined DPS","ES"],[list(r) for r in ST])}
<p class="note">Combined DPS is hit plus bleed. Early Game is a rares-only set with a regular Kaom’s Sign. Midgame adds Apothecary’s Gloves and a Crystal Belt for Divine Shield. Endgame has a corrupted +2 Endurance Kaom’s Sign, a second corrupted ring and Ryslatha’s Coil. Neither PoB’s DPS figure should be compared with the Earthshatter page.</p>
<h3>Why it isn’t the main</h3>
<ul>
<li><strong>The key gem is a lottery.</strong> Boneshatter of Complex Trauma exists only as a transfigured gem, and the only source is the Divine Font at the end of a Labyrinth. The Font offers random same-colour transfigured gems (3 options) and sometimes the gem’s own transfigured form. You get one craft per Normal, Cruel and Merciless lab. We found no price for the finished gem; trading is the fallback.</li>
<li><strong>The self-hit can fail quietly.</strong> The build lives on Endurance Charges and recovery. One wrong altar or map mod (−% physical damage reduction, monsters that steal charges, cannot be stunned) breaks it; Maxroll and Ziz both give a map regex for this.</li>
<li><strong>Community list.</strong> Tyty ranks it #13 with “Jugg if you want to be unkillable, otherwise glad”; Earthshatter slams are #1.</li>
<li><strong>Weapon.</strong> Ziz’s PoB note says 3.30 “changed recombinating, but we don’t have exact numbers. This might make creating a good weapon more difficult.”</li>
</ul>
<h3>When to switch to this page</h3>
<ul>
<li>You reach the Normal Lab (Act 4) and want the tankier route. The ascendancy choice is made there; before that the two builds share their gems.</li>
<li>You get Boneshatter of Complex Trauma from the Font, or see it for cheap on trade.</li>
<li>You’d rather not manage two warcries, or Earthshatter goes red (a Fate, a changed Fate pool, or a missed nerf).</li>
<li>You take deaths in the early red maps. Ziz’s pitch is “immovable object and unstoppable force.”</li>
</ul>'''}

# ---------- audit
def sect_rows(rows): return tbl(["Item","What the PoB uses","3.30 status"],[list(r) for r in rows])
gem_rows=[
 ("Boneshatter of Complex Trauma (transfigured)","Main skill, level 20 / 20% quality, 6-link on body armour","No line in the notes or gems post. The gem’s source is unchanged in the sources I found; level 28–33 gems now cost an Orb of Alteration (regular Boneshatter is level 28)."),
 ("Volatility, Melee Physical Damage, Brutality, Ruthless, Lifetap, Endurance Charge on Melee Stun","Body armour supports","No changes found."),
 ("Autoexertion, Battlemage’s Cry, Vulnerability, Ancestral Cry, Pride","Weapon groups (Autoexertion disabled in the Early set)","No changes found."),
 ("Leap Slam, Faster Attacks, Momentum, Blood Rage","Boots","No changes found."),
 ("Cast when Damage Taken, Vaal Molten Shell, Lifetap, More Duration","Helmet","No changes found. Vaal Orb vendor recipe is cheaper (5 Vaal gems)."),
 ("Frostblink, Forbidden Rite","Gloves","No changes found. Soul Cores (renamed Coins) can imbue a “bad” support onto a gem: Ziz says it “might be worth using” on Boneshatter."),
 ("Sunder, Ground Slam, Spectral Throw, Chance to Bleed, Fist of War, Intimidating Cry, Seismic Cry, Herald of Ash, Vitality, Decoy Totem, Steelskin, Blood and Sand","Leveling sets","No changes found."),
]
node_rows=[
 ("Juggernaut: Unstoppable, Unflinching, Untiring, Unrelenting + 4 minors","Normal, Cruel, Merciless, Eternal Labs","No Juggernaut line in the Ascendancy changes. Node text read from 3.29 tree data."),
 ("Resolute Technique, Divine Shield (Midgame), Eternal Youth (Corrupted Soul variant)","Keystones","No changes found."),
 ("Steadfast, Bloodletting, Savage Wounds, Spirit of War, Wrecking Ball, Slaughter, Cleaving, Hard Knocks, Bloodless, Versatility, Barbarism, Butchery, Warrior’s Blood, Born to Fight, Heart of the Warrior, Brinkmanship, Cloth and Chain, Wicked Blade, Golem’s Blood, Hatchet Master, Master of the Arena, Bravery, Art of the Gladiator, Cannibalistic Rite, Vigour, Nomadic Teachings, Vanquisher, Stamina, Disciple of the Unyielding, Endurance, Devotion, Soul of Steel, Prismatic Skin, Destroyer, Dirty Techniques","Notables across the 12 loadouts","No changes found by name against the notes."),
]
item_rows=[
 ("Kaom’s Sign, +2 Endurance variant (Coral Ring)","Ring 1 in all three sets","Not in the notes. Corruption now: “The Corruption outcome to add a Corrupted Implicit Modifier will replace an existing Corrupted Implicit Modifier if the item already has 2 Vaal Implicit Modifiers.”"),
 ("Ryslatha’s Coil (Studded Belt)","Endgame belt","Not in the notes. Studded Belt isn’t in the new Item Tier list; Stygian Vise needs Item Tier 5."),
 ("Amethyst Ring","Early and Midgame ring","Direct hit: “+13-19% to Chaos Resistance (previously +17-23%)”. Already shown in the PoB."),
 ("Crystal Belt","Midgame belt","Direct hit: now “+60-100 to maximum Energy Shield (previously +60-80)”, and it needs a certain Item Tier to drop. The PoB shows 80–100."),
 ("Apothecary’s Gloves","Midgame gloves","Direct hit: “+14-18% to Damage Over Time Multiplier (previously 14-18% increased Damage over Time)”, and Item Tier gated. The PoB shows the new line, and Ziz says they’re “useful if you happen to get a pair early on now.”"),
 ("Sundering Axe, Astral Plate, Conqueror’s and Giantslayer Helmet, Royal Plate, Leviathan gear","Weapon and armour bases","No base changes. Rares are crafted with Exarch/Eater implicits (unchanged)."),
 ("Blood Sap Tincture, Divine Life Flask of Alleviation, Flagellant’s flasks, The Light of Meaning, Glorious Vanity","Flasks, tincture, jewels","No changes found."),
]
audit={"id":"audit","title":"Everything in Ziz’s PoB, checked against 3.30","html":f'''
<p>{T9} Every gem, unique, keystone, notable and ascendancy node in the PoB was searched by name against the <a href="{NOTES}" target="_blank" rel="noopener">3.30.0 notes</a> and the <a href="{GEMSPOST}" target="_blank" rel="noopener">new and changed gems post</a>. Result: <strong>green, about 80% confidence.</strong> Nothing in the build is directly changed except three item bases (all already reflected in the PoB). The confidence is lower than for Earthshatter because the Maxroll text is 3.29, the tree is 3.29 data, and the lab Font behaviour is unverified for 3.30.</p>
<h3>Gems</h3>{sect_rows(gem_rows)}
<h3>Passive tree and ascendancy</h3>{sect_rows(node_rows)}
<h3>Items</h3>{sect_rows(item_rows)}
<div class="callout info"><p class="lead">Indirect hits, not named in the PoB</p><p>The 3.30 changes that touch this build’s crafting are in the next section: recombinator rules, Item Tier, Vaal/corruption, and veiled items. None of them make it unplayable; the one that costs you most is weaker weapon crafting.</p></div>'''}

changes={"id":"changes","title":"What 3.30 changed around this build","html":f'''
<p>{T0} Quotes are from the <a href="{NOTES}" target="_blank" rel="noopener">official 3.30.0 notes</a>. Each one is paired with what it means for this build.</p>
<h3>Weapon crafting (Ziz’s recombine-and-multimod route)</h3>
{n3("When using the Recombinator, the resultant item always has the item level of the selected input base type, rather than averaging the item level of the input base types.")}
{n3("When determining the total number of Prefixes or Suffixes on the resultant item for Unpredictable Recombination, having 1-3 total Prefixes or Suffixes now results in on average fewer Prefixes or Suffixes on the resultant item.")}
<p>Maxroll’s early axe route is “Recombine a Sundering Axe with high Hybrid % Physical Damage and another one with the Flaring roll of flat added Physical Damage”, then multimod, at a cost of “2x Divine Orb”. Ziz’s PoB says exact 3.30 numbers are unknown. Check the trade price of a finished axe before you recombine. The Recombinator also “cannot be used on Corrupted items.”</p>
<h3>Item Tier and drop pools</h3>
{n3("In Act 6 onwards, Rare and Magic Items now have a change to generate with an Item Tier, ranging from 2 to 5.")}
{n3("The following core drop pool item base types can now only drop on Magic and Rare items with a certain Item Tier or higher: Apothecary's Gloves, … Crystal Belt, …")}
<p>That makes Ziz’s early Apothecary’s Gloves and Crystal Belt (for Divine Shield’s Energy Shield) rarer drops. The Midgame loadout is the one that needs them. Plan B in the PoB notes: eldritch gloves, or a Glorious Vanity on the Corrupted Soul tree.</p>
<h3>Corruption and Vaal Orbs (Kaom’s Sign plan)</h3>
{n3("The Vendor Recipe for a Vaal Orb now requires 5 Vaal Skill Gems (previously 7 Vaal Skill Gems and a Sacrifice Fragment).")}
{n3("Beyond Monsters now have an increased chance to drop Tainted Currency.")}
<p>Ziz’s ring plan (pick up every Coral Ring of item level 75+, Vaal it, then use a Tainted Mythic Orb on a +1 Endurance result) still works as written as far as the notes show; Tainted Currency from Beyond monsters may make the Tainted Mythic Orb easier. I couldn’t verify the Tainted Mythic Orb’s 3.30 behaviour.</p>
<h3>Gems and vendors</h3>
{n3("Skill Gems with a starting level requirement between level 28 and level 33 now sell for an Orb of Alteration (previously an Orb of Chance).")}
{n3("Skill Gems with a starting level requirement between level 34 and level 37 now sell for an Orb of Alchemy (previously an Orb of Chance).")}
<p>Boneshatter (level 28), Autoexertion (24) and Vulnerability (24) fall at or below the Alteration tier; Fist of War, Brutality and Cast when Damage Taken (level 38) aren’t covered. Keep Alterations and Alchemy from the early campaign.</p>
<h3>Veiled items</h3>
{n3("Veiled Items have been removed as reward outcomes from non-Betrayal content.")}
<p>Ziz’s weapon uses an unveiled prefix (“+(95–105)% increased physical damage and 18–20% chance to bleed” in the Midgame set; “(120–139)% increased physical damage” at endgame). That means Betrayal (Syndicate) or trade. Betrayal Threads also come from Searing Exarch altars.</p>
<h3>Drops and currency</h3>
{n3("Currency item Drop Pools have been split into a Magic Currency … and Rare Currency … What this amounts to is the more Item Rarity a monster has, the better the Currency items it drops.")}
<p>Kill rare monsters and boss packs; Maxroll’s tag list doesn’t cover this. For this build it also means your gear drops improve with Item Rarity and Item Tier, and you’ll find more bases for crafting.</p>'''}

# ---------- stages with real PoB loadout table
specs=bs_tree.spec_nodes()
rows=[]; prev=set()
LV={"Level 12":"12","Level 22":"22","Level 32 - Normal Lab":"32","Level 44":"44","Level 54 - Cruel Lab":"54","Level 60":"60","Level 67 - Merc Lab & Respec":"67","Early Game {1}":"81","Midgame {2}":"92","Endgame {3}":"99","Endgame - Corrupted Soul {4}":"99","Endgame - Delirious Bloodline {5}":"99"}
for title,nodes,aa in specs:
    new=[bs_tree.info(n) for n in nodes if n not in prev and bs_tree.info(n)]
    nn=[d['name'] for d in new if d.get('isNotable') and not d.get('ascendancyName')]
    kk=[d['name'] for d in new if d.get('isKeystone')]
    asc=[d['name'] for d in new if d.get('ascendancyName') and d.get('isNotable')]
    am=[d['name'] for d in new if d.get('ascendancyName') and not d.get('isNotable') and d['name']!='Juggernaut']
    bits=[]
    if kk: bits.append("Keystone: "+", ".join(kk))
    if asc: bits.append("Ascendancy: "+", ".join(asc)+(f" (+ {', '.join(am)})" if am else ""))
    elif am: bits.append("Ascendancy minor: "+", ".join(am))
    if nn: bits.append("Notables: "+", ".join(nn))
    rows.append([H.escape(title.replace('&','&')),len(nodes),", ".join([]) or "; ".join(bits) or "—"])
    if not title.startswith(('Endgame - ')): prev=set(nodes)
stages={"id":"stages","title":"Progression stages and PoB loadouts","html":f'''
<p>{T9} The PoB has 12 tree loadouts, 8 skill sets and 3 item sets. Node lists are computed from the PoB’s tree data by name: for each loadout, what the passive tree adds over the previous one. <strong>Ziz gives no price for any stage.</strong></p>
{tbl(["Tree loadout","Nodes","What it adds over the previous loadout"],rows)}
<p class="note">Notes from the PoB: “Level 12” is the first loadout (Heart of the Warrior, Born to Fight, Butchery, Warrior’s Blood). “Endgame – Corrupted Soul” needs a Glorious Vanity with “Sacrificed in the name of Doryani” (seed unknown). “Endgame – Delirious Bloodline” drops Unrelenting for “That didn’t happen!” — Maxroll: “only worth it if you don’t have good jewels yet or if you’re in a Hardcore league.”</p>
<h3>Gear and spend by stage</h3>
{tbl(["Stage","Gear (from the PoB item sets)","Budget words"],[
 ["Campaign (Acts 1–10)","Iron Rings, Rustic Sash, a good axe (Woodsplitter at level 13), life and resists everywhere (Maxroll).","“Cheap” (Maxroll tag). Use drops and vendors."],
 ["Early Game {1} (PoB level 81)","Rare Sundering Axe (adds 31–64 physical, 15% attack speed, craft +80–99% physical), Astral Plate, Eternal Burgonet, Titan gauntlets/greaves, Turquoise Amulet, Amethyst Ring, Leather Belt, regular Kaom’s Sign.","No price given. Items are all rares; the axe is the cost."],
 ["Midgame {2} (level 92)","Sundering Axe 39–76 physical, 19% attack speed, unveiled 95–105% physical + 18–20% bleed chance; Legion Plate, Conqueror’s Helmet (Exarch), Apothecary’s Gloves, Leviathan Greaves, Crystal Belt, rings with chaos res, Kaom’s Sign.","No price given. Gloves and belt are now Item-Tier gated."],
 ["Endgame {3} (level 99)","Axe with 49% increased physical, 42–79 physical, unveiled 120–139% increased physical; Giantslayer Helmet, Royal Plate, Leviathan Gauntlets/Greaves (all Exarch + Eater implicits); a +2 Endurance Kaom’s Sign; a corrupted +1 Endurance rare ring; Ryslatha’s Coil.","No price given. Maxroll: Ryslatha’s Coil “could be hard to get”."]])}'''}

# ---------- after sections
labs={"id":"labs","title":"Ascendancy, labs, bandit, pantheon, tree","html":f'''
<h3>Ascendancy order (Ziz’s PoB)</h3>
{tbl(["Lab","Notable","Minor","Effect (3.29 tree data)"],[
 ["Normal (Act 4)","Unstoppable","Armour, Movement Speed","10% increased Movement Speed; cannot be Stunned; Action and Movement Speed can’t be modified below base."],
 ["Cruel (Act 7)","Unflinching","Armour, Endurance Charge Duration","30% chance to gain an Endurance Charge when Hit; 25% chance a gained charge fills you to maximum; 1 charge per second if Hit recently; +1 maximum Endurance Charges."],
 ["Merciless (Act 10)","Untiring","Armour, Life Regeneration","40% increased Life Regeneration rate; 1.5% of physical damage prevented from Hits in the past 10 seconds regenerated as Life per second."],
 ["Eternal (level 75+, early maps)","Unrelenting","Armour, Endurance Charge Duration","1% additional physical and elemental damage reduction per Endurance Charge."]])}
<p>Maxroll: “Unflinching combined with the self-hit of Boneshatter of Complex Trauma ensures your Endurance Charges are always up.” “Untiring is how you sustain the self-hit damage… your physical damage mitigation is 90% this node means you heal more life than you take in damage.” Unrelenting is dropped for “That didn’t happen!” on the Delirious Bloodline tree. {T0} No Juggernaut line appears in the notes’ Ascendancy changes.</p>
<h3>Bandit and pantheon</h3>
<ul>
<li><strong>Bandit:</strong> the PoB header says “None”. Maxroll has a Pantheon and Bandits tab, but it isn’t in the page text I could read, so I can’t quote its advice. The Earthshatter page helps Alira (a choice from another source); do the same unless you know better. Check /passives after Kitava, since the count depends on it (Exile Leveling).</li>
<li><strong>Pantheon:</strong> Soul of Lunaris (major) and Soul of Garukhan (minor), from Ziz’s PoB. Lunaris comes in Act 8 and Garukhan in Act 9. No source gives interim gods.</li>
</ul>
<h3>Tree notes</h3>
<ul>
<li>Maxroll: look to solve Intelligence, Dexterity and Strength requirements on gear; Proficiency or Hard Knocks are temporary fixes; use Faustus to respec if a gem or gear upgrade leaves you short.</li>
<li>Maxroll: “Avoid bleed-based nodes until you get to maps, they don’t benefit you as much as hit-based nodes do early on.” Campaign Sunder is hit-based and benefits from Slaughter and Wrecking Ball.</li>
<li>Maps tree: “Your focus for this tree is getting 100% chance to bleed”, and Spirit of War early for mana. Extra bleed sources: a veiled axe prefix, a jewel suffix (5%), or the Eater glove implicit (PoB notes).</li>
<li>Jewels: The Light of Meaning (increased physical damage preferred) and a crafted Crimson Jewel (damage over time, faster ailments, life). Watcher’s Eye only for “increased Physical Damage while using Pride”.</li>
<li>Talismans: Ziz says use a good one early and mid-game, with the cost that they can’t be anointed.</li>
<li><strong>Delirious Bloodline:</strong> the tankier option. It costs your jewel sockets, so it’s for hardcore or while you lack jewels (Maxroll).</li>
</ul>'''}

gems={"id":"gems","title":"Gem links by stage (from the PoB)","html":f'''
<p>{T9} Slot names are the PoB’s. “Level” in the PoB is 20 with 20% quality for almost everything, except Enduring Cry on Kaom’s Sign (10, from the item), Blood Rage on boots (10), Faster Attacks (19), Frostblink (8), Vaal Molten Shell (7), Cast when Damage Taken and Forbidden Rite (both 1). Sources for the endgame gems are in the Act 6 and Act 10 cards.</p>
<h3>Early Game {{1}}</h3>
{gtable([["Body Armour","Boneshatter of Complex Trauma – Volatility – Melee Physical Damage – Brutality – Ruthless – Lifetap"],["Weapon","Autoexertion (off) – Battlemage’s Cry – Vulnerability – Ancestral Cry"],["Weapon","Pride"],["Boots","Leap Slam – Faster Attacks – Momentum – Blood Rage"],["Helmet","Cast when Damage Taken – Vaal Molten Shell – Lifetap – More Duration"],["Gloves","Frostblink – Forbidden Rite"],["Ring (Kaom’s Sign)","Enduring Cry (granted, level 10)"]])}
<h3>Endgame</h3>
{gtable([["Body Armour","Boneshatter of Complex Trauma – Volatility – Melee Physical Damage – Brutality – Ruthless – Endurance Charge on Melee Stun"],["Weapon","Autoexertion – Battlemage’s Cry – Vulnerability – Ancestral Cry"],["Weapon","Pride"],["Boots","Leap Slam – Faster Attacks – Momentum – Blood Rage"],["Helmet","Cast when Damage Taken – Vaal Molten Shell – Lifetap – More Duration"],["Gloves","Frostblink – Forbidden Rite"],["Ring (Kaom’s Sign)","Enduring Cry"]])}
<p class="note">Ziz’s PoB notes: Soul Cores “can imbue a ‘bad’ support onto Boneshatter”, “depending on which supports are available this might be worth using”. The Early Game set also has a Spellslinger – Fireball – Firestorm group that isn’t explained in the notes.</p>
<h3>Gem sources (Marauder, from Exile Leveling)</h3>
{tbl(["Gem","Level","Source"],[
 [n,str(l),s] for n,l,s in [
 ("Ground Slam / Ruthless","1","Enemy at the Gate (Tarkleigh gives Ground Slam; Nessa sells both)"),
 ("Spectral Throw / Chance to Bleed / Volley","1 / 1 / 4","Nessa (Enemy at the Gate, Mercy Mission)"),
 ("Decoy Totem / Steelskin / Blood and Sand / Frostblink","4","Breaking Some Eggs (Nessa sells all four)"),
 ("Faster Attacks","8","The Caged Brute (Nessa)"),
 ("Leap Slam / Intimidating Cry / Vitality / Enduring Cry","10","The Caged Brute (Tarkleigh); Nessa sells all four"),
 ("Sunder","12","The Siren’s Cadence (Nessa)"),
 ("Herald of Ash / Seismic Cry / Ancestral Cry","16","Intruders in Black (Greust, Act 2); Yeena sells them"),
 ("Blood Rage / Forbidden Rite","16","Yeena (Blood Rage); Siosa or Lilly Roth (Forbidden Rite)"),
 ("Melee Physical Damage / Volatility","18","Sharp and Cruel (Silk, Act 2); Yeena sells both"),
 ("Endurance Charge on Melee Stun","18","Yeena (Act 2 vendor)"),
 ("Vulnerability / Pride / Determination","24","Lost in Love (Maramoa, Act 3); Clarissa sells them"),
 ("Autoexertion / Battlemage’s Cry","24","Clarissa (Act 3 vendor)"),
 ("Boneshatter","28","Clarissa after Sever the Right Hand (Act 3); Siosa; Lilly Roth"),
 ("More Duration","31","A Fixture of Fate (Siosa, Act 3 Library); Lilly Roth"),
 ("Fist of War / Brutality","38","The Eternal Nightmare (Dialla, Act 4); Petarus and Vanja"),
 ("Cast when Damage Taken","38","Petarus and Vanja (Act 4); Lilly Roth"),
 ("Lifetap","8","The Caged Brute (Nessa)"),
 ("Momentum","1","Mercy Mission (Nessa)"),
 ("Vaal Molten Shell","7","Not on any vendor list in the tables; a drop or Vaal Orb result")]])}'''}

gear={"id":"gear","title":"Endgame uniques, flasks, jewels","html":f'''
<h3>Uniques</h3>
{tbl(["Item","Role","Source for this build","Notes"],[
 ["Kaom’s Sign (Coral Ring)","Grants Enduring Cry (level 10); +1 maximum Endurance Charge; life and Strength","Common unique (Maxroll)","Corrupt every one. Jackpot is “+1 Maximum Endurance Charge” (new in 3.29, per Maxroll’s changelog)."],
 ["+2 Endurance Kaom’s Sign","Endgame ring 1","Coral Ring ilvl 75+ → Vaal Orb; on a +1 Endurance result use a Tainted Mythic Orb for a chance at +2","PoB notes: “pick up every Coral Ring of itemlevel 75 and above”; also Kalandra’s Touch “if this is relatively available”."],
 ["Ryslatha’s Coil (Studded Belt)","Endgame belt: about 40% more damage (Maxroll)","Drop or trade","“Your number 1 priority unique.” “Could be hard to get.” Before it, Maxroll suggests a Crystal Belt for Divine Shield’s energy shield."],
 ["Glorious Vanity (Doryani)","Corrupted Soul tree","Trade; seed search in PoB","Optional; look for Bloody Savagery, Ritual of Flesh, Automation Studies."],
 ["The Light of Meaning","Tree jewel","Trade","Increased physical damage or chaos resistance; physical preferred."]])}
<p>Ziz’s PoB notes on corrupted rings, weakest to strongest: regular Kaom’s Sign, Kaom’s Sign with non-endurance corruption, rare ring with bad mods and an endurance corruption, rare ring with good mods and endurance corruption, Kaom’s Sign with endurance corruption, a GG ring with endurance corruption. Corrupt every Kaom’s Sign, even below item level 75.</p>
<h3>Flasks and tincture (same four in all three sets)</h3>
<ul>
<li>Seething Divine Life Flask of Alleviation (instant recovery; immunity to bleeding and Corrupted Blood for 11 seconds)</li>
<li>Flagellant’s Quicksilver Flask of the Owl (reduced curse effect)</li>
<li>Flagellant’s Granite Flask of the Armadillo (58% increased Armour)</li>
<li>Flagellant’s Quartz Flask of the Heron (reduced shock effect). All three Flagellant’s flasks gain 3 charges when you’re Hit.</li>
<li><strong>Persevering Blood Sap Tincture of Dissolution</strong>: 20% chance to cause Bleeding with melee, 60–90% increased bleed damage, +30% DoT multiplier with melee. “Your Tincture is very important for your damage.” Maxroll: “~30% more damage which is equivalent to an additional Support Gem.”</li>
</ul>
<h3>Weapon</h3>
<p>Maxroll: look for as much average physical damage as possible with at least 16% attack speed: “Your bleed dps doesn’t scale with your attack speed, just your trauma stacks do.” With ~20% attack speed on the Sundering Axe, 7–9 Trauma stacks should come naturally; too much attack speed makes you drop to 1.</p>'''}

endgame={"id":"endgame","title":"Bossing, atlas and early money","html":f'''
<h3>Bossing notes</h3>
<ul>
<li>{T9} Maxroll tags “Uber boss viable” and gives no boss-by-boss plan. The guide points to its Atlas and Boss pages.</li>
<li><strong>Forbidden Rite before a pinnacle or instanced boss</strong> (Maven is Maxroll’s example): it hits you, which triggers Unflinching, so you start with full Endurance Charges. Ziz’s PoB note says the same about Shaper.</li>
<li><strong>Intimidating Cry</strong> “doubles your single target damage for two attacks” (Maxroll, campaign advice). Autoexertion keeps your warcry going afterwards.</li>
<li>Don’t stand still on a boss: Maxroll says Trauma “mostly manages itself assuming you’re not literally standing still hitting a boss”. Aim for 7–9 stacks and note it resets at 10.</li>
<li>Check your sheet: 100% chance to bleed on Boneshatter of Complex Trauma, and 7+ Endurance Charges. “If your charges are up and you didn’t click any altar, try to get some more Armour.”</li>
<li>Map-mod regex (copy into the stash search after rolling maps): <code>!er,|tun|f ph|on,</code> — highlights maps with 50% avoid bleed, extra monster life, monsters cannot be stunned, charge stealing, and −% physical reduction altars. “Monsters cannot be stunned (EASY TO MISS, DESTROYS YOUR CLEAR).”</li>
<li>Divine Shield (keystone): “when you have ANY energy shield.” Otherwise don’t take it.</li>
<li>Wickerman mods are not fully known (PoB notes); strike range and explosions are teased and “should be great for Boneshatter”.</li>
</ul>
<h3>Atlas and early currency</h3>
<p>{T0} Ziz and Maxroll give <strong>no 3.30 Atlas or money plan</strong>; Maxroll sends you to its general Atlas guide. Everything below is from the notes, applied by us.</p>
<ul>
<li><strong>Atlas tree:</strong> {n3("The Atlas Passive Tree has been completely reworked. You now begin at the centre of the tree, and head outwards.")}<span class="note">Total points now 150 (was 138). Many new generic clusters (Magic, Rare and Unique Monsters, Divination Cards, Gold, Maps). There’s no guide build for it yet; check poe.ninja or Maxroll’s Atlas guide after launch.</span></li>
<li><strong>Threads replace Scarabs.</strong> Shaped Regions give maps free Threads; Beyond monsters “now have an increased chance to drop Tainted Currency”. Delirium Orbs and Beyond are other currency sources the notes improve.</li>
<li><strong>Kill rares and bosses.</strong> The new currency drop pools make the more Item Rarity, the better the currency. Eldritch Altars are weaker but still give rarity: “10-20% increased Rarity of Items found in this Area.” Never click the −% physical damage reduction altar for this build.</li>
<li><strong>Early money for this build (our suggestion, no source ranks these):</strong> pick up every Coral Ring ilvl 75+ for Kaom’s Sign; check the market before multimodding an axe (Maxroll prices the multimod at 2 Divine Orbs); keep Alterations and Alchemy for gems.</li>
<li><strong>Atlas passives:</strong> our suggestion only is to look first at the generic Rare Monster and Maps clusters the notes say were added. No source gives exact nodes.</li>
</ul>
<h3>Farming (the 3.30 caveat)</h3>
<p>This guide has no farming strategy of its own. The changes that hurt Nightmare-map fragment farms (Sacrifice and Mortal Fragments removed or non-functional, no Item Quantity from Shaper, Elder and Conqueror Fragments, Nightmare rarity −40–50%) are quoted on the Earthshatter page’s Endgame section.</p>'''}

switch={"id":"switch","title":"Switching from Earthshatter (or back)","html":f'''
<p>This is the same-class switch, so no respec to a new class. The campaign route, vendors and Sunder gems are shared (the Earthshatter page is the template for the act-by-act route on this page). <strong>The two builds diverge at the Normal Lab in Act 4</strong>, where you pick Unstoppable here and your first Berserker node there.</p>
<ul>
<li><strong>Before the Normal Lab:</strong> free to switch. Ziz’s Level 12 and Level 22 trees need only Marauder points plus Resolute Technique.</li>
<li><strong>After the Normal Lab:</strong> you’d need to refund the ascendancy points. I couldn’t verify a cheap way to do that in 3.30; check the Lab’s respec cost before you commit.</li>
<li><strong>Leveling gems carry over:</strong> Sunder, Intimidating Cry, Leap Slam, Faster Attacks, Frostblink, Blood Rage, Herald of Ash, Autoexertion. Boneshatter itself, Volatility, Brutality, Lifetap, Endurance Charge on Melee Stun, Forbidden Rite and Cast when Damage Taken are the new buys.</li>
<li><strong>If you start here and don’t find the transfigured gem:</strong> stay on Sunder, buy the gem, and keep the tank-first tree. Ziz’s build is playable through Sunder to the Merciless Lab by design.</li>
</ul>'''}

def check(i,t): return f'<li><label><input type="checkbox" id="{i}"><span>{t}</span></label></li>'
launch={"id":"launchday","title":"Check on launch day","html":f'''
<p>Written 12 November 2026, America/Toronto. Ticks are saved in this browser only.</p>
<p><button class="btn btn-ghost" type="button" id="reset-progress">Clear this build’s checked steps</button></p>
<ul class="checklist" data-group="launch">
{check("bl1","Fates and Grim Fates list: read the full pool (pathofexile.com/covens, poewiki, poedb). Any armour, physical reduction, charge or stun penalty on a boss, or extra self-damage rule, could hurt this build more than Earthshatter.")}
{check("bl2","Maxroll page: is there a real 3.30 version? The current text says “3.29, Updated November 3, 2026”. Also open Ziz’s PoB and video description for a newer note.")}
{check("bl3","A 3.30 PoB: once Path of Building Community ships 3.30 data, re-open Ziz’s PoB and compare the Endgame stats with the numbers on this page.")}
{check("bl4","Launch hour: Friday 13 November 2026, 2:00 PM ET (11:00 AM PT), per the official X post. Check pathofexile.com/covens for delays.")}
{check("bl5","Labs: do the Normal Lab in Act 4 with your Boneshatter in a socket (quality it first). Read the Divine Font options. If you don’t see Complex Trauma, keep the gem and try again at Cruel and Merciless.")}
{check("bl6","Price check Boneshatter of Complex Trauma on trade at about Act 6. If it’s cheap, buy it and skip the lottery.")}
{check("bl7","Gem prices: at Petarus and Vanja check what Fist of War, Brutality and Cast when Damage Taken (level 38) cost. The notes only state level 28–37.")}
{check("bl8","Soul Cores: check whether any “bad” support you can imbue onto Boneshatter is worth using.")}
{check("bl9","Bandit and Pantheon: see the Ascendancy section. Take Soul of Lunaris after the Act 8 sisters and Soul of Garukhan in Act 9.")}
{check("bl10","After Kitava: swap to Boneshatter only with Unflinching (Cruel Lab) or Inexorable on the tree. Link Determination or Pride. Recap resists for −60%. Save the map regex.")}
{check("bl11","Weapon: look at the trade price of a finished Sundering Axe before you recombine one.")}
{check("bl12","Kaom’s Sign: pick up every Coral Ring ilvl 75+ and every Kaom’s Sign; corrupt them. Keep the Tainted Mythic Orb for a +1 Endurance result.")}
</ul>'''}

gaps={"id":"gaps","title":"Gaps: what this page can’t tell you","html":'''
<ul>
<li><strong>No 3.30 text for the guide.</strong> The Maxroll guide is 3.29 (updated 3 November 2026; newest changelog 21 July says “No changes required”). Maxroll’s tree widgets are labelled 3.28, and the PoB’s tree data is 3.29.</li>
<li><strong>Lab Font behaviour in 3.30.</strong> The PoE Wiki’s Divine Font numbers are the best source I found; I could not confirm they are unchanged for 3.30.</li>
<li><strong>Price of Boneshatter of Complex Trauma</strong> and of Ryslatha’s Coil at league start: unknown. Maxroll says the Coil “could be hard to get”.</li>
<li><strong>Bandit:</strong> the PoB says “None”; Maxroll’s Pantheon and Bandits tab wasn’t readable.</li>
<li><strong>Vaal Molten Shell source:</strong> not on a vendor list in Exile Leveling’s tables.</li>
<li><strong>No 3.30 Atlas plan</strong> from Ziz or Maxroll.</li>
<li><strong>Recombinator numbers</strong> in 3.30 (Ziz also says they’re unknown).</li>
<li><strong>Tainted Mythic Orb</strong> 3.30 behaviour and price.</li>
<li><strong>Fates pool:</strong> not public yet.</li>
<li><strong>No head-to-head DPS number.</strong> The two PoBs were built under different configs and the Earthshatter PoB’s stored DPS isn’t reconciled with its guide text.</li>
<li><strong>Tyty list</strong> is one creator’s opinion, 10 November.</li>
</ul>'''}

def src(u,t,s): return f'<a class="source-card" href="{u}" target="_blank" rel="noopener"><strong>{t}</strong><span>{s}</span></a>'
sources={"id":"sources","title":"Sources","html":'<div class="sources">'+''.join([
 src(MAXR,"Maxroll — Boneshatter Juggernaut League Starter","Zizaran · 3.29 · updated 3 Nov 2026"),
 src(ZPOB,"Zizaran’s PoB (12 tree loadouts, 3 item sets, 3.30 notes)","pobb.in"),
 src(NOTES,"Official 3.30.0 patch notes","pathofexile.com · 10 Nov 2026"),
 src(GEMSPOST,"New and Changed Gems in 3.30","pathofexile.com · 10 Nov 2026"),
 src("https://www.poewiki.net/index.php?title=Divine_Font","PoE Wiki — Divine Font","How transfigured gems are obtained; craft counts per lab"),
 src(TYTY,"Tytykiller — 3.30 tier list","X · 10 Nov 2026 · #13 Boneshatter Jugg or Glad"),
 src(NINJA,"poe.ninja Allflame builds","3.29 snapshot, 10 Nov 2026"),
 src("https://github.com/HeartofPhos/exile-leveling","Exile Leveling route + gem tables (3.29)","GitHub"),
 src("https://poe.re/vendor","poe.re vendor regex","OutputString.ts"),
 src("/builds/earthshatter-berserker","Earthshatter Berserker page (main)","Campaign route template"),
 ])+'</div>'}

# vendor regex rows: generic ones from the Earthshatter page, without ImExile-specific strings
rx=ES['leveling']['regex']
rows_rx=[r for r in rx['rows'] if 'ImExile' not in r[0]]
regex={"note":"These strings come from the same open-source <a href=\"https://poe.re/vendor\" target=\"_blank\" rel=\"noopener\">poe.re</a> generator code used on the Earthshatter page, run locally. Weapon-type strings aren’t tested in game. Ziz and Maxroll give no vendor regex. Sunder is red, so red-heavy links are the ones to look for.","rows":rows_rx}

lev_intro=f'''<p id="checkpoints">{T9} Play this act by act on a second monitor. Tick a line when you finish it; ticks are saved in this browser under this build only. Use <strong>I’m in Act</strong> to jump to your current act. Completed acts collapse. Gear checkpoints sit inside Acts 3, 5, 8 and 10, and the early-maps card is at the end of Act 10.</p>
<p><strong>What the guide gives.</strong> Ziz’s PoB has six leveling skill sets (Level 1 - 4, 4 - 12, 12 - 16, 16 - 24, 24 - 38, 38 - Maps) and seven early tree loadouts (Level 12 to Level 67). Maxroll adds the skill-progression text and early gear tips. The route (zones, quest hand-ins) is Exile Leveling’s, shared with the other two builds, and each gem’s source is checked against its Marauder tables.</p>
<p>{T0} The notes don’t rewrite the campaign zone order, but they add Covens and Fates (rites, a Fate, and an empowered area boss). Gem vendor prices changed (see “What 3.30 changed”).</p>'''

FAST=[["bf1","Ground Slam (1–4), then Spectral Throw or Ground Slam (4–12), then <strong>Sunder</strong> at 12 and all the way to the Merciless Lab (Maxroll, PoB notes). Intimidating Cry doubles single-target damage for two attacks: use it on bosses."],
 ["bf2","Movement: Leap Slam then Frostblink “to considerably speed up movement” (Maxroll). Keep Blood and Sand in blood stance."],
 ["bf3","Weapon: a two-handed axe. Woodsplitter at level 13 is a “real powerhouse”. Vendor recipe: Rare Rustic Sash + Blacksmith’s Whetstone + any 2H axe returns that axe with 50–64% increased Physical Damage."],
 ["bf4","Belt and rings: two Iron Rings and a Rustic Sash early (even at Normal rarity); Two-Stone Rings from Act 3."],
 ["bf5","Pick up Resolute Technique early so accuracy is never an issue, and Steadfast with the “Melee hits Fortify” mastery to avoid Fortify Support."],
 ["bf6","Don’t level Forbidden Rite or Cast when Damage Taken past level 1 (the PoB runs them at level 1). Take Unflinching (Cruel Lab) before swapping to Boneshatter."],
 ["bf7","Never click an Eater of Worlds altar with −% physical damage reduction. “The self-damage from Boneshatter will kill you if you do that.”"]]

hero={"eyebrow":"Path of Exile 1 · League start reference · Backup build","title":"Boneshatter Juggernaut: 3.30 launch guide (backup)","lede":f"The backup for GreySky, whose main is Earthshatter Berserker. Zizaran’s Boneshatter of Complex Trauma Juggernaut for softcore trade: the tanky, cheap option. It shares the Marauder route and Sunder with Earthshatter until the first lab. The Maxroll guide is 3.29 (updated 3 November 2026); the PoB carries Ziz’s own 3.30 notes. Audit: green, about 80% confidence."}
callouts=[{"kind":"warn","title":"The guide is 3.29, the PoB is 3.30-aware","html":f'Maxroll’s page says “3.29, Updated November 3, 2026”, and its last changelog line reads “Updated to 3.29: No changes required.” Ziz’s PoB adds a “3.30 CHANGES” note (recombinators, Soul Cores, Apothecary’s Gloves, Kaom’s Sign tips, Wickerman). We checked everything against the <a href="{NOTES}">official 3.30.0 notes</a>.'},
 {"kind":"info","title":"The one risk to plan around","html":"Boneshatter of Complex Trauma is a transfigured gem, and the Divine Font at the end of a lab is the only source: three random options, one craft per Normal, Cruel and Merciless lab. Plan to buy it if the labs don’t give it to you. See the gap list for the unknown price."}]

data={"slug":"boneshatter-juggernaut","name":"Boneshatter Juggernaut","class":"Marauder","ascendancy":"Juggernaut","status":"Backup 3.30",
 "statusNote":"Backup to Earthshatter Berserker (12 Nov 2026 head-to-head, about 60% confidence for Earthshatter). Tankiest and cheapest option, shares the Sunder campaign. Needs a transfigured gem from the lab Divine Font. 3.30 audit: green, about 80%.",
 "featured":False,"order":2,"storageKey":"poe-bs-jugg-330","pob":ZPOB,
 "summary":"Zizaran’s 3.29 Maxroll starter and PoB (3.30 notes). Sunder to Act 10, then Boneshatter of Complex Trauma: Trauma stacks, Endurance Charges and Untiring. Very tanky and cheap; weaker 3.30 community ranking and a transfigured-gem lottery.",
 "guideCredit":"Zizaran (Maxroll, 3.29, updated 3 Nov 2026) and his PoB",
 "hero":hero,"callouts":callouts,
 "before":[start,why,audit,changes,stages],
 "leveling":{"introHtml":lev_intro,"regex":regex,"acts":ACTS},
 "fastExtra":FAST,
 "after":[labs,gems,gear,endgame,switch,launch,gaps,sources]}
json.dump(data,open('/workspace/poe-guide-330/builds/boneshatter-juggernaut.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("ok")
