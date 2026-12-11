// PoE 2 1.0 — Sorceress Disciple of Varashta, Djinn commander. Backup (safest campaign).
// Compiled Thu Dec 10 2026 from the 1.0.0 patch notes (via the gamestar.de full-text mirror and poe2way), ds_lily's and Definitiv's
// [1.0] Mobalytics guides, guides-factory's 1.0 check of Navira's Fracturing, poexile's per-ascendancy 1.0 diff, and poe-vault (0.5.5).
// Rendered by build.mjs into dist/poe2/djinn-disciple.html. Own storageKey, nothing shared with other builds.
const U = '<span class="tag tag-unc" title="Creator claim, second-hand report or inference, not confirmed by GGG or by live 1.0 play">UNCONFIRMED</span>';
const O = '<span class="tag tag-off" title="From the official 1.0.0 patch notes (read through a full-text mirror)">OFFICIAL</span>';
const PEND = '<span class="tag tag-pend" title="Cannot be known until the tree and live data are out">PENDING</span>';
const a = (href, t) => `<a href="${href}" target="_blank" rel="noopener">${t}</a>`;
const NOTES = a("https://pathofexile2.com/community/post/683", "official 1.0.0 patch notes");
const DEF = a("https://mobalytics.gg/poe-2/builds/definitiv-guide-to-varashta-sorceress-the-perfect-allrounder", "Definitiv’s 1.0 guide");
const LILY = a("https://mobalytics.gg/poe-2/builds/djinn-sorceress-end-game", "ds_lily’s 1.0 endgame guide");

const GGG = a("https://github.com/grindinggear/poe2-skilltree-export", "GGG’s official tree export");
const T = '<span class="tag tag-off" title="Read from GGG’s official passive tree export (1.0.0 preview, Dec 10 2026)">TREE DATA</span>';
const mk = (name, kind = "sup") => ({ name, kind });
const card = (slot, tag, gems) => ({ slot, nlink: tag, gems });

