# -*- coding: utf-8 -*-
import json
from acts import ACTS
from html import escape as E
POB={"day1":"https://pobb.in/CIOiseTzGrbX","hive":"https://pobb.in/EJYQ350oaWgQ","clusters":"https://pobb.in/yBPekXqhOUit","hh":"https://pobb.in/YVI9BW4DZRoX","dbl":"https://pobb.in/8JX9SSSojYXl","dot":"https://pobb.in/7w6PsIVeeguZ","l100":"https://pobb.in/qTObtBs2iZdo"}
GUIDE="https://mobalytics.gg/poe/builds/penance-brand-ignite-elementalist-league-starter"
NOTES="https://www.pathofexile.com/forum/view-thread/4013680"
def q(text,cite="Official 3.30.0 notes"): return f'<blockquote class="quote">{text}<cite>{cite}</cite></blockquote>'
def tbl(head,rows): 
    h=''.join(f'<th>{x}</th>' for x in head); r=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in row)+'</tr>' for row in rows)
    return f'<div class="table-wrap"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'
def a(u,t=None): return f'<a href="{u}" target="_blank" rel="noopener">{t or u}</a>'
def copy(label,s): return f'<div class="copy-row"><span>{E(label)}</span><code>{E(s)}</code><button class="btn" type="button" data-copy="{E(s,quote=True)}">Copy</button></div>'
def checklist(group,items): return '<ul class="checklist" data-group="'+group+'">'+''.join(f'<li><label><input type="checkbox" id="{i}"><span>{t}</span></label></li>' for i,t in items)+'</ul>'

start={"id":"start","title":"How to use this guide","html":f'''
<p>This is a working reference for league start and the first weeks of mapping. It doesn’t replace the guide or Path of Building. Build data comes from animeprincess’s Mobalytics guide <a href="{GUIDE}" target="_blank" rel="noopener">[3.29] Penance Brand Ignite Elementalist Leaguestarter and Endgame</a>. That page was last updated 11 November 2026 at 5:12 a.m. America/Toronto and is still titled 3.29. Its 7 linked PoBs were decoded and checked against the <a href="{NOTES}" target="_blank" rel="noopener">official 3.30.0 patch notes</a>.</p>
<p><span class="tag-329">3.29</span> marks guide or PoB material. <span class="tag-330">3.30</span> marks lines quoted from the official notes. If the guide doesn’t say something (slot choice while leveling, exact lab level, prices), this page says so instead of guessing.</p>
<p>Where the walkthrough says “our suggestion,” the guide doesn’t say it. Gem quest and vendor sources for a Witch come from the <a href="https://github.com/HeartofPhos/exile-leveling" target="_blank" rel="noopener">Exile Leveling</a> quest tables (3.29 data). Checkboxes are saved in this browser only, separately for each build.</p>
<p class="copy-row"><span>Day-1 PoB:</span><code>{POB["day1"]}</code><button class="btn btn-gold" type="button" data-copy="{POB["day1"]}">Copy link</button><a class="btn" href="{POB["day1"]}" target="_blank" rel="noopener">Open</a></p>'''}

