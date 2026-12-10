// PoE 2 1.0 — Sorceress Disciple of Varashta, Djinn commander. Launch-weekend pick (safest campaign).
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

const mk = (name, kind = "sup") => ({ name, kind });
const card = (slot, tag, gems) => ({ slot, nlink: tag, gems });

export default {
  slug: "djinn-disciple",
  order: 1,
  featured: true,
  storageKey: "poe2-1-0-djinn-disciple",
  title: "PoE 2 — 1.0 · Djinn Disciple of Varashta (launch-weekend pick)",
  status: "Launch pick · weekend",
  patch: "1.0.0 (official notes, Dec 7 2026 PST)",
  compiled: "Thu Dec 10 2026 (America/Toronto)",
  listBlurb: "Sorceress → Disciple of Varashta (Djinn commander)",
  homeBlurb: "The low-stress launch character: caster spells to the Act 2 trial, then Kelari the sand Djinn does the work while you stay back. Campaign untouched by 1.0; endgame lost the Archon of Undeath and Muster bonuses, so it is tanky and steady rather than broken.",
  levelingIntro: `Four stages, each ending at a natural stopping point (a trial or an act boss), so a short session can always end somewhere clean. The 1.0 passive tree is not published yet, so there are no point-by-point tree lists: use the creator’s build planner once it is updated. ${PEND}`,
  hero: {
    eyebrow: "Path of Exile 2 · Full Release 1.0 · Conquerors of Wraeclast",
    title: "Djinn Disciple of Varashta",
    lede: "Phil’s launch-weekend character, picked for short sessions: spells until the Act 2 trial (about level 21), then you command immortal Djinn that take the hits and do the damage while you stand back. <strong>Honest status:</strong> the campaign is untouched by 1.0, but the endgame lost its two biggest multipliers (Archon of Undeath and Muster now only help Undead minions). Creators call it “nerfed, but still strong” and “very tanky”.",
    pills: ["PoE 2 only", "Patch 1.0.0", "Softcore trade", "Launch Fri Dec 11 · 2 PM Toronto", "Low stress", "Compiled Dec 10 2026"],
  },
  callouts: [
    { kind: "info", title: "Why this one for launch weekend",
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
<dt>Biggest risks</dt><dd>Endgame damage ceiling is lower than in Early Access; tree changes unknown until launch ${PEND}; Navira’s map clear needs a Chilled Ground setup and some budget</dd>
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
<tr><td rowspan="2"><strong>Kelari</strong>, the Tainted Sands</td><td>Kelari’s Brutality</td><td>Multi-hit area attack on a short cooldown: your pack clear in the campaign</td><td>Act 2 (Barya of Kelari)</td></tr>
<tr><td>Kelari’s Deception</td><td>Big burst; hold it on bosses. Hits apply Critical Weakness. P4wnyhof reports consecutive casts ramp up to 300% damage ${U}</td><td>Act 2 (second point)</td></tr>
<tr><td><strong>Navira</strong>, the Last Mirage</td><td>Navira’s Fracturing</td><td>Shatters Chilled Ground under enemies for screen-wide clear, 5 s cooldown. Needs Chilled Ground first (Kelari’s Deception + Frost Nexus support, or Ice Nova) ${U}</td><td>Third ascension or later</td></tr>
<tr><td><strong>Ruzhan</strong>, the Blazing Sword</td><td>Ruzhan’s Gambit (was Ruzhan’s Trap)</td><td>Your self-cast spells trigger his sword swing, which applies Exposure; Gambit places fire traps that become tornadoes. Good on stationary bosses and mechanics (poe-vault, 0.5.5) ${U}</td><td>Second ascension option</td></tr>
</tbody></table></div>`,
    },
    {
      id: "dad-mode", title: "Short-session tips",
      html: `
<ul class="checklist" data-group="dad">
  <li><label><input type="checkbox" id="dm-stop"><span>End every session at a waypoint or in town. Each stage below ends at a trial or act boss, which makes a good place to stop.</span></label></li>
  <li><label><input type="checkbox" id="dm-filter"><span>Loot filter set up before you log in (FilterBlade default; ds_lily suggests “auto adjust for class”). Fewer drops on screen means faster sessions.</span></label></li>
  <li><label><input type="checkbox" id="dm-trade"><span>Don’t trade on Friday night. Prices are chaotic on day 1; the campaign needs no traded gear. Buy upgrades on Saturday or Sunday if you need them.</span></label></li>
  <li><label><input type="checkbox" id="dm-stash"><span>Stash every sceptre, helmet or amulet with <strong>+level of all Minion Skills</strong> or Spirit you see before the trial. They are your swap gear.</span></label></li>
  <li><label><input type="checkbox" id="dm-side"><span>Side quests that give passive points or Spirit are worth it; everything else is optional when time is short.</span></label></li>
</ul>`,
    },
  ],
  stages: [
    {
      n: 1, title: "Levels 1–21 · Acts 1–2 (to the trial)", meta: "caster",
      intro: "Play a plain caster until the Act 2 trial. Contagion spreads through kills; Spark or Essence Drain finishes packs; Frost Bomb applies Exposure on tougher enemies; Bonestorm from level 14 handles bosses (channel 2–3 seconds). Gear: +level of all spell skills on a wand or staff, or % spell damage.",
      steps: [
        ["d1s1", "Level 1: Spark. Get Frost Bomb and Contagion from the Mysterious Campsite early in Act 1. Spread Contagion, then Spark through it."],
        ["d1s2", "Level 6: Essence Drain (or Volcano if you have a good level 2–3 Voltaic or Ashen Staff). Essence Drain + Contagion is your clear from here."],
        ["d1s3", "Arctic Armour as your first Spirit skill for defence. You will drop it after the swap when minions need the Spirit."],
        ["d1s4", "Level 14: <strong>Bonestorm</strong> (tier 5 gem from Leitis). It needs lightning damage: put a <strong>Lesser Storm Rune</strong> in your staff or wand. Living Lightning (first tier 2 support, from the Abandoned Camp in the Vastiri Outskirts or Mawdun Mine) goes on it."],
        ["d1s5", "Boots with movement speed as soon as you see them; resistances and Energy Shield on everything else."],
        ["d1s6", "Before the trial: about <strong>7,000 gold</strong>, one tier 1 and one tier 2 support for the Djinn, and ideally a <strong>+1 minion sceptre</strong> (Definitiv). Start the Trial of the Sekhemas at level 20–21."],
        ["d1o1", "Optional: Thunderstorm, a second tier 5 gem from Zarka. Pounce (tier 3 from Crowbell) is in some planners; it needs a Strength node.", true],
      ],
      setups: [
        card("Pack clear · cast first", "1 support", [mk("Contagion", "main"), mk("Unleash")]),
        card("Pack clear · from level 6", "2 supports", [mk("Essence Drain", "main"), mk("Chain I"), mk("Swift Affliction I")]),
        card("Bosses · from level 14", "2 supports", [mk("Bonestorm", "main"), mk("Concentrated Area"), mk("Living Lightning")]),
        card("Levels 1–5 · then drop", "1 support", [mk("Spark", "main"), mk("Unleash")]),
        card("Exposure · tough packs", "no support needed", [mk("Frost Bomb", "main")]),
        card("Spirit · until the swap", "—", [mk("Arctic Armour", "main")]),
      ],
      note: `Supports from ${DEF} (Swift Affliction I needs +5 Dexterity). Contagion, Spark and Essence Drain changes are ${O}; none breaks this setup. ds_lily’s variant uses Skeletal Sniper + Flame Wall for single target instead of Bonestorm.`,
    },
    {
      n: 2, title: "About level 21 · Act 2 trial → Act 3", meta: "Kelari",
      intro: "Ascend, respec into minions and let Kelari carry. Kelari’s Brutality clears packs on a short cooldown; hold Kelari’s Deception on anything big. Guides agree the campaign gets very smooth from here.",
      steps: [
        ["d2s1", "Trial of the Sekhemas (Act 2): choose <strong>Disciple of Varashta</strong>. Spend the first two points on <strong>Barya of Kelari</strong> and <strong>Kelari’s Deception</strong>."],
        ["d2s2", "Respec the passive tree toward minion damage and Energy Shield with the saved gold (about 7K). Use the creator’s level-21/30 planner once it is updated for the 1.0 tree. [PENDING]"],
        ["d2s3", "Swap to the <strong>+minion sceptre</strong> and any +minion helmet or amulet you stashed. Sceptre priority: Spirit, +level of minion skills, “Allies in your Presence deal increased damage”."],
        ["d2s4", "Put your tier 1 and tier 2 supports on Kelari. Drop Arctic Armour when you need the Spirit; keep Essence Drain or Bonestorm on a button for emergencies."],
        ["d2s5", "Add a cheap persistent minion or two (Skeletal Sniper, Skeletal Cleric) to body-block. They do not boost the Djinn any more (Muster is Undead-only), so don’t chase “one of every type”."],
        ["d2o1", "Optional: if a fight feels slow, use Kelari’s Brutality until Deception is back instead of waiting.", true],
      ],
      setups: [
        card("Kelari", "your carry", [mk("Kelari’s Brutality", "main"), mk("Kelari’s Deception", "main"), mk("Supports: tier 1 + tier 2", "pend")]),
        card("Ascendancy", "points 1–2", [mk("Barya of Kelari", "node"), mk("Kelari’s Deception", "node")]),
        card("Spirit", "body-blockers", [mk("Skeletal Sniper", "main"), mk("Skeletal Cleric", "main")]),
      ],
      note: `Endgame Kelari supports in guides-factory’s 1.0 check: Bidding II, Cooldown Recovery II, Kurgal’s Leash, Embitter, Frost Nexus ${U}. In the campaign, use what you have; the sockets fill out at levels 40, 65 and 90 ${U}.`,
    },
    {
      n: 3, title: "Acts 3–4 · second ascension", meta: "second Djinn",
      intro: "The second ascension adds a second Djinn. Guides split here: Ruzhan is the simple campaign pick, Navira is the map-clear pick that needs a Chilled Ground setup. If in doubt, take Ruzhan now and Navira at the third ascension.",
      steps: [
        ["d3s1", "Second ascension (Act 3 Trial of Chaos or the next Sekhemas floor). <strong>Option A (simple):</strong> Barya of Ruzhan + Ruzhan’s Gambit; your spells trigger his swing for Exposure, and Gambit handles stationary bosses (poe-vault, poe2hub). <strong>Option B (clear):</strong> Barya of Navira + Navira’s Fracturing (guides-factory). [UNCONFIRMED]"],
        ["d3s2", "Quest rewards: take the Act 3 Venom Crypts 25% increased Stun Threshold, and at Act 4 Tribal Medicine take the +30% global Armour, Evasion and Energy Shield. The Act 4 Shark Fin 30% increased Energy Shield is also recommended."],
        ["d3s3", "Keep resistances capped as you go. Energy Shield on every piece of gear; a Focus or shield in the off hand."],
        ["d3s4", "Level 30 check: if the Djinn kill fast and you aren’t dying, you’re on track. If damage feels low, the usual fix is more +minion levels (sceptre, helmet, amulet), not more Djinn."],
        ["d3o1", "Optional: Convalescence for Energy Shield recovery early (Definitiv).", true],
      ],
      setups: [
        card("Option A", "boss helper", [mk("Barya of Ruzhan", "node"), mk("Ruzhan’s Gambit", "node")]),
        card("Option B", "map clear", [mk("Barya of Navira", "node"), mk("Navira’s Fracturing", "node"), mk("Frost Nexus on Kelari", "sup")]),
      ],
      note: `Point totals: 8 ascendancy points, 2 per ascension (community wiki, as on the sword page) ${U}. Navira’s Fracturing only works on Chilled Ground; Frost Nexus on Kelari’s Deception leaves Chilled Ground for 8 s when it freezes (guides-factory) ${U}.`,
    },
    {
      n: 4, title: "Acts 5–6 → early maps", meta: "defence + clear",
      intro: "Finish the new acts with extra defence: they are new in 1.0 and nobody knows their difficulty yet. Then take the remaining ascendancy points and set up mapping.",
      steps: [
        ["d4s1", "Third ascension: the Djinn you didn’t take in stage 3 (usually Barya of Navira + Navira’s Fracturing for maps)."],
        ["d4s2", "Fourth ascension: a defensive notable. <strong>The Fourth Teaching</strong> cuts the Energy Shield recharge delay from 3 to 2 seconds; <strong>Sacred Rituals</strong> lets Energy Shield mitigate physical damage (Definitiv). Some guides take <strong>Baryanic Leylines</strong> instead for Time-Lost jewel radius. [UNCONFIRMED]"],
        ["d4s3", "Mapping loop: Kelari’s Deception to freeze and make Chilled Ground, then Navira’s Fracturing. Without Navira: alternate Kelari’s Deception and Kelari’s Brutality, and drop Ruzhan’s Gambit on stationary mechanics and the map boss."],
        ["d4s4", "Chaos Inoculation (immune to chaos damage, 1 maximum Life) is the endgame defence most Djinn guides use. Only take it once your Energy Shield is solid, ideally after the campaign."],
        ["d4s5", "Re-read the 1.0 nerf callout at the top before buying endgame items: skip anything sold as “Archon of Undeath” or “Muster” tech for Djinn."],
        ["d4o1", "Optional: Pain Offering for boss burst (see Bossing) once you have the Spirit.", true],
      ],
      setups: [
        card("Kelari’s Deception · makes Chilled Ground", "supports", [mk("Kelari’s Deception", "main"), mk("Frost Nexus"), mk("Cooldown Recovery II")]),
        card("Navira’s Fracturing · shatters it", "supports", [mk("Navira’s Fracturing", "main"), mk("Cooldown Recovery II"), mk("Frost Nexus")]),
        card("Ascendancy", "points 5–8", [mk("Barya of Navira / Ruzhan", "node"), mk("The Fourth Teaching", "node"), mk("Sacred Rituals", "node")]),
      ],
      note: `Guides-factory suggests Cooldown Recovery II as a partial replacement for the lost Archon cooldown recovery ${U}. Exact tree, jewels and anoint wait for the 1.0 tree export ${PEND}.`,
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
  <li><strong>The sword Duelist</strong>: your mid-week plan on <a href="/poe2/sword-knight">its own page</a>.</li>
</ul>`,
    },
    {
      id: "sources", title: "Sources and what is unverified",
      html: `
<ul>
  <li>${NOTES} (Dec 7 2026 PST). The official page needs JavaScript, so the lines tagged ${O} were read through the full-text mirror on ${a("https://www.gamestar.de/artikel/path-of-exile-2-patchnotes,3464698,seite2.html", "gamestar.de")} and ${a("https://www.poe2way.com/patch-notes/1.0.0", "poe2way")}.</li>
  <li>Creator guides tagged 1.0: ${DEF} (Starter, Endgame, SSF; he says the written guide is about 90% up to date) · ${LILY} (Dec 9) · ${a("https://mobalytics.gg/poe-2/builds/djinn-sorceress-leveling", "ds_lily’s leveling guide")} (tagged 1.0 on Dec 10, but the copy I could read still had 0.5 text) · ${a("https://mobalytics.gg/poe-2/profile/p4wnyhof/builds/archon-djinn-blaster-super-speed", "P4wnyhof’s Archon Djinn Blaster")} (gems unchanged from 0.5.5).</li>
  <li>1.0 diffs: ${a("https://poexile.com/news/what-1-0-changes/classes/", "poexile class changes")} · ${a("https://guides-factory.com/guides/poe2-disciple-of-varashta-build", "guides-factory Navira’s Fracturing 1.0 check")} · ${a("https://www.geekyinc.com/path-of-exile-2-best-league-starter-builds-1-0/", "geekyinc starter list")} (which calls the Djinn untouched; that is true for the campaign only).</li>
  <li>Older guides used for campaign details: ${a("https://www.poe-vault.com/poe2/sorceress/disciple-of-varashta/djinn-commander-leveling-build", "poe-vault Djinn Commander")} (0.5.5, flagged “needs a 1.0 update”) · ${a("https://poe2hub.net/builds/sorceress/disciple-of-varashta/", "poe2hub")}.</li>
  <li><strong>Unverified:</strong> I could not read Maxroll’s Djinn guide (blocked), watch videos or reach Reddit. Quest reward locations may have moved now that Acts 5–6 replace the Interludes ${O}. The 1.0 passive tree is not out, so no tree, PoB or poe.ninja data yet ${PEND}.</li>
</ul>`,
    },
  ],
};