export default {
  slug: "djinn-disciple",
  order: 2,
  storageKey: "poe2-1-0-djinn-disciple",
  title: "PoE 2 — 1.0 · Djinn Disciple of Varashta (backup)",
  status: "Backup",
  patch: "1.0.0 (official notes, Dec 7 2026 PST)",
  compiled: "Thu Dec 10 2026 (America/Toronto)",
  listBlurb: "Sorceress → Disciple of Varashta (Djinn commander)",
  homeBlurb: "The low-stress launch character: caster spells to the Act 2 trial, then Kelari the sand Djinn does the work while you stay back. Campaign untouched by 1.0; endgame lost the Archon of Undeath and Muster bonuses, so it is tanky and steady rather than broken.",
  stageWord: "Act",
  // Fill with the creator's 1.0 build planner URL on launch day; null shows a "pending" pill in the hero.
  planner: null,
  quickLinks: [["trial", "Trial cheat sheet"], ["bossing", "Boss rotation"]],
  levelingIntro: `Act by act, zone by zone. The bar at the bottom of the screen always shows your current act, the next step and your skills: press <strong>✓ Done</strong> as you go. Every act ends at a good place to stop. Bold zones have a permanent reward. Passive notables to aim for are in <a href="#tree">Passive tree</a> (official data); a full point-by-point tree waits for the creator planner ${PEND}.`,
  hero: {
    eyebrow: "Path of Exile 2 · Full Release 1.0 · Conquerors of Wraeclast",
    title: "Djinn Disciple of Varashta",
    lede: "Phil’s backup character (the launch pick is the <a href=\"/poe2/sword-knight\">sword Duelist</a>), kept for short sessions: spells until the Act 2 trial (about level 21), then you command immortal Djinn that take the hits and do the damage while you stand back. <strong>Honest status:</strong> the campaign is untouched by 1.0, but the endgame lost its two biggest multipliers (Archon of Undeath and Muster now only help Undead minions). Creators call it “nerfed, but still strong” and “very tanky”.",
    pills: ["PoE 2 only", "Patch 1.0.0", "Softcore trade", "Launch Fri Dec 11 · 2 PM Toronto", "Low stress", "Compiled Dec 10 2026"],
  },
  callouts: [
    { kind: "info", title: "Why it’s the safe backup",
      html: `Minions draw aggro and block projectiles, so a tired evening session doesn’t end in deaths. Djinn are immortal, so there is nothing to resummon. The build needs very little gear in the campaign, and none of its campaign skills were nerfed. Creator verdicts after the notes: ${DEF} says “no longer S+ tier, but still viable for campaign and endgame”; ${LILY} says it is “back in line with how it was before archon was introduced, so not ridiculously OP but still very tanky.” ${U}` },
    { kind: "warn", title: "What 1.0 took away (read before you plan the endgame)",
      html: `Muster now only boosts <em>Undead</em> minions, and the Archon of Undeath buff now grants 25% more <em>Undead</em> Minion Damage (previously all Minion Damage) ${O}. Djinn are not Undead, so the old trick of filling Spirit with one of every minion type and spamming commands under Archon no longer pays off. One 1.0 breakdown says that with Archon up and eight minion types a command used to hit nearly twice as hard and come back three times as fast (${a("https://poexile.com/news/what-1-0-changes/classes/", "poexile")}) ${U}. Plan the endgame around Kelari and Navira, not Archon.` },
    { kind: "info", title: "How to read the tags",
      html: `${O} = from the ${NOTES}. ${U} = a creator claim, a second-hand summary or my inference. ${PEND} = cannot be known until the tree and live data are out. Untagged lines are what several creator guides agree on.` },
  ],
  before: [
    {
      id: "changes", title: "1.0 changes for this build",
      html: `
<ul class="checklist" data-group="start">
  <li><label><input type="checkbox" id="dj-char"><span>Character created in <strong>Conquerors of Wraeclast (softcore)</strong>, class <strong>Sorceress</strong>. Launch times and the launch-night list are on the <a href="/poe2">PoE 2 plan page</a>.</span></label></li>
  <li><label><input type="checkbox" id="dj-gold"><span>Know the money rule: <strong>save about 7,000 gold</strong> before the Act 2 trial for the passive respec into minions (Definitiv) ${U}.</span></label></li>
</ul>
<h3>Hits to the Djinn ${O}</h3>
<ul>
  <li><strong>Muster</strong> no longer grants 7% more damage per type of Reviving Minion to all minions; it now only counts and boosts <em>Undead</em> minions. A new “Undead” type was added to skeletons, spectres, Raise Zombie and similar skills.</li>
  <li><strong>Archon of Undeath</strong> now grants 25% more <em>Undead</em> Minion Damage (previously Minion Damage). Guides also report its command cooldown bonus now only helps Undead minions’ commands ${U}.</li>
  <li><strong>Jewels</strong> can no longer roll Critical Hit Chance; creators say Critical Weakness from Kelari’s skills is also weaker. The build barely invests in crit, so this is minor (Definitiv) ${U}.</li>
  <li><strong>Instruments of Power</strong> (equip a Focus with a Staff) is weaker: runes and soul cores in the Focus now count half (poexile) ${U}. Not used in this plan.</li>
</ul>
<h3>Unchanged or better</h3>
<ul>
  <li><strong>Kelari, Navira and Ruzhan themselves</strong> and the Disciple notables this plan uses are not changed by the notes (guides-factory, geekyinc) ${U}.</li>
  <li><strong>Ruzhan’s Trap</strong> is renamed <strong>Ruzhan’s Gambit</strong> (name only), and some Detonator skills can now detonate Ruzhan’s Brand ${O}.</li>
  <li><strong>Kelari’s Malediction</strong>: beetles now come more often with Cooldown Recovery instead of being slowed by Skill Effect Duration ${O}.</li>
  <li><strong>Gem quality</strong> of Persistent Minion gems now also applies to the skills those minions use when commanded ${O}.</li>
  <li><strong>Brutality I/II</strong> now give Damage as Extra and no longer prevent Chaos Damage, so they work with Kurgal’s Leash; a new <strong>Puppet Master</strong> support helps build early stacks (Definitiv) ${U}.</li>
</ul>
<h3>Leveling-skill changes ${O}</h3>
<ul>
  <li><strong>Contagion</strong>: 20% more Area of Effect (was 50%). <strong>Spark</strong>: projectiles fired together can hit the same target only once per second. <strong>Ember Fusillade</strong>: 40% less duration and 25% less damage. All three still work for Acts 1–2; just expect a bit less.</li>
  <li><strong>Essence Drain</strong> damage over time is 16.5–454.8 per second from gem levels 3–20 (was 19.3–443.5): slightly weaker early, better late.</li>
  <li><strong>Skeletal Cleric</strong> now makes minions take 20% reduced damage (was 40%); <strong>Skeletal Sniper</strong>’s Gas Arrow command cooldown is 4 s (was 6 s); <strong>Bind Spectre</strong> costs up to 35% less Spirit.</li>
</ul>`,
    },
    {
      id: "build", title: "The build at a glance",
      html: `
<dl class="props">
<dt>Class</dt><dd>Sorceress → <strong>Disciple of Varashta</strong> (first ascension: Act 2 Trial of the Sekhemas, about level 21)</dd>
<dt>Acts 1–2</dt><dd>Caster: Spark → Essence Drain + Contagion for packs, Frost Bomb for Exposure, <strong>Bonestorm</strong> from level 14 for bosses</dd>
<dt>From Act 2</dt><dd><strong>Kelari</strong> (sand Djinn): Kelari’s Brutality for packs, Kelari’s Deception for burst. Later <strong>Navira</strong> (Navira’s Fracturing) for map clear or <strong>Ruzhan</strong> (Ruzhan’s Gambit) for bosses</dd>
<dt>Spirit</dt><dd>Djinn are persistent minions in your presence; Spirit goes to cheap persistent minions that body-block (Skeletal Snipers/Clerics) and, later, auras. Check the in-game Spirit cost of the Djinn when you ascend ${PEND}</dd>
<dt>Defence</dt><dd>Energy Shield, resistances, minions in front of you; later The Fourth Teaching / Sacred Rituals and possibly Chaos Inoculation</dd>
<dt>Buttons</dt><dd>Creators call it “button-heavy”: 3–5 command skills. It also works well on controller (Definitiv) ${U}</dd>
<dt>Biggest risks</dt><dd>Endgame damage ceiling is lower than in Early Access; no creator PoB on the 1.0 tree yet ${PEND}; Navira’s map clear wants extra Chilled Ground (Frost Nexus) and some budget</dd>
</dl>
<h3>How the Djinn work</h3>
<ul>
  <li><strong>Each Djinn takes two ascendancy points</strong> to be useful: the Barya node gives you the Djinn and its basic command, and a second point gives it a specialised skill. Each Djinn can take up to three more skills (Definitiv) ${U}.</li>
  <li><strong>Djinn are immortal</strong> and fight beside you; you fire their abilities as <em>command skills</em> on cooldown.</li>
  <li><strong>What scales them:</strong> only <em>minion</em> modifiers (+levels of minion skills, minion damage, “Allies in your Presence” on sceptres). Your own spell damage and cooldown modifiers do not affect them (Definitiv) ${U}. Cold, fire or physical spell levels on a wand don’t level them (ds_lily, 0.5 note) ${U}.</li>
  <li><strong>Djinn get more support sockets</strong> at character levels 40, 65 and 90 (ds_lily, 0.5 note) ${U}.</li>
</ul>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Djinn</th><th>Skill</th><th>What it does</th><th>When</th></tr></thead>
<tbody>
<tr><td rowspan="2"><strong>Kelari</strong>, the Tainted Sands (physical)</td><td>Kelari’s Brutality <em>(comes with Barya of Kelari)</em></td><td>Piercing projectile that leaves 12 erupting blades; Maims. 5 s cooldown, 2 uses. Kelari’s hits apply Critical Weakness and have +50% critical damage bonus ${T}. Your pack clear in the campaign.</td><td>Act 2</td></tr>
<tr><td>Kelari’s Deception</td><td>Blast at the target that leaves a clone; casting again while a clone lives makes it explode. <strong>50% more damage per consecutive use, up to 300%</strong>; 5 s cooldown, 3 uses ${T}. Hold it on bosses.</td><td>Act 2 (second point)</td></tr>
<tr><td rowspan="2"><strong>Navira</strong>, the Last Mirage (cold)</td><td>Navira’s Embrace <em>(comes with Barya of Navira)</em></td><td>Bubble that absorbs 70% of damage from enemies outside it and leaves <strong>Chilled Ground for 6 s</strong>; 15 s cooldown. Every Navira command also gives nearby allies 10% increased Mana Regeneration ${T}.</td><td rowspan="2">Second or third ascension</td></tr>
<tr><td>Navira’s Fracturing</td><td>Fractures Chilled Ground with enemies on it within 6 m: big cold hit, 200% more Freeze buildup; 5 s cooldown ${T}. Embrace gives it ground every 15 s; guides add Frost Nexus on Kelari’s Deception for ground in between ${U}.</td></tr>
<tr><td rowspan="2"><strong>Ruzhan</strong>, the Blazing Sword (fire)</td><td>Ruzhan’s Brand <em>(comes with Barya of Ruzhan)</em></td><td>Passive part: Ruzhan swings (Ruzhan’s Zealotry, applies Exposure) when you use a damaging skill, and deals 10% more damage per damaging skill you used recently. Command: a brand that detonates after 3 s, 50% more damage against Burning enemies ${T}.</td><td rowspan="2">Second ascension option</td></tr>
<tr><td>Ruzhan’s Gambit (was Ruzhan’s Trap)</td><td>He hurls his greatsword and leaves 8 runes; enemies stepping on one get a fire tornado. 8 s cooldown ${T}. Good on bosses that stand still and on mechanics.</td></tr>
</tbody></table></div>
<p class="note">Each Djinn has two more skills you can take instead (Kelari’s Judgement / Malediction, Navira’s Well / Oasis, Ruzhan’s Reckoning / Fury) ${T}; this plan doesn’t use them.</p>`,
    },
    {
      id: "tree", title: "Passive tree (official data, Dec 10)",
      html: `
<p class="note">GGG published the 1.0 tree on Dec 10 at 7:12 PM Toronto (${GGG}, labelled “1.0.0 preview”). Everything tagged ${T} below is read straight from it. Point counts are the shortest path from the Witch/Sorceress start, counting the notable. There is no creator PoB for 1.0 yet, so the order is my reading of the tree: check it against the creator planner once it is out ${PEND}.</p>
<h3>Ascendancy: what 8 points buy ${T}</h3>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Pick</th><th>Cost</th><th>Path</th></tr></thead>
<tbody>
<tr class="hl-row"><td>Kelari (Barya + Kelari’s Deception)</td><td>2</td><td>Barya of Kelari sits on the start; each Djinn skill hangs off its Barya.</td></tr>
<tr><td>Second Djinn (Barya + one skill)</td><td>2</td><td>Same shape for Navira and Ruzhan.</td></tr>
<tr><td>The Fourth Teaching</td><td>2</td><td>20% increased max Energy Shield, then the notable: 40% more ES Recharge Rate on Low ES, −1 s to base ES recharge delay.</td></tr>
<tr><td>Sacred Rituals</td><td>+2 after Fourth Teaching</td><td>Another 20% ES node, then: 60% of current ES added to Armour for physical damage reduction.</td></tr>
<tr><td>Baryanic Leylines / Varashta’s Intuition / Instruments of Power</td><td>2 each</td><td>Time-Lost jewel radius / elemental damage taken from Mana first / Focus with a Staff.</td></tr>
</tbody></table></div>
<p><strong>So the plan is:</strong> Kelari (2) → second Djinn (2) → third Djinn (2) → Energy Shield + The Fourth Teaching (2). <strong>Sacred Rituals doesn’t fit</strong> with three Djinn; take it only if you drop the third Djinn.</p>
<h3>Main tree: notables worth heading for ${T}</h3>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Points</th><th>Notable</th><th>What it gives</th></tr></thead>
<tbody>
<tr><td>5</td><td>Pure Energy</td><td>30% increased maximum Energy Shield, +10 Intelligence</td></tr>
<tr><td>7</td><td>Dampening Shield / Rapid Recharge</td><td>28% ES and ES added to Stun/Ailment Threshold / faster ES recharge</td></tr>
<tr><td>10</td><td>Emboldening Lead</td><td>Minions deal 30% increased damage if <em>you</em> have Hit recently: keep a cheap spell in your rotation</td></tr>
<tr><td>10</td><td>Melding</td><td>40% increased maximum ES, 10% reduced maximum Mana</td></tr>
<tr><td>12</td><td>Deadly Swarm / Necrotised Flesh</td><td>Minion damage / minion life (helps the body-blockers, Djinn are invulnerable)</td></tr>
<tr class="hl-row"><td>14</td><td>Hidden Hand</td><td>35% surpassing chance for a Puppet Master stack whenever you use a Command skill</td></tr>
<tr class="hl-row"><td>15</td><td>At your Command</td><td>Minions deal 10% increased Command damage <strong>per type of Persistent Minion in your Presence</strong>: still rewards a few cheap minion types even without Muster</td></tr>
<tr><td>15</td><td>Armed Force</td><td>Minions deal 30% increased Physical damage (Kelari is physical)</td></tr>
<tr><td>15</td><td>Growing Swarm</td><td>Minions have 20% increased Area of Effect and Cooldown Recovery Rate (whether that speeds up commands is ${U})</td></tr>
<tr><td>16</td><td>Endless Dance</td><td>15% Mana Cost Efficiency of Command skills, +1 maximum Puppet Master stacks</td></tr>
<tr><td>16</td><td>Necromantic Talisman (keystone)</td><td>Your amulet’s bonuses apply to minions instead of you: endgame only</td></tr>
</tbody></table></div>
<p class="note">Leveling order I’d use: Pure Energy and Dampening Shield while you’re still a caster, then Emboldening Lead, Deadly Swarm and Armed Force right after the Act 2 respec, Hidden Hand and At your Command next, Melding when Energy Shield starts to matter.</p>`,
    },
    {
      id: "dad-mode", title: "Short-session tips",
      html: `
<ul class="checklist" data-group="dad">
  <li><label><input type="checkbox" id="dm-stop"><span>End every session at a waypoint or in town. Each act below ends at a trial or act boss, which makes a good place to stop; the bottom bar remembers where you were.</span></label></li>
  <li><label><input type="checkbox" id="dm-filter"><span>Loot filter set up before you log in (FilterBlade default; ds_lily suggests “auto adjust for class”). Fewer drops on screen means faster sessions.</span></label></li>
  <li><label><input type="checkbox" id="dm-trade"><span>Don’t trade on Friday night. Prices are chaotic on day 1; the campaign needs no traded gear. Buy upgrades on Saturday or Sunday if you need them.</span></label></li>
  <li><label><input type="checkbox" id="dm-stash"><span>Stash every sceptre, helmet or amulet with <strong>+level of all Minion Skills</strong> or Spirit you see before the trial. They are your swap gear.</span></label></li>
  <li><label><input type="checkbox" id="dm-side"><span>Side quests that give passive points or Spirit are worth it; everything else is optional when time is short.</span></label></li>
</ul>`,
    },
  ],
  stages: [
    {
      n: 1, title: "Caster to Ogham Manor", meta: "Spark → Essence Drain + Contagion",
      intro: "Plain caster all act. Spread Contagion, then Spark or Essence Drain through it; Frost Bomb on tougher packs for Exposure. Wand or staff with +level of all spell skills or % spell damage. Bold zones have a permanent reward; the rest is just the way through.",
      steps: [
        ["a1s1", "<strong>Clearfell:</strong> kill <strong>Beira of the Rotten Pack</strong> → +10% Cold Resistance. The <strong>Mysterious Campsite</strong> gives an uncut skill gem: take <strong>Contagion</strong> (and Frost Bomb when you get the next one)."],
        ["a1s2", "<strong>Mud Burrow:</strong> kill <strong>The Devourer</strong> → uncut skill gem + uncut support gem. Supports: Unleash on Contagion, then Chain I / Swift Affliction I on Essence Drain as they come."],
        ["a1s3", "Level 6: cut <strong>Essence Drain</strong> (or Volcano if you found a good level 2–3 Voltaic or Ashen Staff). Essence Drain + Contagion is your clear from here."],
        ["a1s4", "<strong>Hunting Grounds:</strong> kill <strong>Crowbell</strong> → +2 weapon set passive points."],
        ["a1s5", "<strong>Freythorn:</strong> kill <strong>The King in the Mists</strong> → <strong>+30 Spirit</strong>. Put it into Arctic Armour for now."],
        ["a1s6", "<strong>Ogham Farmlands:</strong> find <strong>Una’s Lute</strong> and bring it back → +2 weapon set passive points."],
        ["a1s7", "<strong>Ogham Manor:</strong> kill <strong>Candlemass, the Living Rite</strong> → +20 maximum Life, then finish the act. Good place to stop."],
        ["a1o1", "Optional: Ogham Village smithing tools → unlocks the salvage bench. Grelwood (Aregane’s Hut), Grim Tangle, Tomb of the Consort and the Gallows each have a support gem if you pass them.", true],
        ["a1o2", "Optional: movement-speed boots the moment you see them; Energy Shield and resistances on everything else.", true],
      ],
      setups: [
        card("Pack clear · cast first", "1 support", [mk("Contagion", "main"), mk("Unleash")]),
        card("Pack clear · from level 6", "2 supports", [mk("Essence Drain", "main"), mk("Chain I"), mk("Swift Affliction I")]),
        card("Levels 1–5 · then drop", "1 support", [mk("Spark", "main"), mk("Unleash")]),
        card("Exposure · tough packs", "no support needed", [mk("Frost Bomb", "main")]),
        card("Spirit · until the swap", "—", [mk("Arctic Armour", "main")]),
      ],
      note: `Zone rewards from the last Early Access campaign checklist (Mobalytics, 0.5) ${U}: 1.0 kept Acts 1–4 but moved the Interlude rewards, so a reward may sit somewhere else. Supports from ${DEF}.`,
    },
    {
      n: 2, title: "Bonestorm, then the trial and the swap to Kelari", meta: "ascend ~21",
      intro: "Bonestorm takes over bosses from level 14. After Balbala you have the key for the Trial of the Sekhemas: ascend, respec and from then on Kelari carries. The cheat sheet below has everything for the trial on one screen.",
      steps: [
        ["a2s1", "<strong>Vastiri Outskirts:</strong> the abandoned / devastated camp gives an uncut support gem: <strong>Living Lightning</strong> (Mawdun Mine is the other source)."],
        ["a2s2", "Level 14: <strong>Bonestorm</strong> from the tier 5 gem (Leitis’s reward per Definitiv). Put a <strong>Lesser Storm Rune</strong> in your staff or wand so Living Lightning works. Channel 2–3 s on bosses."],
        ["a2s3", "<strong>Traitor’s Passage:</strong> kill <strong>Balbala</strong> → <strong>Balbala’s Barya</strong>, the key for the Trial of the Sekhemas. The Bellchest here also has an uncut skill gem."],
        ["a2s4", "Before the trial: tick the <a href=\"#trial\">trial cheat sheet</a> (gold, supports, sceptre). Level 20–21 is the target."],
        ["a2s5", "<strong>Trial of the Sekhemas:</strong> choose <strong>Disciple of Varashta</strong>, take <strong>Barya of Kelari</strong> + <strong>Kelari’s Deception</strong>, respec, swap gear. Good place to stop."],
        ["a2s6", "<strong>Keth:</strong> kill <strong>Kabala, Constrictor Queen</strong> → +2 weapon set passive points."],
        ["a2s7", "<strong>Valley of the Titans:</strong> bring the relic to the altar → <strong>+1 charm slot</strong>; pick 30% increased charm charges gained."],
        ["a2s8", "<strong>Deshar:</strong> take the <strong>Final Letter</strong> from the corpse to Shambrin → +2 weapon set passive points. <strong>Spires of Deshar:</strong> touch the <strong>Sisters of Garukhan</strong> shrine → +10% Lightning Resistance."],
        ["a2s9", "Kill the act boss. Kelari’s Brutality for the adds, hold Kelari’s Deception for the big hits. Good place to stop."],
        ["a2o1", "Optional: Mawdun Quarry camp (Artificer’s Orb), Buried Shrines chests (ring with a matching rune), Deshar’s Watchful Twins (another Barya + loot).", true],
      ],
      setups: [
        card("Bosses · levels 14–21", "2 supports", [mk("Bonestorm", "main"), mk("Concentrated Area"), mk("Living Lightning")]),
        card("Kelari · after the trial", "your carry", [mk("Kelari’s Brutality", "main"), mk("Kelari’s Deception", "main"), mk("Supports: tier 1 + tier 2", "pend")]),
        card("Ascendancy", "points 1–2", [mk("Barya of Kelari", "node"), mk("Kelari’s Deception", "node")]),
      ],
      note: `Act 2 rewards from the 0.5 checklist ${U}. Endgame Kelari supports (guides-factory): Bidding II, Cooldown Recovery II, Kurgal’s Leash, Embitter, Frost Nexus ${U}. In the campaign, use what you have.`,
      html: `
<article class="cp-card trial-sheet" id="trial"><p class="cp-kicker">Trial cheat sheet · Act 2</p><h3>Everything for the first ascension</h3>
<ul class="checklist" data-group="trial">
  <li><label><input type="checkbox" id="tr-gold"><span><strong>~7,000 gold</strong> saved for the passive respec (Definitiv) ${U}.</span></label></li>
  <li><label><input type="checkbox" id="tr-gems"><span><strong>One tier 1 and one tier 2 support</strong> spare for Kelari.</span></label></li>
  <li><label><input type="checkbox" id="tr-scep"><span><strong>Sceptre</strong> with Spirit / +1 minion skills in your stash (a plain one if that’s all you found), plus any +minion helmet or amulet.</span></label></li>
  <li><label><input type="checkbox" id="tr-level"><span>Level <strong>20–21</strong> and <strong>Balbala’s Barya</strong> in your inventory.</span></label></li>
</ul>
<p><strong>In the trial:</strong> Bonestorm for the boss, Essence Drain + Contagion for packs. Pick <strong>Disciple of Varashta</strong>.</p>
<p><strong>Right after, in this order:</strong></p>
<ol>
  <li>Ascendancy points: <strong>Barya of Kelari</strong>, then <strong>Kelari’s Deception</strong>.</li>
  <li>Respec the tree toward minion damage and Energy Shield (creator planner once it’s updated) ${PEND}.</li>
  <li>Equip the <strong>sceptre</strong> and +minion pieces.</li>
  <li>Supports on Kelari; drop Arctic Armour if you need its Spirit.</li>
  <li>Keep Essence Drain or Bonestorm on a key for emergencies.</li>
</ol>
<p class="cp-rule">Then: Brutality for packs, hold Deception on anything big, stand back.</p>
</article>`,
    },
    {
      n: 3, title: "Second Djinn at the Trial of Chaos", meta: "Spirit +30 · second ascension",
      intro: "Kelari does the work; you pick up the permanent rewards and the second ascension. Ruzhan is the simple pick for the campaign; Navira is the map-clear pick that needs Chilled Ground. If unsure, Ruzhan now, Navira later.",
      steps: [
        ["a3s1", "<strong>Jungle Ruins:</strong> kill <strong>Mighty Silverfist</strong> → +2 weapon set passive points."],
        ["a3s2", "<strong>Venom Crypts:</strong> bring the <strong>Venom Vial</strong> to Servi → pick <strong>25% increased Stun Threshold</strong>."],
        ["a3s3", "<strong>Chimeral Wetlands:</strong> kill <strong>Xyclucian</strong> → <strong>Chimeral Inscribed Ultimatum</strong>, the key for the <strong>Trial of Chaos</strong>."],
        ["a3s4", "<strong>Trial of Chaos</strong> (second ascension). <strong>A (simple):</strong> Barya of Ruzhan + Ruzhan’s Gambit; he swings and applies Exposure whenever you use a damaging skill, Gambit handles bosses that stand still. <strong>B (clear + defence):</strong> Barya of Navira + Navira’s Fracturing; Navira’s Embrace bubble absorbs 70% of outside damage and makes the Chilled Ground Fracturing needs. Good place to stop."],
        ["a3s5", "<strong>Jiquani’s Machinarium:</strong> kill <strong>Blackjaw, the Remnant</strong> → +10% Fire Resistance."],
        ["a3s6", "<strong>Azak Bog:</strong> kill <strong>Ignagduk, the Bog Witch</strong> → <strong>+30 Spirit</strong> + an uncut Spirit gem. Spend it on cheap minions of <em>different types</em> (Skeletal Sniper, Skeletal Cleric): they body-block, and At your Command gives 10% command damage per type."],
        ["a3s7", "<strong>Aggorat:</strong> put the <strong>Sacrificial Heart</strong> on the altar → +2 weapon set passive points. Then finish the act. Good place to stop."],
        ["a3s8", "Level 30 check: Djinn killing fast and you aren’t dying? On track. Low damage? More +minion levels (sceptre, helmet, amulet), not more Djinn."],
        ["a3o1", "Optional: Sandswept Marsh Orok campfire (Lesser Jeweller’s Orb), Molten Vault (Mektul → reforging bench), Convalescence for Energy Shield recovery.", true],
      ],
      setups: [
        card("Option A · Ruzhan", "boss helper", [mk("Barya of Ruzhan", "node"), mk("Ruzhan’s Gambit", "node")]),
        card("Option B · Navira", "map clear", [mk("Barya of Navira", "node"), mk("Navira’s Fracturing", "node"), mk("Navira’s Embrace", "main")]),
        card("Spirit · body-blockers", "cheap", [mk("Skeletal Sniper", "main"), mk("Skeletal Cleric", "main")]),
      ],
      note: `Each Djinn costs exactly 2 points (Barya + one skill) ${T}. Muster no longer boosts the Djinn ${O}, but At your Command still counts minion types ${T}. Act 3 rewards from the 0.5 checklist ${U}.`,
    },
    {
      n: 4, title: "Kingsmarch, Energy Shield and the third ascension", meta: "defence",
      intro: "Act 4 is mostly defence pickups. Cap resistances before you leave it: Acts 5 and 6 are new and nobody knows how hard they hit yet.",
      steps: [
        ["a4s1", "<strong>Isle of Kin:</strong> kill the <strong>Blind Beast</strong> → Greater Rune (resistance rune if you need it)."],
        ["a4s2", "<strong>Journey’s End:</strong> kill <strong>Omniphobia, Fear Manifest</strong> (appears with the Dark Mists) → +2 weapon set passive points."],
        ["a4s3", `<strong>Whakapanu Island:</strong> kill the <strong>Great White One</strong> and take the <strong>Energy Shield</strong> option (guides for this build: 30% increased Energy Shield) ${U}.`],
        ["a4s4", "<strong>Halls of the Dead:</strong> finish all three trials → tattoo choice: take <strong>resistance</strong>."],
        ["a4s5", "<strong>Trial of the Ancestors:</strong> beat <strong>Yama the White</strong> → +2 weapon set passive points."],
        ["a4s6", "<strong>Abandoned Prison:</strong> Goddess of Justice → pick <strong>Mana</strong> flask recovery (commands cost mana)."],
        ["a4s7", `<strong>Third ascension</strong> when you get the next trial key: the Djinn you skipped in Act 3 (usually Navira’s Fracturing for maps). Where the third key sits in 1.0 is ${PEND}.`],
        ["a4s8", "Resistances capped, Energy Shield on every slot, then finish the act. Good place to stop."],
        ["a4o1", "Optional: Eye of Hinekora (pay respect → +5% maximum Mana), Singing Caverns clam (pearl → all-resistance amulet in town), Arastas bells (Exalts / Regals).", true],
      ],
      setups: [
        card("Kelari’s Deception · makes Chilled Ground", "supports", [mk("Kelari’s Deception", "main"), mk("Frost Nexus"), mk("Cooldown Recovery II")]),
        card("Navira’s Fracturing · shatters it", "supports", [mk("Navira’s Fracturing", "main"), mk("Cooldown Recovery II"), mk("Frost Nexus")]),
      ],
      note: `Act 4 rewards from the 0.5 checklist ${U}; the Interlude rewards that used to follow Act 4 were moved by 1.0 ${O}, and where they went is ${PEND}.`,
    },
    {
      n: 5, label: "5–6", title: "New acts, then maps", meta: "route pending",
      intro: "Acts 5 and 6 are new in 1.0 (24 areas, 18 new bosses per the patch summaries). No route exists yet: play them carefully, grab anything that says Spirit, resistance or passive points, and expect the Interlude rewards (including a third Spirit reward) to show up somewhere here. I’ll fill this act in from the first creator routes.",
      steps: [
        ["a5s1", "Before Act 5: resistances capped, Energy Shield up, mana flask with good recovery."],
        ["a5s2", `Take every permanent reward you see (Spirit, resistances, passive points, life). Note where they were so this page can be updated. ${PEND}`],
        ["a5s3", `<strong>Fourth ascension:</strong> 20% Energy Shield node + <strong>The Fourth Teaching</strong> (−1 s ES recharge delay, 40% more ES recharge on Low ES). With three Djinn there is no room for Sacred Rituals as well ${T}.`],
        ["a5s4", "Mapping loop: Navira’s Embrace (bubble + Chilled Ground) → Navira’s Fracturing, Kelari’s Deception and Brutality in between. Guides put Frost Nexus on Deception for more Chilled Ground. Without Navira: alternate Deception and Brutality, and drop Ruzhan’s Gambit on map bosses."],
        ["a5s5", "<strong>Chaos Inoculation</strong> only once your Energy Shield is solid, after the campaign."],
        ["a5s6", "Skip any item sold as “Archon of Undeath” or “Muster” tech for Djinn: those no longer work on them in 1.0."],
        ["a5o1", "Optional: Pain Offering for boss burst once you have the Spirit (see Bossing).", true],
      ],
      setups: [
        card("Ascendancy", "points 7–8", [mk("Energy Shield (20%)", "node"), mk("The Fourth Teaching", "node")]),
        card("Mapping", "two buttons", [mk("Kelari’s Deception", "main"), mk("Navira’s Fracturing", "main")]),
      ],
      note: `Guides-factory suggests Cooldown Recovery II as a partial replacement for the lost Archon cooldown recovery ${U}. Tree notables are in <a href="#tree">Passive tree</a>; jewels and anoint wait for creator PoBs ${PEND}.`,
    },
  ],
  after: [
    {
      id: "gear", title: "Gear priorities",
      html: `
<ul class="checklist" data-group="gear">
  <li><label><input type="checkbox" id="dg-pre"><span><strong>Before the trial:</strong> wand or staff with +level of all spell skills or % spell damage. A Voltaic Staff (lightning) or Ashen Staff (fire) works; a Makeshift Crossbow with +2 projectile skills is an alternative if you have the attributes.</span></label></li>
  <li><label><input type="checkbox" id="dg-scep"><span><strong>Sceptre (main hand after the swap):</strong> Spirit, then +level of all Minion Skills, then “Allies in your Presence deal increased damage”. Check vendors and the gamble vendor often.</span></label></li>
  <li><label><input type="checkbox" id="dg-minlvl"><span><strong>+level of all Minion Skills</strong> on helmet and amulet: the biggest Djinn damage boost while leveling.</span></label></li>
  <li><label><input type="checkbox" id="dg-es"><span><strong>Energy Shield and resistances</strong> everywhere else; Focus (or a shield) in the off hand.</span></label></li>
  <li><label><input type="checkbox" id="dg-boots"><span><strong>Boots:</strong> movement speed.</span></label></li>
  <li><label><input type="checkbox" id="dg-flask"><span><strong>Flasks and charms:</strong> a mana flask with increased recovery (commands cost mana); charms for stun or freeze if you keep getting locked down.</span></label></li>
</ul>
<p class="note">Twink items (only if you already own them, not on day 1): Lifesprig, Luminous Pace, Goldrim, a +2 minion skill Trenchtimbre. Endgame items quoted by guides (Shrine Sceptre with Spirit and minion levels, two Evergrasping Rings, Lavianga’s Spirits mana flask, Xipocado’s Soul Core of Dominion) are for later; prices are unknown until the economy settles. ${U}</p>`,
    },
    {
      id: "defences", title: "Defences",
      html: `
<ul>
  <li><strong>Minions first:</strong> Djinn and skeletons draw aggro and block projectiles. Loyalty on a minion lets it take some of your damage (poe-vault) ${U}.</li>
  <li><strong>Energy Shield</strong> as your main pool; Convalescence early for recovery, later The Fourth Teaching (recharge delay 3 s → 2 s) plus Faster Start of Recharge (Definitiv) ${U}.</li>
  <li><strong>Sacred Rituals</strong> for physical mitigation through Energy Shield; elemental resistances capped as usual.</li>
  <li><strong>Chaos Inoculation</strong> in maps: immune to chaos damage, so Energy Shield isn’t drained twice as fast by chaos. Definitiv notes it also stops poison and bleed damage, which he calls a bug that may be fixed ${U}.</li>
  <li><strong>Acts 5 and 6 are new</strong> in 1.0 ${O}: carry more defence than feels necessary the first time through.</li>
</ul>`,
    },
    {
      id: "bossing", title: "Bossing rotation",
      html: `
<div class="rot"><ol class="rot-steps">
  <li><span class="rot-n">1</span><div><strong>Pre-place Pain Offering</strong> if you run it (later; skip it in the early campaign).</div></li>
  <li><span class="rot-n">2</span><div><strong>Use another command first</strong> (Kelari’s Brutality, Ruzhan’s Gambit or Navira) to build <strong>Puppet Master</strong> stacks: each stack adds command skill speed and minion damage (Definitiv) ${U}.</div></li>
  <li><span class="rot-n">3</span><div><strong>Hold Kelari’s Deception</strong> to burst the boss.</div></li>
  <li><span class="rot-n">4</span><div><strong>Kelari’s Brutality</strong> while Deception recharges; Ruzhan’s Gambit if the boss stands still.</div></li>
  <li><span class="rot-n">5</span><div><strong>Move.</strong> You don’t need to stand in melee range: stay back and dodge; the Djinn keep fighting.</div></li>
</ol></div>
<p class="note">Older guides open with “trigger Archon of Undeath, then spam Deception”. That no longer helps the Djinn in 1.0 ${O}, so it is left out here.</p>`,
    },
    {
      id: "fallback", title: "If it doesn’t click",
      html: `
<p>Give it until the end of Act 3. If the button count or the pacing bothers you:</p>
<ul>
  <li><strong>Lightning Arrow Deadeye</strong> (Ranger): Lightning Arrow’s attack speed was raised to 100% of base in 1.0, and Fubgun published a 1.0 leveling guide on Dec 7 he calls easy and SSF-viable. Squishier early. ${U}</li>
  <li><strong>Shield Wall Warbringer</strong> (Warrior): the safest melee start after the notes (all Warbringer changes are buffs per geekyinc) ${U}.</li>
  <li><strong>The sword Duelist</strong>: your launch character on <a href="/poe2/sword-knight">its own page</a>.</li>
</ul>`,
    },
    {
      id: "sources", title: "Sources and what is unverified",
      html: `
<ul>
  <li>${NOTES} (Dec 7 2026 PST). The official page needs JavaScript, so the lines tagged ${O} were read through the full-text mirror on ${a("https://www.gamestar.de/artikel/path-of-exile-2-patchnotes,3464698,seite2.html", "gamestar.de")} and ${a("https://www.poe2way.com/patch-notes/1.0.0", "poe2way")}.</li>
  <li>${GGG} (1.0.0 preview, pushed Dec 10 2026 7:12 PM Toronto): ascendancy nodes, costs and Djinn skill text tagged ${T}.</li>
  <li>Creator guides tagged 1.0: ${DEF} (Starter, Endgame, SSF; he says the written guide is about 90% up to date) · ${LILY} (Dec 9) · ${a("https://mobalytics.gg/poe-2/builds/djinn-sorceress-leveling", "ds_lily’s leveling guide")} (tagged 1.0 on Dec 10, but the copy I could read still had 0.5 text) · ${a("https://mobalytics.gg/poe-2/profile/p4wnyhof/builds/archon-djinn-blaster-super-speed", "P4wnyhof’s Archon Djinn Blaster")} (gems unchanged from 0.5.5).</li>
  <li>1.0 diffs: ${a("https://poexile.com/news/what-1-0-changes/classes/", "poexile class changes")} · ${a("https://guides-factory.com/guides/poe2-disciple-of-varashta-build", "guides-factory Navira’s Fracturing 1.0 check")} · ${a("https://www.geekyinc.com/path-of-exile-2-best-league-starter-builds-1-0/", "geekyinc starter list")} (which calls the Djinn untouched; that is true for the campaign only).</li>
  <li>Older guides used for campaign details: ${a("https://www.poe-vault.com/poe2/sorceress/disciple-of-varashta/djinn-commander-leveling-build", "poe-vault Djinn Commander")} (0.5.5, flagged “needs a 1.0 update”) · ${a("https://poe2hub.net/builds/sorceress/disciple-of-varashta/", "poe2hub")}.</li>
  <li><strong>Unverified:</strong> I could not read Maxroll’s Djinn guide (blocked), watch videos or reach Reddit. Quest reward locations may have moved now that Acts 5–6 replace the Interludes ${O}. The tree is out (preview export), but there are no 1.0 PoBs or poe.ninja data yet ${PEND}. The Reddit post announcing the tree couldn’t be opened from here; the data came straight from GGG’s GitHub.</li>
</ul>`,
    },
  ],
};