why={"id":"why","title":"Why Penance Brand Elementalist","html":f'''
<p>Your profile: softcore, limited playtime, about 2k hours. You want one character that is strong “all the way.” It should do most if not all content, Ubers included, not cap out at comfortable 2-stone. You played Winter Orb (Witch) last league and liked it. Toxic Rain Pathfinder was rejected for that reason and is kept as an <a href="/builds/toxic-rain-pathfinder">archived build</a>.</p>
<div class="verdict"><span class="verdict-dot"></span><div><p class="verdict-title">3.30 audit: GREEN, about 85% confidence</p><p>The build enters 3.30 effectively unchanged. The only notes lines that touch it are the Elementalist golem-aura nerfs. Re-running the guide’s PoBs with those values gives −1.5% to −2.3% DPS, about −3.5% to −4% energy shield, and about −2% armour. Audit finished 11 November 2026, about 7:50 a.m. America/Toronto.</p></div></div>
<h3>What the guide promises</h3>
<p><span class="tag-329">3.29</span> In the guide’s words: affordable, durable, smooth campaign progression, great mapping via Ignite Proliferation, easy unique gearing, and strong endgame upgrade paths. It also lists a screenwide explode with Obliteration and Lost Unity, and “Average early boss damage (good enough for 4 stones).” The budget version handles normal endgame. The Uber ceiling comes from the high-budget path: Headhunter, clusters, and Grace of the Goddess (an Uber Maven drop). The guide’s DoT-cap variant shows 36M Penance Brand DPS, with 3,073 life, 2,730 ES, 44,388 armour, 78% block, and 899K simulated EHP.</p>
<h3>The only 3.30 lines that touch it</h3>
{q("Summon Flame Golem: Golems now grant 15% increased Area of Effect (previously 20%), and Golems now grant 15-24% increased Damage at gem levels 1-20 (previously 20-29%). Summon Lightning Golem: Golems now grant 8% increased Attack and Cast Speed (previously 10%). Summon Stone Golem: Golems now grant 16% increased Defences (previously 20%).","Official 3.30.0 notes, Skill Gem Changes")}
<p>PoB re-run (headless Path of Building, 3.29 data with only the golem tables patched to these 3.30 values; combined DPS):</p>
{tbl(["PoB","3.29","3.30 golems","Change"],[[a(POB["day1"],"Day 1 pre-Hive"),"2.263M","2.226M","−1.6%"],[a(POB["hive"],"Day 2 Hive"),"3.305M","3.255M","−1.5%"],[a(POB["clusters"],"Day 3 Clusters"),"12.29M","12.06M","−1.8%"],[a(POB["hh"],"Day 4 Headhunter"),"13.55M","13.32M","−1.7%"],[a(POB["dbl"],"Day 5 Double clusters"),"21.77M","21.33M","−2.0%"],[a(POB["dot"],"DoT cap"),"38.50M","38.38M","−0.3%"],[a(POB["l100"],"Level 100"),"36.89M","36.06M","−2.3%"]])}
<p class="note">These are our recalculations, not official or guide numbers. The Elegant Hubris lookup was missing in the headless run, so expect about 1–2% noise. The campaign isn’t modelled; golems arrive in Act 4.</p>
<p><strong>No mention anywhere in the notes:</strong> Penance Brand, any brand mechanic, ignite, burning, Burning Damage, Combustion, Ignite Proliferation, Cruelty, Inspiration, Spellblade, Immolate, Flammability, Hex Bloom, any Herald, Chaos Golem, Elemental Overload, Mind Over Matter, Liege of the Primordial, Shaper of Storms, Shaper of Flames (outside Ruthless), Mastermind of Discord, or any unique the guide uses. There is no passive-tree change section, and no monster ignite, regen, or ailment-immunity change.</p>
<h3>Risks</h3>
<ul>
<li><strong>Fates and Grim Fates:</strong> the full modifier pool isn’t public. Nothing found targets DoT, ignite, or brands, or adds regen or ailment immunity, but this can’t be ruled out until launch.</li>
<li><strong>Explosion bug fix:</strong> {q("Fixed a bug where some explosion effects could explode the same corpse multiple times.")} If Obliteration or Lost Unity clear relied on this, clear could be a little worse. It wasn’t verified, and bossing is unaffected.</li>
<li><strong>Still a 3.29 guide:</strong> the author may change the tree after testing. No 3.30 PoB exists yet.</li>
<li><strong>Economy:</strong> Headhunter, Grace of the Goddess, and Venarius’ Astrolabe prices are 3.29-era. 3.30 changes Orb of Chance (much rarer, but far better at making uniques), so unique prices may shift.</li>
<li><strong>Heist farming:</strong> the guide’s level-60 Heist currency route meets several 3.30 Heist changes. See Endgame.</li>
</ul>
<p>Your main is now Earthshatter Berserker (chosen 12 November 2026 for a smoother first night, since most of your playtime is launch night and the days after). This page is the alternative: switch if you keep playing and want the higher Uber ceiling, or if Earthshatter goes red on launch day.</p>'''}

changes={"id":"changes","title":"What 3.30 changed around this build","html":f'''
<p>Everything below is quoted from the official 3.30.0 notes. Ruthless-only lines (for example Shaper of Flames “Hits always Ignite”) do <em>not</em> apply to softcore trade.</p>
<h3>Gem vendor prices (campaign)</h3>
{q("Skill Gems with a starting level requirement between level 28 and level 33 now sell for an Orb of Alteration (previously an Orb of Chance).")}
{q("Skill Gems with a starting level requirement between level 34 and level 37 now sell for an Orb of Alchemy (previously an Orb of Chance).")}
<p>That covers Firestorm, Penance Brand, and Raise Spectre (level 28), Inspiration and Swiftbrand (31), and all four golems (34).</p>
<h3>Heist (the guide’s level-60 farm)</h3>
{q("Rogue Markers, Contracts and Blueprints are no longer part of the core drop pool.")}
{q("Whakano now sells Contracts and rarely Blueprints for Gold once you are level 68 or higher. The level of Contracts and Blueprints offered is based on your current Atlas completion. In addition you can now reroll Whakano's shop with Gold.")}
{q("Normal Contracts sold by Whakano now cost Orbs of Alchemy instead of Orbs of Chance.")}
{q("Atlas Passive clusters related to Delve and Heist have been removed.")}
<h3>Gear-adjacent</h3>
<p>Opal Ring and Stygian Vise rare bases are now item-tier gated drops. Polaric Devastation (an Opal Ring unique) isn’t affected by that line. Apothecary’s Gloves got a damage-over-time multiplier implicit buff to +14–18% (a mild optional upgrade the guide doesn’t mention). The Orb of Binding was removed. Many fractured-item sources were removed.</p>
<h3>Pantheon upgrades</h3>
<p>Divine Vessels are now map currency that applies a Deified enchantment. The old Map Device fragment method from 3.29 guides is gone.</p>'''}

stage_rows=[
 [a(POB["day1"],"Day 1 — Pre-Hive"),"94","Obliteration wand (Rebuke of the Vaal on swap for Spellblade), Aegis Aurora, Polaric Devastation, Mark of Submission, Rumi’s Concoction, The Light of Meaning, The Red Nightmare. Penance Brand 6-link in a rare Saint’s Hauberk.","2.23M","Budget. The guide calls these its “inexpensive transitional” and budget options."],
 [a(POB["hive"],"Day 2 — Hive"),"94","Lost Unity replaces Mark of Submission and grants Herald of the Hive (level 30).","3.26M","Lost Unity is “primarily intended for the high-investment version.”"],
 [a(POB["clusters"],"Day 3 — Clusters + Timeless"),"94","Penance Brand moves to the helmet. Large and medium cluster jewels, Elegant Hubris, Grace of the Goddess.","12.06M","High. Grace drops from Uber Maven: “you should not expect to obtain one on day one—and potentially not even on day two.”"],
 [a(POB["hh"],"Day 4 — Headhunter"),"99","Headhunter, Archdemon Crown helmet, Citrine amulet, Cinderswallow Urn, Oriath’s End, Wine of the Prophet. The weapon in this PoB is Obliteration again.","13.32M","High (Headhunter)."],
 [a(POB["dbl"],"Day 5 — Double clusters"),"99","A second cluster setup, Stormshroud, Grace of the Goddess, Headhunter.","21.33M","High."],
 [a(POB["dot"],"DoT cap"),"99","Venarius’ Astrolabe, Grace of the Goddess, Headhunter. The guide’s card shows 36M Penance Brand DPS.","38.38M","Very high."],
 [a(POB["l100"],"Level 100 (author’s character)"),"100","Foulborn Headhunter, Maloney’s Mechanism (swap), spectres.","36.06M","Very high."],
]
stages={"id":"stages","title":"Progression stages","html":f'''
<p><span class="tag-329">3.29</span> These are the guide’s 7 PoBs in order. The DPS column is our 3.30-golem recalculation (see Why). <strong>The guide gives no chaos or divine prices for any stage</strong>, and 3.29 prices won’t carry over to a fresh league. The budget column uses the guide’s own words instead of numbers.</p>
{tbl(["Stage","Char level in PoB","What changes","DPS (3.30 golems)","Budget, per the guide"],stage_rows)}
<p>The guide also has eight Mobalytics variant tabs, each with its own tree and gems: Act 1–3 (up to the Firestorm swap), Normal Lab, Cruel Lab, Merc Lab, Penance Brand Swap, Penance Brand Herald of the Hive, High Budget Endgame, and DoT cap. The leveling trees are only in those tabs (use “Copy Code” on Mobalytics). They couldn’t be extracted for this page.</p>
<p>The guide’s video updates: league-starter guide, Infinite Explosions, Archdemon Helmet crafting, High Budget with Headhunter, DoT cap 38M+ with Venarius’ Astrolabe, and Explode Body Armour crafting. They’re linked from the Mobalytics page.</p>'''}

regex_note=f'The first string is copied exactly from the guide (“Act 1 Vendor Regex”). The link strings were generated with the open-source <a href="https://poe.re/vendor" target="_blank" rel="noopener">poe.re</a> generator code (<span class="mono" style="border:0;background:none;padding:0">OutputString.ts</span>), run locally with the matching options. Per that code, “me Sh” is a +1 fire spell gem wand, “singe” is +1 cold, and “s:.+sc” is any sceptre. The guide’s extra “Earn” fragment isn’t generated by current poe.re; its meaning is unverified.'
regex={"note":regex_note,"rows":[
 ["Guide Act 1 (MS boots, +1 fire/cold wands, sceptres)",'"Runn|rint|me Sh|singe|Earn|s:.+sc"'],
 ["3-link B-B-G or B-B-B + MS boots","b-b-g|b-[bg]-b|g-b-b|Runn|rint"],
 ["3-link B-B-R or B-B-B (Firestorm)","b-b-r|b-[br]-b|r-b-b"],
 ["4-link 3 blue 1 green (Freezing Pulse)","ts:.+(?=(\\S*g){1})(\\S*b){3}"],
 ["4-link 3 blue 1 red (Firestorm)","ts:.+(?=(\\S*r){1})(\\S*b){3}"],
 ["5-link 4 blue 1 red (Penance Brand)","ts:.+(?=(\\S*r){1})(\\S*b){4}"],
 ["Any 4-link","-\\w-.-"],
 ["MS boots 10% or 15%","Runn|rint"],
]}
lev_intro=f'''<p id="checkpoints"><span class="tag-329">3.29 guide</span> Play this act by act on a second monitor. Tick a line when you finish it; ticks are saved in this browser under this build only. Use <strong>I’m in Act</strong> to jump to and highlight your current act. Completed acts collapse on their own. Gear checkpoints (buy, leave) sit inside Acts 3, 5, 8, and 10, and the early-maps card is at the end of Act 10.</p>
<p>Gem progression follows the guide’s “Act 1–3” and “Normal Lab” variants: Freezing Pulse, then Firestorm (Gravicius, Act 3), then golems after Normal Lab, Anger and Steelskin–CwDT in Act 6, and Penance Brand in Act 10. Each gem’s Witch quest or vendor source and level come from Exile Leveling’s quest and gem tables. Zone order and quest hand-ins follow the Exile Leveling league-start route (Alira). <strong>The guide doesn’t say which item each campaign link goes in.</strong> Cards say “Main links (your best-linked item)” until the Day-1 PoB’s endgame slots apply.</p>
<p><span class="tag-330">3.30</span> The official notes don’t rewrite the campaign zone order, but they add Covens and Fates. Do rites, commit a Fate, and empower the area boss before you kill it. Expect extra bosses in some areas.</p>
<p>Socket colours: red = strength, green = dexterity, blue = intelligence. Each gem’s attribute comes from Exile Leveling’s gem table.</p>
<div class="callout info"><p class="lead">Anti over-leveling</p><p>Stay on the route. Don’t farm extra zones for experience or loot. One pass through the campaign.</p></div>'''

labs={"id":"labs","title":"Ascendancy, labs, bandit, pantheon, tree","html":f'''
<h3>Ascendancy order (guide)</h3>
<ol><li><strong>Liege of the Primordial</strong>: Normal Lab. Golems come right after.</li><li><strong>Shaper of Storms</strong>: Cruel Lab.</li><li><strong>Shaper of Flames</strong>: Merciless Lab.</li><li><strong>Mastermind of Discord</strong>: Uber Lab.</li></ol>
<p><span class="tag-330">3.30</span> None of these four is changed in the standard notes. The Shaper of Flames, Storms, and Winter changes are under Ruthless only.</p>
<h3>Lab timing</h3>
<p>The guide names variants “Normal Lab,” “Cruel Lab,” and “Merc Lab” but <strong>gives no character level or act</strong>. This page uses the Exile Leveling route placement:</p>
{tbl(["Lab","When (Exile Leveling route)","Guide gives"],[["Normal","Act 4, after Crystal Veins / An Indomitable Spirit","Variant 2 name only"],["Cruel","Act 7, after the Vaal City hand-ins, before the Temple of Decay","Variant 3 name only"],["Merciless","Act 10, before the Canals and Kitava","Variant 4 name only"],["Uber","Not specified by the guide or the route","—"]])}
<p>If Izaro is still dangerous, wait a few levels. The route timing isn’t a rule.</p>
<h3>Bandit</h3>
<p>Guide: “Help Alira for the 15% bonus to all Elemental Resistances.” Note that all 7 endgame PoBs are saved with bandit “None” (kill all, Eramir’s skill point). The guide text doesn’t mention switching. Whether to respec later is your call.</p>
<h3>Pantheon</h3>
<p>From the PoBs: major god <strong>Soul of the Brine King</strong> in all 7. Minor god <strong>Soul of Abberath</strong> in five (Day 1, 2, 4, 5, DoT cap) and <strong>Soul of Yugul</strong> in Day 3 and Level 100. The guide text doesn’t discuss pantheon. Upgrade with the 3.30 Divine Vessel / Deified-map method.</p>
<h3>Passive tree</h3>
<p>Endgame keystones in the PoBs: <strong>Elemental Overload</strong> and <strong>Mind Over Matter</strong>. Masteries used include Fire (+12% fire DoT multiplier; crits don’t inherently ignite with 100% increased hit damage vs ignited; exposure), Shield/Block (attack block also applies to spells), Armour+ES, Reservation, Mana, Lightning, DoT (Cruelty effect), Life, and Caster (cast speed per different non-instant spell). The leveling trees live in the guide’s Mobalytics variant tabs, not in these PoBs.</p>'''}

def gtable(rows): return tbl(["Slot","Links"],rows)
gems={"id":"gems","title":"Gem links by stage","html":f'''
<p><span class="tag-329">3.29</span> Campaign stages come from the guide’s act lists. Endgame stages come straight from the PoB skill groups (slot names are the PoB’s).</p>
<div class="tabs" role="tablist" aria-label="Gem stages">
<button type="button" role="tab" aria-selected="true" aria-controls="gem-a1">Acts 1–3</button>
<button type="button" role="tab" aria-selected="false" aria-controls="gem-fs">Firestorm</button>
<button type="button" role="tab" aria-selected="false" aria-controls="gem-pb">Penance Brand swap</button>
<button type="button" role="tab" aria-selected="false" aria-controls="gem-d1">Day 1 PoB</button>
<button type="button" role="tab" aria-selected="false" aria-controls="gem-dot">DoT cap PoB</button>
</div>
<div class="gem-panel" id="gem-a1" role="tabpanel"><p class="caption">Guide “Act 1 Skills” and “Act 2 Skills.”</p>{gtable([["Main","Freezing Pulse — Elemental Proliferation — Added Lightning Damage — Added Cold Damage"],["Movement","Frostblink — Arcane Surge (low level)"],["Shield","Shield Charge — Faster Attacks — Momentum (optional)"],["Utility","Holy Flame Totem; Flame Wall (optional); Frost Bomb; Clarity; Herald of Thunder; Arctic Armour (optional); Elemental Weakness (Act 3)"]])}</div>
<div class="gem-panel" id="gem-fs" role="tabpanel" hidden><p class="caption">Guide “New Main Skill” (Gravicius), then Act 4 and Act 6 additions.</p>{gtable([["Main","Firestorm — Elemental Proliferation — Combustion — Cruelty"],["Golems (after Normal Lab)","Summon Chaos Golem; Summon Flame Golem; Summon Stone Golem; Summon Lightning Golem"],["Act 6","Anger; Steelskin — Cast when Damage Taken"]])}</div>
<div class="gem-panel" id="gem-pb" role="tabpanel" hidden><p class="caption">Guide “Act 10 Skills.”</p>{gtable([["Main","Penance Brand — Ignite Proliferation — Combustion — Inspiration — Spellblade (only with Nycta’s Lantern, Rebuke of the Vaal, or Martyr of Innocence)"]])}</div>
<div class="gem-panel" id="gem-d1" role="tabpanel" hidden><p class="caption">{a(POB["day1"],"Day 1 Pre-Hive PoB")} skill groups.</p>{gtable([["Body Armour (6-link)","Penance Brand — Burning Damage — Inspiration — Cruelty — Ignite Proliferation — Combustion"],["Gloves","Summon Lightning Golem — Summon Flame Golem — Summon Stone Golem — Tempest Shield"],["Helmet","Flesh and Stone — Summon Chaos Golem; Steelskin — Cast when Damage Taken"],["Boots","Herald of Ash; Herald of Purity; Clarity — Decoy Totem"],["Shield (Aegis Aurora)","Shield Charge — Faster Attacks; Frost Bomb"],["Weapon (Obliteration)","Flame Surge — Arcane Surge — Flame Dash"],["Ring (Mark of Submission)","Flammability"],["Weapon swap","Frostblink — Arcane Surge; Flame Surge; Inspiration — Spellblade — Immolate"]])}</div>
<div class="gem-panel" id="gem-dot" role="tabpanel" hidden><p class="caption">{a(POB["dot"],"DoT cap PoB")} skill groups. The Archdemon Crown helmet supplies extra support through its own mods (for example “Supported by Level 20 Burning Damage”).</p>{gtable([["Helmet (Archdemon Crown)","Penance Brand — Inspiration — Ignite Proliferation — Cruelty"],["Body Armour","Raise Spectre — Flesh and Stone — Tempest Shield — Herald of Purity — Herald of Thunder — Herald of Ash"],["Gloves","Summon Lightning Golem — Summon Flame Golem — Summon Chaos Golem — Summon Stone Golem"],["Boots","Flammability — Hex Bloom; Herald of Ice — Herald of Agony"],["Weapon (Grace of the Goddess)","Molten Shell — Cast when Damage Taken; Flame Surge"],["Shield (Aegis Aurora)","Flame Dash — Shield Charge — Faster Attacks"],["Ring (Lost Unity)","Herald of the Hive (granted, level 30)"]])}</div>'''}

gear={"id":"gear","title":"Endgame uniques, flasks, jewels","html":f'''
<p><span class="tag-329">3.29</span> This is the guide’s “Endgame Unique Gearing” list. The “when” column is our reading of which PoB stage the item first appears in.</p>
{tbl(["Item","First in","Guide’s reason"],[
["Nycta’s Lantern / Rebuke of the Vaal / Martyr of Innocence","Day 1 (Rebuke on swap)","Excellent damage with Spellblade; the best accessible options before a premium weapon."],
["Obliteration","Day 1","Faster mapping and explosion clear. Remove Spellblade with it."],
["Grace of the Goddess","Day 3","High-budget endgame weapon. Drops from Uber Maven."],
["Mark of Submission","Day 1","Front-loaded curse automation and a substantial damage increase."],
["Polaric Devastation","Day 1","Left ring slot, for the large damage increase from Cover Enemies in Ash."],
["Lost Unity","Day 2","Herald-stacking ring; core of the final setup."],
["Honourhome","Guide text only","Strong budget helmet before a 6-link body; gem-level mods give cheap early damage."],
["Aegis Aurora","Day 1","Very strong once you have high armour and attack/spell block. Not a standalone defence."],
["Rumi’s Concoction","Day 1","Cheap extra attack and spell block on the way to block cap."],
["Cinderswallow Urn","Day 3/4","Strong offensive flask. It has several possible mods, so check the exact version before buying."],
["The Light of Meaning (Armour or Fire Damage)","Day 1","Usually inexpensive; large armour or a solid damage increase."],
["The Red Nightmare","Day 1","High-budget attack block, depending on socket and nearby nodes."],
["Elegant Hubris (Caspiro, Supreme Ostentation)","Day 3","Very high budget; makes room for herald-effect tattoos. Check the seed."],
["Headhunter / Venarius’ Astrolabe / Oriath’s End / Wine of the Prophet / Stormshroud","Day 4–DoT cap","In the PoBs; the guide text doesn’t discuss them individually."]])}
<p>Rare-item notes come from the PoBs, not guide prose. The Archdemon Crown helmet has +2 to socketed gems, “Supported by Level 20 Burning Damage,” and 30% more elemental damage. There’s an Ignite Proliferation glove implicit, a Citrine amulet with DoT multiplier and +1 to all gems, and DoT or fire DoT multiplier jewels. The guide has crafting videos for the Archdemon helmet and the explode body armour.</p>
<p>Flasks in the Day-1 PoB: Divine Life, Quartz, Quicksilver, Silver, and Rumi’s Concoction (Granite). Later: Cinderswallow (Silver), Wine of the Prophet (Gold), and Oriath’s End (Bismuth).</p>
<ul class="checklist" data-group="uniques">
<li><label><input type="checkbox" id="u-obl"><span>Obliteration (or a Spellblade weapon)</span></label></li>
<li><label><input type="checkbox" id="u-aegis"><span>Aegis Aurora + Rumi’s Concoction</span></label></li>
<li><label><input type="checkbox" id="u-polaric"><span>Polaric Devastation</span></label></li>
<li><label><input type="checkbox" id="u-mos"><span>Mark of Submission</span></label></li>
<li><label><input type="checkbox" id="u-lom"><span>The Light of Meaning</span></label></li>
<li><label><input type="checkbox" id="u-lu"><span>Lost Unity (Hive)</span></label></li>
<li><label><input type="checkbox" id="u-hh"><span>Headhunter</span></label></li>
<li><label><input type="checkbox" id="u-grace"><span>Grace of the Goddess</span></label></li>
</ul>'''}

endgame={"id":"endgame","title":"Endgame and Atlas farming","html":f'''
<h3>Map regex (guide)</h3>
<p>This filters out Elemental Reflect, No Life or Mana Regeneration, Reduced Chance to Block, and Monsters Avoid Elemental Ailments:</p>
{copy("Standard",'"!ilm|ur$|% of e|reg"')}
<p>Stricter. It also filters patches of consecrated ground (“can be annoying on bosses”) and −max res (“can kill you”):</p>
{copy("Stricter",'"!ents$|s of co|ur$|m resistances$|t reg"')}
<p class="note">Map mod wording could change in 3.30. Test the strings on your first map stack.</p>
<h3>Farming suggestions from the guide</h3>
<p><span class="tag-329">3.29</span> The guide’s only farming advice is: “At level 60 you have the option to start running heist and start farming currency,” with a <a href="https://www.youtube.com/watch?v=r4yNC-VwU_A&amp;t=18195s" target="_blank" rel="noopener">stream timestamp</a>. It has no Atlas tree or strategy section.</p>
<p><span class="tag-330">3.30</span> Heist changed. Contracts are no longer in the core drop pool. Whakano sells Contracts for Gold only from level 68, and his normal Contracts now cost Orbs of Alchemy. Heist Atlas clusters were removed (quotes under “What 3.30 changed”). Treat the level-60 Heist farm as <strong>unverified for 3.30</strong> until someone confirms it still works at launch.</p>
<h3>3.30 Atlas basics (official notes)</h3>
<p>Scarabs are gone. Threads replace them: use them at the Map Device to add a league mechanic, up to eight, with rising chances of strong transformative effects. Thread types: Abyss, Bestiary, Betrayal, Blight, Expedition, Incursion, Legion, Ritual, and Ultimatum, plus Frayed Thread. Shaped Regions grant free Threads, so use those first. The Atlas tree is rebuilt (start at the centre, 150 points), and Delve and Heist clusters are gone. With limited time, pick one mechanic you enjoy, path to it from the centre, and take the generic map, pack, and currency wheels on the way. The build guide gives no 3.30 Atlas advice.</p>
<h3>Covens and Fates</h3>
<p>Do the rites in each area, pick a Fate (each one raises both rewards and difficulty), and empower the boss before you kill it. Viscera from empowered bosses go on your Wickerman. Per the official FAQ (9 November 2026), you have to choose at the last encounter before you’re shown a new set of Fates.</p>'''}

launch={"id":"launchday","title":"Check on launch day","html":f'''
<p>Written 11 November 2026, morning, America/Toronto. Run through this before your first session. Ticks are saved in this browser only.</p>
<p><button class="btn btn-ghost" type="button" id="reset-progress">Clear this build’s checked steps</button></p>
{checklist("launch",[
("l1","Fates and Grim Fates list: read the full modifier pool (pathofexile.com/covens, poewiki, poedb). Look for any DoT reduction, regen, ailment or ignite immunity, or extra boss life. That is the main risk to the green verdict."),
("l2",f'Guide update: is the <a href="{GUIDE}" target="_blank" rel="noopener">Mobalytics guide</a> retitled 3.30, with a changed tree, gems, or ascendancy order? Prefer the author’s new version over this page.'),
("l3","A 3.30 PoB: once Path of Building Community ships 3.30 data, re-import the Day-1 PoB and compare DPS with the table under Why."),
("l4","Launch hour on pathofexile.com/covens (written posts only confirm 13 November 2026, PST)."),
("l5","The AP Leveling Spellcaster filter is updated for 3.30. Heist still works for currency at level 60 (see Endgame)."),
("l6","Create a Witch. Paste the Act 1 vendor regex. Freezing Pulse first; Added Lightning and Added Cold before Brutus."),
("l7","Bandit: help Alira. Labs: Liege, then Shaper of Storms, Shaper of Flames, Mastermind of Discord."),
("l8","After Kitava: recap resists for −60%, save the map regex, and buy the Day-1 uniques as currency allows."),
])}'''}

sources={"id":"sources","title":"Sources","html":f'''<div class="sources">
<a class="source-card" href="{GUIDE}" target="_blank" rel="noopener"><strong>animeprincess — Penance Brand Ignite Elementalist</strong><span>Mobalytics · 3.29 · updated 11 Nov 2026</span></a>
<a class="source-card" href="{NOTES}" target="_blank" rel="noopener"><strong>Official 3.30.0 patch notes</strong><span>pathofexile.com · 10 Nov 2026</span></a>
<a class="source-card" href="https://www.pathofexile.com/forum/view-thread/4013527" target="_blank" rel="noopener"><strong>Covens of Umbra FAQ</strong><span>pathofexile.com · 9 Nov 2026</span></a>
<a class="source-card" href="https://www.pathofexile.com/covens" target="_blank" rel="noopener"><strong>Covens landing page</strong><span>pathofexile.com</span></a>
''' + ''.join(f'<a class="source-card" href="{u}" target="_blank" rel="noopener"><strong>PoB — {n}</strong><span>pobb.in</span></a>' for n,u in [("Day 1 Pre-Hive",POB["day1"]),("Day 2 Hive",POB["hive"]),("Day 3 Clusters + Timeless",POB["clusters"]),("Day 4 Headhunter",POB["hh"]),("Day 5 Double clusters",POB["dbl"]),("DoT cap",POB["dot"]),("Level 100",POB["l100"])]) + '''
<a class="source-card" href="https://www.pathofexile.com/account/view-profile/xsnowingx-1952/item-filters" target="_blank" rel="noopener"><strong>AP Leveling Spellcaster filter</strong><span>pathofexile.com</span></a>
<a class="source-card" href="https://github.com/HeartofPhos/exile-leveling" target="_blank" rel="noopener"><strong>Exile Leveling route + gem tables (3.29)</strong><span>GitHub</span></a>
<a class="source-card" href="https://poe.re/vendor" target="_blank" rel="noopener"><strong>poe.re vendor regex</strong><span>OutputString.ts (veiset/poe-vendor-string)</span></a>
<a class="source-card" href="https://www.poewiki.net/wiki/Resistance" target="_blank" rel="noopener"><strong>poewiki Resistance (penalties)</strong><span>−30% after Act 5, −60% after Act 10</span></a>
</div>'''}

fast_extra=[
 ["pf1","Witch start: Freezing Pulse from Enemy at the Gate. Getting <strong>Added Lightning and Added Cold before Brutus</strong> is the guide’s top Act 1 priority."],
 ["pf2","Movement: Frostblink with a low-level Arcane Surge (right-click to stop it levelling), plus Shield Charge – Faster Attacks with a shield."],
 ["pf3","Bosses: drop Holy Flame Totem to tank hits and stand in its consecrated ground; Frost Bomb for boss damage; Flame Wall under packs and shoot through it."],
 ["pf4","Weapon: wands and sceptres. Use the guide’s Act 1 vendor regex for +1 fire or cold spell wands, and craft <em>Added Fire Damage to Spells</em> on a sceptre prefix once you have the Solaris Temple recipe (Act 3)."],
 ["pf5","Big swaps: Firestorm after Gravicius (Act 3), golems after Normal Lab, Penance Brand in Act 10. Buy the next main skill a bit early so it’s levelled. That’s our suggestion; the guide doesn’t say."],
]
data={"slug":"penance-brand-elementalist","name":"Penance Brand Ignite Elementalist","class":"Witch","ascendancy":"Elementalist","status":"Backup 3.30","statusNote":"Phil’s main since 12 Nov 2026 is Earthshatter Berserker. This is the alternative if he wants a higher Uber ceiling later. 3.30 audit: green, about 85%.",
 "featured":False,"order":2,"storageKey":"poe-pb-elem-330","pob":POB["day1"],
 "summary":"Ignite DoT caster from animeprincess’s guide. Freezing Pulse, then Firestorm, then Penance Brand in Act 10. Budget mapper on Day 1, with a documented path through Headhunter to DoT cap (36M) for Ubers.",
 "guideCredit":"animeprincess (Mobalytics, 3.29)",
 "hero":{"eyebrow":"Path of Exile 1 · League start reference · Backup build","title":"Penance Brand Ignite Elementalist: 3.30 launch guide","lede":"The backup guide for GreySky (your main since 12 November 2026 is Earthshatter Berserker): softcore, limited playtime, one character that should go all the way to Ubers, with a higher Uber ceiling than Earthshatter. All build data comes from animeprincess’s 3.29 guide and its 7 PoBs, checked against the official 3.30.0 notes. Audit: green, about 85% confidence; the golem nerf costs about 1.5–2.3% DPS.","pills":["Softcore trade","Witch → Elementalist","3.29 guide · checked vs 3.30.0","Launch Fri 13 Nov 2026 (PST)"]},
 "callouts":[{"kind":"warn","title":"This is a 3.29 guide checked against the 3.30.0 notes","html":f'The Mobalytics guide is still titled “[3.29]” (last updated 11 November 2026, 5:12 a.m. America/Toronto), and no 3.30 PoB exists yet. Everything build-specific here is the 3.29 guide plus our check against the <a href="{NOTES}">official 3.30.0 notes</a> (no 3.30.0a hotfix had been posted as of about 7:50 a.m. America/Toronto, 11 November 2026). If the author posts a 3.30 version, use it over this page.'}],
 "before":[start,why,changes,stages],
 "leveling":{"introHtml":lev_intro,"regex":regex,"acts":ACTS},
 "fastExtra":fast_extra,
 "after":[labs,gems,gear,endgame,launch,sources]}
json.dump(data,open('/workspace/poe-guide-330-site/builds/penance-brand-elementalist.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("ok")
