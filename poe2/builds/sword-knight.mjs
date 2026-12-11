// PoE 2 1.0 — Duelist 2H sword launch plan (Master at Arms pick, Knight alternative). Source of truth: /home/box/agent-data/poe-kb/POE2-1.0-sword-duelist-plan-2026-12-08.md
// (+ POE2-1.0-briefing.md, POE2-1.0-starter-survey-2026-12-08.md, official 1.0.0 notes https://pathofexile2.com/community/post/683).
// Rendered by build.mjs into dist/poe2.html. Nothing here is shared with the PoE 1 builds (own storageKey).
const U = '<span class="tag tag-unc" title="Creator claim or inference, not confirmed by GGG or by live play">UNCONFIRMED</span>';
const O = '<span class="tag tag-off" title="From the official 1.0.0 patch notes or a GGG source">OFFICIAL</span>';
const PEND = '<span class="tag tag-pend" title="Cannot be known until the tree and live data are out">PENDING</span>';
const a = (href, t) => `<a href="${href}" target="_blank" rel="noopener">${t}</a>`;
const GGG = a("https://github.com/grindinggear/poe2-skilltree-export", "GGG’s official tree export");
const T = '<span class="tag tag-off" title="Read from GGG’s official passive tree export (1.0.0 preview, Dec 10 2026)">TREE DATA</span>';
const NOTES = a("https://pathofexile2.com/community/post/683", "official 1.0.0 patch notes");

const mk = (name, kind = "sup", extra = "") => ({ name, kind, extra });
const card = (slot, tag, gems) => ({ slot, nlink: tag, gems });

export default {
  slug: "sword-knight",
  order: 1,
  featured: true,
  storageKey: "poe2-1-0-sword-knight",
  stageWord: "Act",
  treePlan: "sword-knight",
  planner: "https://mobalytics.gg/poe-2/profile/p4wnyhof/builds/1-0-explosive-bleed-master-at-arms-duelist",
  plannerLabel: "Open P4wnyhof’s 1.0 tree (updated live, act by act)",
  quickLinks: [["trial", "Trial cheat sheet"], ["bossing", "Boss rotation"]],
  title: "PoE 2 — 1.0 · Sword Duelist (Master at Arms pick, Knight alternative)",
  status: "Launch pick · today",
  levelingIntro: `Act by act, zone by zone, merged from the Dec 10–11 creator guides (P4wnyhof, Ronarray, Warlug, guides-factory) and the official tree. The bar at the bottom always shows your act, next step and skills: press <strong>✓ Done</strong> as you go. Every act ends at a good place to stop. For the point-by-point tree, open P4wnyhof’s live guide (button at the top); notables are in <a href="#tree">Passive tree</a>. Tick steps as you go; progress saves in this browser only, separate from PoE 1 and from the other PoE 2 builds.`,
  patch: "1.0.0 (official notes, Dec 7 2026 PST, with GGG’s Dec 8 and Dec 10 updates)",
  compiled: "Tue Dec 8 2026, updated Thu Dec 10 2026 (America/Toronto)",
  listBlurb: "Duelist → Master at Arms (Knight alternative)",
  homeBlurb: "Bloodied Blade / Charged Slash → Cyclone + Echoing Strikes → Worldcutter. Updated Dec 10 for GGG’s Master at Arms reveal: recommended over Knight on paper, still unplayed. Launch overview, leveling by stage, ascendancy nodes, gear, bossing, fallbacks. Official tree data added Dec 10 (ascendancy costs, notables); creator PoBs still pending.",
  hero: {
    eyebrow: "Path of Exile 2 · Full Release 1.0 · Conquerors of Wraeclast",
    title: "Duelist Master at Arms, two-handed sword",
    lede: "Phil’s launch character. Bloodied Blade into Charged Slash while leveling, Blood of the Arena at the first trial, Cyclone from level 22–23, a Worldcutter boss set from Act 4. <strong>Updated Dec 11 morning</strong> with the creator guides rebuilt on the real 1.0 tree. Likely strong, <strong>not proven</strong>: nobody has played it live yet. The <a href=\"/poe2/djinn-disciple\">Djinn Disciple</a> is the backup if it doesn’t click.",
    pills: ["PoE 2 only", "Patch 1.0.0 + Dec 10 update", "Softcore trade", "Launch Fri Dec 11 · 2 PM Toronto", "Updated Dec 11 2026"],
  },
  callouts: [
    { kind: "info", title: "Plan (Dec 11): this is the launch character",
      html: `Phil decided to start with swords. Follow <a href="#leveling">Leveling by act</a> with the bar at the bottom; open <strong>P4wnyhof’s live guide</strong> (button above) for the exact passive points, since he updates it act by act from launch day. If something feels off by the level 30 check, the <a href="/poe2/djinn-disciple">Djinn Disciple</a> is the backup.` },
    { kind: "info", title: "Dec 10 update: Master at Arms is out (recommended over Knight, with caveats)",
      html: `GGG posted the Master at Arms tree on X on Dec 10 (03:00 UTC = Dec 9, 10 PM Toronto): ${a("https://x.com/pathofexile/status/2130860053838385435", "official post, five pictures")}. Every node is listed word for word in <a href="#maa-nodes">Master at Arms: every node</a> ${O}. <strong>Verdict: take Master at Arms</strong> for this build (see <a href="#ascendancy">Ascendancy</a>), because it fixes the 2H sword’s two weak points (no parry for Blood Stance, few Frenzy Charges) and adds a third weapon set. Caveats: nobody has played it, the per-node ascendancy point costs are not shown, and several key effects depend on mechanics we can’t verify yet. The Knight was not changed in the Dec 8 or Dec 10 notes updates ${O}.` },
    { kind: "warn", title: "Tree is out (Dec 10, 7:12 PM); PoBs and poe.ninja data still pending",
      html: `GGG published the 1.0 passive tree tonight (${GGG}, labelled “1.0.0 preview”). The Master at Arms point costs, connections and skill levels are now confirmed (see <a href="#ascendancy">Ascendancy</a>) and the main-tree notables are in <a href="#tree">Passive tree</a>. Still missing: <strong>creator PoBs and poe.ninja data</strong> for this build. Final skill numbers are unknown: Cyclone was bugged at 2x damage at the LA event, Worldcutter was “overtuned”, and GGG said the sand-disk boss combo will be nerfed. Use the <a href="#pending">launch-day to-do list</a> to re-check everything before you commit.` },
    { kind: "info", title: "How to read the tags",
      html: `${O} = from the ${NOTES} or GGG itself (including the pictures GGG posted for Master at Arms). ${U} = a creator claim, a second-hand report or my inference. ${PEND} = cannot be known yet. Anything without a tag comes from GGG’s ExileCon talk/Deep Dive or several agreeing creator guides. Numbers on skill tooltips seen so far are previews, not final.` },
  ],
  before: [
    {
      id: "changes", title: "1.0 changes that matter for swords",
      html: `
<p class="note">Launch times, download size and the launch-night checklist are on the <a href="/poe2">PoE 2 plan page</a>. All points below are from the ${NOTES} unless tagged.</p>
<ul class="checklist" data-group="start">
  <li><label><input type="checkbox" id="pf-char"><span>Character created in <strong>Conquerors of Wraeclast (softcore)</strong>, class Duelist.</span></label></li>
  <li><label><input type="checkbox" id="pf-pending"><span>Did the <a href="#pending">verification list</a> below before picking passives.</span></label></li>
</ul>
<ul>
  <li><strong>Attack time:</strong> “Total Attack Time” became <em>Added Attack Time</em>, which scales with attack speed. Movement from animation skills now scales with your move speed and pathfinds; smooth turning at the end of skill animations; cooldowns start when the effect begins.</li>
  <li><strong>Two-handed weapons</strong> now deal roughly 1.3x a one-hander (was 1.4x), and added-damage explicit mods on two-handers were cut by roughly 9%. The line names quarterstaves, 2H maces and crossbows; swords are not named, so the exact sword ratio is ${U}.</li>
  <li><strong>New Duelist content:</strong> 20+ new 1H and 20+ new 2H sword bases; new skills include Bloodied Blade, Charged Slash, Blade Conduit, Blade Plunge, Arcane Parry and more; 140 new Duelist-themed passives in the Duelist/Mercenary tree section.</li>
  <li><strong>Brutality I</strong> is now 25% more physical but 50% less elemental (don’t put it on lightning skills). <strong>Rapid Attacks II</strong> is 20% increased attack speed (was 25%) and Rapid Attacks III was removed.</li>
  <li><strong>Bleed:</strong> now 30% of the hit over 8 s. Chance to inflict bleed/poison sources and almost all crit chance were removed from the tree (only magnitudes remain).</li>
  <li><strong>Banners:</strong> need 100 Glory (was 200), last 10 s, one per banner type, generate half the Glory per hit and <strong>50% less Glory from attacking Unique monsters</strong>. Banner uptime on bosses may be worse than the previews suggested.</li>
  <li><strong>Parry</strong> now scales from gem level 1 to 20 (65–171% damage) and Targes grant Parry instead of Raise Shield. <strong>Dance with Death</strong> keystone was reworked and moved to the Duelist area.</li>
  <li><strong>Quality of life:</strong> free passive tree refund, 6 charm slots, 63 jewel sockets off the attribute highways, the Hooded One can reshape (uncut) your gems for gold.</li>
  <li><strong>Sand disks:</strong> GGG said on stage at ExileCon (Nov 2026) the sand-disk boss combo is “definitely going to be nerfed before 1.0”. The 1.0.0 notes give no sand-disk numbers, so whether and how much it shipped is ${PEND}.</li>
</ul>`,
    },
    {
      id: "pending", title: "Pending: verify before you start this character",
      html: `
<div class="callout warn pending-box"><p class="lead">Pending: verified PoB / poe.ninja data</p><p>The tree answered three of these on Dec 10 (marked <strong>Answered</strong>); the rest need live play or creator PoBs.</p></div>
<ul class="checklist" data-group="pending">
  <li><label><input type="checkbox" id="pd-tree"><span><strong>Answered:</strong> passive tree published Dec 10, 7:12 PM Toronto (${GGG}). Notables for this build are in <a href="#tree">Passive tree</a>. ${T}</span></label></li>
  <li><label><input type="checkbox" id="pd-pob"><span>A real PoB / poe.ninja build exists for Cyclone/Worldcutter on Master at Arms (and on Knight), with gem links for Cyclone, Echoing Strikes and Worldcutter. ${PEND}</span></label></li>
  <li><label><input type="checkbox" id="pd-cost"><span><strong>Answered: Master at Arms point costs.</strong> Every notable is 2 points (a small node + the notable). Defensive Styles and Traditions of Combat sit <em>behind</em> Formative Years. Manifold Master, Formative Years, Defensive Styles and Traditions of Combat together cost exactly 8; Lessons in War doesn’t fit with all four. ${T}</span></label></li>
  <li><label><input type="checkbox" id="pd-blood"><span><strong>Blood of the Arena → Blood Stance:</strong> does “Physical Hits cause Blood Loss” count as Bloodied Blade inflicting Bleeding (so no parry is needed)? P4wnyhof assumes yes; GGG’s text does not say. ${U}</span></label></li>
  <li><label><input type="checkbox" id="pd-lvl64"><span><strong>Answered (mostly): level requirement.</strong> In the tree export the granted skills are level 1 with only a weapon requirement, no level requirement. The “Requires: Level 64” on GGG’s pictures was the requirement for the level-15 preview of the gem. Granted skills should grow with your level, like other ascendancy skills: confirm on your character. ${T}</span></label></li>
  <li><label><input type="checkbox" id="pd-sand"><span>Was the sand-disk (Earthrend → Sand Scour → Blade Plunge) combo nerfed, and by how much? Matters for Sand of the Dunes and Maraketh Artefacts too. ${PEND}</span></label></li>
  <li><label><input type="checkbox" id="pd-cyc"><span>Final Cyclone and Worldcutter numbers (Cyclone was 2x bugged, Worldcutter overtuned in the LA preview). Is Worldcutter a Slam (for Blades of the Blackguard)? ${PEND}</span></label></li>
  <li><label><input type="checkbox" id="pd-maa"><span>Re-compare Master at Arms vs Knight with live data (poe.ninja ascendancy share, first creator guides). Respec rules in 1.0 are not confirmed. ${PEND}</span></label></li>
  <li><label><input type="checkbox" id="pd-banner"><span>Banner Glory in practice, if you go Knight: is the Vaal Standard still up on bosses after the 100 Glory / 50% less from Uniques changes?</span></label></li>
  <li><label><input type="checkbox" id="pd-list"><span>Maxroll / Mobalytics / Zizaran 1.0 tier lists and poe.ninja class share (none existed as of Dec 8). ${PEND}</span></label></li>
  <li><label><input type="checkbox" id="pd-hotfix"><span>Any day-1 hotfix or exploit-nerf patch notes on the forum.</span></label></li>
</ul>
<p class="note">Sources I could not check: I could not watch any video; Zizaran, ronarray, LilBotQ, Fubgun and Palsteron opinions reach me second-hand via aggregators (ExileWatch, evergamer). Reddit was not reachable, and I could not read Fubgun’s reaction post on X (blocked).</p>`,
    },
    {
      id: "build", title: "The build at a glance",
      html: `
<div class="callout info"><p class="lead">Do creators think swords are strong?</p><p>Mostly yes: Karn (6 h at the Munich event), Wudijo, FGKorbyn21, Mordarim and Sejrin are all planning to start swords. But it is hype on pre-release builds. Hands-on impressions: strong boss damage, mobility built into the skills, smoother than expected; <strong>doubt about map clear speed</strong> (Karn: nothing “super good clear” seen yet; Sejrin: “the main thing to solve is clear”). Sejrin also warns to ignore anyone calling it “the best build” before the tree exists.</p></div>
<dl class="props">
<dt>Class</dt><dd>Duelist (Str/Dex, shares its tree start with Mercenary)</dd>
<dt>Ascendancy</dt><dd><strong>Master at Arms</strong> (revealed Dec 10, recommended); <strong>Knight</strong> is the alternative. See <a href="#ascendancy">Ascendancy</a> and <a href="#maa-nodes">every Master at Arms node</a></dd>
<dt>Weapon</dt><dd>Two-handed sword (Worldcutter and Blade Plunge need a 2H sword; Cyclone works with a 2H or two 1H swords)</dd>
<dt>Leveling skills</dt><dd>Bloodied Blade (hold) → Charged Slash; Sword Slash; Intimidate</dd>
<dt>Main skills</dt><dd><strong>Cyclone</strong> (gem tier 7, about level 22) for packs and mobility; <strong>Echoing Strikes</strong> (about 31–32); <strong>Worldcutter</strong> (about 41–42) for bosses</dd>
<dt>Spirit</dt><dd>War Banner (+ Vaal Standard only if you go Knight); Mordarim also lists Herald of Ash and Attrition but fears “too many buttons”</dd>
<dt>Feel</dt><dd>GGG designer: “Rending Dash, Cyclone. Both of the ready stance skills have movement baked into them so that mobility is pretty key.” You fight at mid-range. Combo-heavy: stances are mandatory.</dd>
<dt>Biggest risks</dt><dd>Clear speed unknown; Cyclone/Worldcutter/sand-disk nerfs; banner Glory changes; Master at Arms is unplayed and its point costs are unknown; unknown tree</dd>
</dl>
<h3>How the stances work</h3>
<ul>
  <li><strong>Ready Stance:</strong> hold a starter skill (Bloodied Blade or Sand Scour) and your <em>next</em> sword skill is empowered. Warcries (Intimidate, Infernal Cry) and Rending Dash do not break it.</li>
  <li><strong>Blood Stance</strong> (upgraded Ready Stance): Bloodied Blade enters it when it inflicts Bleeding. That needs a <strong>Parried</strong> enemy (hold Parry: needs a 1H sword in the off hand, so dual wielding) <em>or</em> a spent <strong>Frenzy Charge</strong>. A 2H sword has no parry, so use Frenzy Charges, the Master at Arms options (Deflect → Frenzy Charge; Blood of the Arena makes your Physical Hits cause Blood Loss, which P4wnyhof expects to enter Blood Stance, unconfirmed) or the Knight’s Vaal Standard.</li>
  <li><strong>Sand Stance:</strong> Sand Scour enters it after Heavy Stunning a primed enemy or spending a Frenzy Charge. Sand Stance gives Perforate/Cyclone/Sword Slash/Blade Plunge <em>sand disks</em>.</li>
  <li><strong>Vaal Standard blood ground</strong> (Knight alternative, Bannerlord): placing the banner makes 2 Blood Fields and then one more every 8 s, plus roughly 30–35% extra physical while inside. Spinning on blood ground counts you as in Blood Stance, so Cyclone can skip the parry setup (Karn, Korbyn). Numbers approximate, from creator footage.</li>
  <li><strong>Cyclone</strong> is a Strike and a Wind skill: it soaks blood, burning and shocked ground, and sends out blood waves (Blood) or sand disks (Sand). Without a stance it does nothing special (Wudijo: “you cannot just spin”).</li>
  <li><strong>Buried Blades:</strong> Earthrend makes them (30% attack damage each, 8 s, max 10); Charged Slash/Blade Conduit electrify them; <strong>Blade Plunge</strong> detonates them all.</li>
</ul>
<h3>Skills</h3>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Skill</th><th>What it does</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Bloodied Blade</td><td>Stance starter: 9 mana at lvl 1, 60% attack damage; hold for Ready/Blood Stance</td><td>Dual wielding adds one extra hit</td></tr>
<tr><td>Charged Slash</td><td>Ready-Stance follow-up, 360° slash</td><td>Good trash clear, not for bossing (Korbyn)</td></tr>
<tr><td>Sword Slash</td><td>Default attack; applies Bleed in Blood Stance (bleed lasts 8 s)</td><td>Single-target option from Ready Stance</td></tr>
<tr><td>Cyclone</td><td>Channelled spin with movement; tier 7 gem</td><td>Needs a stance to be good; mana and clear speed are the open questions</td></tr>
<tr><td>Echoing Strikes</td><td>Repeats the attack twice at 50% less effectiveness, +1 repeat per Frenzy Charge spent</td><td>Needs a Strike (Cyclone, Worldcutter); a buff, so it does not end your stance</td></tr>
<tr><td>Blood Rage</td><td>Converts Rage into Frenzy Charges</td><td>Level is disputed, see leveling</td></tr>
<tr><td>Worldcutter</td><td>Huge 2H-only swing, three stages of +200% more damage, 2.67 s swing; leaves Blood Ground in Blood Stance</td><td>Hard to land; overtuned in the LA preview ${U}</td></tr>
<tr><td>Earthrend / Blade Plunge</td><td>Buried Blades and the detonation</td><td>Sand-disk combo is the announced nerf target</td></tr>
<tr><td>Haemorrhage / Rending Dash</td><td>Compress bleed / dash through and consume Blood Loss</td><td>Dual-wield bleed combo; Rending Dash is the built-in movement</td></tr>
<tr><td>Intimidate / Infernal Cry</td><td>Warcries that empower the next attack</td><td>Do not break Ready Stance; two warcries can empower the same attack; Infernal Cry +20% AoE ${O}</td></tr>
</tbody></table></div>
<p class="note">About 4 more Duelist skills are not yet revealed (Rogers, via Mordarim). Skill numbers are ExileCon/Deep Dive previews at gem level 20 and will not match what you see while leveling.</p>`,
    },
  ],
  stages: [
    {
      n: 1, title: "Two-button sword to Ogham Manor", meta: "Bloodied Blade → Charged Slash",
      intro: "Hold Bloodied Blade until you are in Ready Stance, then press Charged Slash for the 360° slash: that is your pack clear all act. Sword Slash from Ready Stance on single targets, Intimidate before a big hit. Bold zones have a permanent reward.",
      steps: [
        ["s1s1", "Start: <strong>Bloodied Blade</strong> (Rapid Attacks I, Rage I) + <strong>Charged Slash</strong> (Elemental Armament I + Lightning Attunement, or Controlled Destruction). Don’t put Brutality I on lightning skills."],
        ["s1s2", "<strong>Clearfell:</strong> kill <strong>Beira of the Rotten Pack</strong> → +10% Cold Resistance. Mysterious Campsite: uncut skill gem → <strong>Sword Slash</strong> (Rage I, Brutality I) for bosses."],
        ["s1s3", "<strong>Mud Burrow:</strong> kill <strong>The Devourer</strong> → uncut skill gem + support."],
        ["s1s4", "<strong>Red Vale:</strong> the <strong>Refined Armaments</strong> always drop a level 5+ weapon base: craft it into your next sword (conquestcapped)."],
        ["s1s5", "Level 7 (tier 3): <strong>Intimidate</strong> with Tireless. Press it before Sword Slash or Charged Slash on anything big."],
        ["s1s6", "<strong>Hunting Grounds:</strong> kill <strong>Crowbell</strong> → +2 weapon set passive points."],
        ["s1s7", "<strong>Freythorn:</strong> kill <strong>The King in the Mists</strong> → <strong>+30 Spirit</strong>: <strong>Herald of Blood</strong> (enemies explode on death; P4wnyhof, Ronarray) or Herald of Thunder (guides-factory)."],
        ["s1s8", "Level 14 (tier 5): <strong>Perforate</strong> (Crescendo I or Magnified Area I) + <strong>Rending Dash</strong> (Concentrated Area, Brutality I or Cooldown Recovery I) for bosses: Perforate stacks bleeding, Rending Dash cashes it in (P4wnyhof)."],
        ["s1s9", "<strong>Ogham Farmlands:</strong> Una’s Lute → +2 weapon set points. <strong>Ogham Manor:</strong> Candlemass → +20 maximum Life, then finish the act. Good place to stop."],
        ["s1o1", "Optional: Earthrend (Upheaval I, Prolonged Duration I) + Blade Plunge (Burgeon I, Eroding Sands) at level 14 instead of Perforate, if you prefer the sand setup (guides-factory).", true],
        ["s1o2", "Optional: Agnar (2H unique, level 9, gains cold damage per level) if it drops: Mordarim calls it a campaign weapon.", true],
      ],
      setups: [
        card("Packs · hold, then press", "2 + 2 supports", [mk("Bloodied Blade", "main"), mk("Rapid Attacks I"), mk("Rage I"), mk("Charged Slash", "main"), mk("Elemental Armament I")]),
        card("Bosses · from level 14", "bleed combo", [mk("Perforate", "main"), mk("Magnified Area I"), mk("Rending Dash", "main"), mk("Concentrated Area")]),
        card("Before big hits", "1 support", [mk("Intimidate", "main"), mk("Tireless")]),
        card("Spirit · after Freythorn", "—", [mk("Herald of Blood", "main")]),
      ],
      note: `Gems from P4wnyhof’s 1.0 guide (built on the real tree, updated act by act from launch day), Warlug and guides-factory, all Dec 10–11 ${U}. Zone rewards from the last Early Access checklist (0.5); 1.0 kept Acts 1–4 but moved the Interlude rewards ${U}. <strong>Tree:</strong> start at the bottom (Mercenary side): Attack Damage → two-handed area → <strong>Overwhelm</strong> (12 points) ${T}. Overwhelm needs a 2H sword: switch from 1H swords when you get there.`,
    },
    {
      n: 2, title: "Blood of the Arena, then Cyclone", meta: "ascend ~20 · Cyclone ~22",
      intro: "Ascend at the Sekhemas trial around level 20, then Cyclone becomes your clear at level 22–23. From here packs are: hold Cyclone, Herald of Blood explodes what dies. Bosses stay Perforate → Rending Dash.",
      steps: [
        ["s2s1", "<strong>Vastiri Outskirts:</strong> camp reward → uncut support gem."],
        ["s2s2", "<strong>Traitor’s Passage:</strong> kill <strong>Balbala</strong> → <strong>Balbala’s Barya</strong> (trial key). The Bellchest here has an uncut skill gem. Check the <a href=\"#trial\">trial cheat sheet</a>."],
        ["s2s3", "<strong>Trial of the Sekhemas</strong> (~level 20): choose <strong>Master at Arms</strong>, take Armour and Evasion → <strong>Formative Years</strong> → <strong>Blood of the Arena</strong>. Your physical hits now cause Blood Loss (leech + bleed engine). Good place to stop."],
        ["s2s4", "Level 22–23 (tier 7): <strong>Cyclone</strong> with Burgeon I + Magnified Area I (P4wnyhof) or Rage I + Burgeon I + Close Combat I (Ronarray). Hold it; Herald of Blood does the rest."],
        ["s2s5", "Save Orbs of Alchemy for a level 16 two-handed sword base in this act (conquestcapped). Highest physical damage wins."],
        ["s2s6", "<strong>Keth:</strong> kill <strong>Kabala, Constrictor Queen</strong> → +2 weapon set points. <strong>Valley of the Titans:</strong> relic → <strong>+1 charm slot</strong>."],
        ["s2s7", "<strong>Deshar:</strong> Final Letter to Shambrin → +2 weapon set points. <strong>Spires of Deshar:</strong> Sisters of Garukhan shrine → +10% Lightning Resistance."],
        ["s2s8", `Tree: go left for <strong>Rage on melee hit</strong>, more area and damage, then <strong>Singular Purpose</strong> (40% two-handed damage, 16 points) ${T}. Kill the act boss. Good place to stop.`],
        ["s2o1", "Optional: Parry into Blood Stance for a stronger Cyclone; not required with Blood of the Arena (P4wnyhof).", true],
      ],
      setups: [
        card("Packs · from level 22–23", "2 supports", [mk("Cyclone", "main"), mk("Burgeon I"), mk("Magnified Area I")]),
        card("Bosses", "unchanged", [mk("Perforate", "main"), mk("Rending Dash", "main"), mk("Intimidate", "main")]),
        card("Ascendancy · points 1–2", "Master at Arms", [mk("Armour and Evasion", "node"), mk("Formative Years → Blood of the Arena", "node")]),
      ],
      note: `First pick follows P4wnyhof and guides-factory (Blood of the Arena first, for sustain). Ronarray takes Manifold Master first instead; guides-factory says swap if the first trial feels slow ${U}. Costs and connections ${T}.`,
      html: `
<article class="cp-card trial-sheet" id="trial"><p class="cp-kicker">Trial cheat sheet · Act 2</p><h3>Everything for the first ascension</h3>
<ul class="checklist" data-group="trial">
  <li><label><input type="checkbox" id="st-level"><span>Level <strong>~20</strong> and <strong>Balbala’s Barya</strong> in your inventory.</span></label></li>
  <li><label><input type="checkbox" id="st-weapon"><span>Best sword you can get; a 2H with high physical damage if you’re already pathing to Overwhelm.</span></label></li>
  <li><label><input type="checkbox" id="st-res"><span>Flasks topped up; resistances as high as you can manage.</span></label></li>
  <li><label><input type="checkbox" id="st-supports"><span>Burgeon I and Magnified Area I spare for Cyclone at level 22–23.</span></label></li>
</ul>
<p><strong>In the trial:</strong> Bloodied Blade → Charged Slash for packs, Perforate → Rending Dash for the boss, Intimidate first.</p>
<p><strong>At the Ascension device:</strong></p>
<ol>
  <li>Choose <strong>Master at Arms</strong>.</li>
  <li>Point 1: <strong>Armour and Evasion</strong> (small). Point 2: <strong>Formative Years</strong>, pick <strong>Blood of the Arena</strong>.</li>
  <li>Alternative (Ronarray): Passive Points → Manifold Master first, Ruin on your main set.</li>
</ol>
<p class="cp-rule">Then: keep leveling to 22–23 and cut Cyclone.</p>
</article>`,
    },
    {
      n: 3, title: "Manifold Master and the Rage engine", meta: "second ascension",
      intro: "The Trial of Chaos gives the third weapon set: Cyclone on set 1, a boss set on set 2. Blood Rage and Echoing Strikes join the boss rotation.",
      steps: [
        ["s3s1", "<strong>Jungle Ruins:</strong> Mighty Silverfist → +2 weapon set points. <strong>Venom Crypts:</strong> Venom Vial to Servi → 25% increased Stun Threshold."],
        ["s3s2", "<strong>Chimeral Wetlands:</strong> kill <strong>Xyclucian</strong> → <strong>Chimeral Inscribed Ultimatum</strong> (Trial of Chaos key)."],
        ["s3s3", "<strong>Trial of Chaos:</strong> Passive Points (+1 passive point) → <strong>Manifold Master</strong>. Masteries are free: <strong>Ruin</strong> on the Cyclone set (Strikes splash), <strong>Conviction</strong> on the boss set (physical hits are Lucky). Ronarray adds Determination on the third. Good place to stop."],
        ["s3s4", "Add <strong>Blood Rage</strong> (Cooldown Recovery I, Charge Profusion I), <strong>Echoing Strikes</strong> (Prolonged Duration I) and <strong>Blade Conduit</strong> (Rapid Attacks I, Prolonged Duration I) as they unlock (P4wnyhof)."],
        ["s3s5", "Boss rotation now: Charged Slash → Intimidate → Perforate (spam) → Rending Dash → repeat (P4wnyhof)."],
        ["s3s6", "<strong>Jiquani’s Machinarium:</strong> Blackjaw → +10% Fire Resistance. <strong>Azak Bog:</strong> Ignagduk → <strong>+30 Spirit</strong> + Spirit gem. <strong>Aggorat:</strong> Sacrificial Heart → +2 weapon set points."],
        ["s3s7", "Tree: down the middle to max Rage (P4wnyhof). <strong>Level 30 check:</strong> clear and defence feel fine? Keep going. If not, see Fallbacks (the tree refund is free)."],
        ["s3o1", "Optional: Molten Vault (Mektul → reforging bench).", true],
      ],
      setups: [
        card("Set 1 · clear", "Ruin", [mk("Cyclone", "main"), mk("Herald of Blood", "main")]),
        card("Set 2 · bosses", "Conviction", [mk("Perforate", "main"), mk("Rending Dash", "main"), mk("Echoing Strikes", "main"), mk("Blood Rage", "main")]),
        card("Ascendancy · points 3–4", "Master at Arms", [mk("Passive Points", "node"), mk("Manifold Master", "node")]),
      ],
      note: `Manifold Master turns 6 main-tree points into weapon-set points and gives back 1 ${T}. Act 3 rewards from the 0.5 checklist ${U}.`,
    },
    {
      n: 4, title: "Worldcutter on the boss set", meta: "Act 4 · third ascension",
      intro: "A second two-handed sword on weapon set 2 carries Worldcutter (2H sword only, about level 41–42): three channel stages, each adding damage. Ready Stance → Echoing Strikes → Worldcutter.",
      steps: [
        ["s4s1", "<strong>Isle of Kin:</strong> Blind Beast → Greater Rune. <strong>Journey’s End:</strong> Omniphobia (with the Dark Mists) → +2 weapon set points."],
        ["s4s2", `<strong>Whakapanu Island:</strong> Great White One → permanent choice: read both and take the Life/defence one that suits a life build. ${U}`],
        ["s4s3", "<strong>Halls of the Dead:</strong> three trials → resistance tattoo. <strong>Trial of the Ancestors:</strong> Yama the White → +2 weapon set points. <strong>Abandoned Prison:</strong> Goddess of Justice → Life flask recovery."],
        ["s4s4", "Second 2H sword on weapon set 2: <strong>Worldcutter</strong> (Burgeon I, Heavy Swing) with Echoing Strikes. Boss burst: Ready Stance → Echoing Strikes → hold Worldcutter to full stages, only during a stun or an opening."],
        ["s4s5", `<strong>Third ascension</strong>: Armour and Evasion → <strong>Defensive Styles</strong>. Option 2 pairs with Blood of the Arena; option 3 (Deflect) feeds Frenzy Charges for Echoing Strikes (guides-factory). Where the third key sits in 1.0 is ${PEND}.`],
        ["s4s6", `Tree: more physical damage, sword attack speed, and <strong>Ready to Strike</strong> (25% reduced movement penalty while Readied) ${T}. Cap resistances, then finish the act. Good place to stop.`],
        ["s4o1", "Optional: Eye of Hinekora (+5% max Mana), Singing Caverns clam (all-res amulet), Arastas bells.", true],
      ],
      setups: [
        card("Set 2 · boss burst", "Conviction", [mk("Echoing Strikes", "main"), mk("Worldcutter", "main"), mk("Burgeon I"), mk("Heavy Swing")]),
        card("Set 1 · clear", "Ruin", [mk("Cyclone", "main"), mk("Herald of Blood", "main")]),
        card("Ascendancy · points 5–6", "Master at Arms", [mk("Armour and Evasion", "node"), mk("Defensive Styles", "node")]),
      ],
      note: `Worldcutter was overtuned in the LA preview (Mordarim: expect it nerfed) ${U}. Act 4 rewards from the 0.5 checklist ${U}.`,
    },
    {
      n: 5, label: "5–6", title: "New acts, then maps", meta: "route pending",
      intro: "Acts 5 and 6 are new in 1.0 and have no route yet. Take every permanent reward you see (Spirit, resistances, passive points, life) and expect the old Interlude rewards to show up here.",
      steps: [
        ["s5s1", "Before Act 5: resistances capped, life on every slot, movement speed boots."],
        ["s5s2", `Take every permanent reward; note where they were so this page can be updated ${PEND}.`],
        ["s5s3", "<strong>Fourth ascension:</strong> Attack Damage → <strong>Traditions of Combat → Karui Artefacts</strong> (+200 maximum Life). Vaal Artefacts instead if you go heavy bleed."],
        ["s5s4", "Full boss rotation (guides-factory): Intimidate → Bloodied Blade / Charged Slash to shock → Sand Scour or Sword Slash until Primed for Stun → heavy stun → Blood Rage + Echoing Strikes → full Worldcutter."],
        ["s5s5", "Entering maps: re-check gear, then the <a href=\"#pending\">Pending list</a> against live poe.ninja data."],
        ["s5o1", "Optional: Lessons in War (Conduit of the Stormy Seas + Lightning Strikes) instead of Traditions of Combat, only with a spare weapon.", true],
      ],
      setups: [
        card("Ascendancy · points 7–8", "Master at Arms", [mk("Attack Damage", "node"), mk("Traditions of Combat: Karui", "node")]),
        card("Mapping", "one button", [mk("Cyclone", "main"), mk("Herald of Blood", "main")]),
      ],
      note: `Endgame uniques creators plan around: The Taming, Berek’s Grip / Pass, Birth of Fury, Atziri’s Acuity (Ronarray, Warlug) ${U}.`,
    },
  ],
  after: [
    {
      id: "ascendancy", title: "Ascendancy: Master at Arms vs Knight (verdict and order)",
      html: `
<div class="callout info"><p class="lead">Verdict (Dec 10): Master at Arms for this build — moderate-low confidence</p><p>On paper it solves the 2H sword build’s two weak points (no parry for Blood Stance; few Frenzy Charges for Echoing Strikes and Sand Scour), it adds a third weapon set with free masteries that fit Cyclone and the warcry boss burst, and it has explicit defensive picks. The Knight’s edge is the Squire and banners, and <em>real hands-on footage</em> (Karn, Wudijo): nobody has played Master at Arms yet. Because you can likely respec by redoing a trial (community wiki, 1.0 rules unconfirmed), the downside of trying it is limited. ${U}</p></div>
<h3>Head to head for the 2H sword build (Bloodied Blade/Charged Slash → Cyclone + Echoing Strikes → Worldcutter)</h3>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th></th><th>Master at Arms</th><th>Knight</th></tr></thead>
<tbody>
<tr><td>League-start power</td><td>Strong on paper: many free-allocate Weapon Masteries and a choice-heavy tree (27 choices per Maxroll). Several nodes need level 64 skills (see below) or an unconfirmed Blood Loss interaction. ${U}</td><td>Squire and banners from the first trial (Act 2). Seen in about 5–6 h of creator hands-on (Karn, Wudijo); Vaal Standard looked strong in demos. Banner Glory was nerfed in 1.0.0 ${O}.</td></tr>
<tr><td>Feel and clear speed</td><td>Pinpoint: 20% less movement speed penalty from using skills while moving (Cyclone is the skill that has that penalty), 20% increased cooldown recovery. Ruin: Strikes deal Splash Damage (Cyclone is a Strike). ${O} for the wording, effect size in play ${PEND}.</td><td>Squire fights alongside you and lags if you dash; banner/Vaal blood ground gives Blood Stance while you spin on it. Clear speed still the open question for Cyclone in general.</td></tr>
<tr><td>Bossing</td><td>Ruin: Warcries Empower an additional Attack (fits Intimidate + Infernal Cry before Worldcutter). Third weapon set for a boss sword; thrown-weapon fields (Conduit/Forge/Tempest) as extra damage.</td><td>Liberator’s Chariot opener (heavy stun), boss-damage node, Honourbound waves, Squire. Banners give 50% less Glory from Unique monsters ${O}.</td></tr>
<tr><td>Defences</td><td>Pick one of three: Rage-based life-loss prevention (up to 50%, then lost over 4 s, 30% less effect of Rage), Life Leech can Overflow maximum Life (80% less Leeched while on Full Life), or Deflect (grants a Frenzy Charge). Karui Artefacts: +200 to maximum Life. ${O}</td><td>Valour from Honourbound; the node’s own values are ${PEND}.</td></tr>
<tr><td>Gear needs</td><td>Two or three weapons (a second 2H sword for set 2, a spare for a weapon throw). Weapons have 20% reduced Attribute Requirements. 6 Passive Skill Points become Weapon Set Skill Points.</td><td>One main weapon plus whatever the Squire needs (he can wear uniques).</td></tr>
<tr><td>Skill choice</td><td><strong>Does not change the core plan</strong>: P4wnyhof still plans Bloodied Blade → Haemorrhage → Perforate, Cyclone + Echoing Strikes, and Worldcutter in a second weapon set. It opens up Slam-based picks (Blades of the Blackguard), swapping to a mace or dagger set, and warcry stacking.</td><td>Squire casts Earthrend for Blade Plunge; Vaal Standard feeds Cyclone.</td></tr>
</tbody></table></div>
<h3>Creator and site takes (Dec 9–10, second-hand unless noted)</h3>
<ul>
  <li><strong>P4wnyhof</strong> (YouTube, “${a("https://www.youtube.com/watch?v=Pizopvaz4Xs", "Master at Arms Just Nuked My PoE 2 Duelist Plans")}”, I read the transcript): “I’m a Master at Arms fanboy now.” His reasoning: Master at Arms “seems to be able to do everything better that the Knight can do. Only that the Knight has his Squire”; faster, more bleed, more healing, more defensive. He still plans the same skills. He admits he is “foaming out of my mouth over the new and hot thing”.</li>
  <li><strong>Maxroll</strong> (Cptn Garbage, ${a("https://maxroll.gg/poe2/news/path-of-exile-2-the-master-at-arms-ascendancy-reveal", "reveal summary")}): “by far the most choice-rich Ascendancy released in PoE 2”, “an absolutely excellent addition to the Sword archetype”; calls the first defensive option very powerful on a Rage-stacking build with good recovery. Zen_M (${a("https://maxroll.gg/poe2/resources/master-at-arms-ascendancy-overview", "overview")}): “a good choice for the Duelist’s sword skills like Cyclone and Perforate”.</li>
  <li><strong>Fubgun</strong> posted “wtf is this ascendancy lmao” on X right after the reveal (I could not open the post; treat it as excitement, not analysis). Players on X noted the third weapon set and free mastery points.</li>
  <li><strong>Sceptic notes (mine):</strong> nobody has tested it; the “Requires: Level 64” worry is resolved (the export lists the skills at level 1 with no level requirement ${T}); Blood Stance via Blood Loss is an assumption; a thrown weapon can’t attack until recalled; the Knight has the only hands-on footage.</li>
</ul>
<h3>Suggested order (Master at Arms), with the real costs</h3>
<p class="note">Costs and connections from ${GGG} ${T}. <strong>Updated Dec 11:</strong> order now follows P4wnyhof and guides-factory (Blood of the Arena first); Ronarray takes Manifold Master first ${U}.</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Ascension</th><th>Points</th><th>Take</th><th>Why</th></tr></thead>
<tbody>
<tr class="hl-row"><td>1 · Act 2 trial (~20)</td><td>2</td><td>Armour and Evasion → <strong>Formative Years: Blood of the Arena</strong></td><td>Your physical hits cause Blood Loss: life leech and a bleed engine with no Parry needed. Sustain is what a melee campaign needs most.</td></tr>
<tr class="hl-row"><td>2 · Act 3 Trial of Chaos</td><td>2</td><td>Passive Points (+1 point) → <strong>Manifold Master</strong></td><td>Third weapon set and a free Weapon Mastery per set: <em>Ruin</em> on the Cyclone set (Strikes splash), <em>Conviction</em> on the boss set. Costs 6 main-tree points as weapon-set points (1 back).</td></tr>
<tr><td>3</td><td>2</td><td>Armour and Evasion → <strong>Defensive Styles</strong></td><td>Option 2 pairs with Blood of the Arena; Deflect option feeds Frenzy Charges for Echoing Strikes.</td></tr>
<tr><td>4</td><td>2</td><td>Attack Damage (15%) → <strong>Traditions of Combat</strong></td><td>Karui Artefacts: +200 maximum Life. Vaal Artefacts if you go heavy bleed.</td></tr>
</tbody></table></div>
<p><strong>Masteries with three sets:</strong> <em>Ruin</em> on the Cyclone/clear set, <em>Conviction</em> (Physical damage with Hits is Lucky, Final Strikes twice) on the boss set (P4wnyhof, Ronarray), and <em>Determination</em> (Ronarray) or <em>Pinpoint</em> (20% less movement penalty while using skills) on the third. Masteries are free to allocate ${T}.</p>
<p><strong>Lessons in War</strong> (weapon throws) costs 2 more (Attack Speed → Lessons in War) and doesn’t fit with the four above. Swap Traditions of Combat for it only if you carry a spare weapon.</p>
<h3>Knight as alternative (old order, unchanged)</h3>
<p class="note">Knight nodes were not changed in GGG’s Dec 8 or Dec 10 updates ${O}. Each Knight notable is also 2 points (small node + notable); Oathsworn sits behind Honourbound and Lead the Crusade behind Bannerlord or Glorious Entrance ${T}. Order: <strong>Esteemed Mentor (Squire)</strong> + <strong>Bannerlord (Vaal Standard)</strong> first, then Honourbound and the boss-damage node, Liberator’s Chariot last. Details: Esteemed Mentor → Summon Squire (a companion one level below you; GGG: “also really good as a support class for a traditional sword build”), Bannerlord (one of five Standards; Vaal makes Blood Fields, about 30–35% extra physical per Karn/Wudijo), Honourbound (Valour, waves of about 270% attack damage per Karn), Glorious Entrance → Liberator’s Chariot (558% attack damage at level 15, notes image). Banner changes ${O}: 100 Glory per banner, 10 s duration, one per type, half the Glory per hit, 50% less Glory from Unique monsters.</p>
<h3>Where the points come from</h3>
<p>Community wiki, via ${a("https://waypost.gg/poe-2/ascend", "Waypost")} (not confirmed in the 1.0.0 notes, which only add that multi-choice nodes now show as a list): 8 points total, 2 per ascension. First 2: Act 2 Trial of the Sekhemas with Balbala’s Barya, or Act 3 Trial of Chaos (Chimeral Inscribed Ultimatum). Third set via Elzarah’s Djinn Barya. ${U} The tree export confirms 8 points’ worth of 2-point notables, which fits 2 per ascension ${T}.</p>`,
    },
    {
      id: "tree", title: "Passive tree (official data, Dec 10)",
      html: `
<div class="p2tree" data-plan="sword-knight"><p class="note">Loading the passive tree…</p></div>
<p class="note">Interactive tree: GGG’s official 1.0 data, with the path drawn from P4wnyhof’s Dec 11 act-by-act directions (Attack Damage → two-handed area → Overwhelm; then Rage on Hit → Singular Purpose; then max Rage; then Ready to Strike, Ripping Blade, Spirit of Daresso). The exact route between goals is the shortest path, picked by script, not by a creator: if P4wnyhof’s planner differs, follow his. Point totals include weapon-set points from quests ${U}.</p>
<p class="note">Read from ${GGG} (1.0.0 preview, Dec 10 7:12 PM Toronto) ${T}. “Points” is the shortest path from the Duelist/Mercenary start, counting the notable. No creator PoB exists for this on the 1.0 tree yet, so the grouping is <strong>my reading</strong>; switch to a creator tree when one is out ${PEND}.</p>
<h3>Leveling, roughly in this order</h3>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Points</th><th>Notable</th><th>What it gives</th><th>Why for this build</th></tr></thead>
<tbody>
<tr><td>5</td><td>Battle-hardened</td><td>Hits against you: 20% reduced crit damage bonus; 20% Armour and Evasion; +5 Str/Dex</td><td>Cheap early defence on the way out</td></tr>
<tr><td>7</td><td>Hard to Kill / Feel no Pain</td><td>0.75% Life regen + 40% faster life flask / 20% Stun Threshold + 20% Armour and Evasion</td><td>Campaign sustain and stun protection for melee</td></tr>
<tr class="hl-row"><td>9</td><td>Devastation</td><td>15% increased Attack Area Damage; 12% increased Attack Area of Effect</td><td>Bloodied Blade, Charged Slash and Cyclone are area attacks</td></tr>
<tr class="hl-row"><td>10</td><td>Heavy Weaponry</td><td>15% Melee Damage; 15% melee Stun buildup; +15 Strength</td><td>Damage + Strength for 2H swords</td></tr>
<tr><td>11</td><td>Colossal Weapon / Adrenaline Rush</td><td>12% Attack AoE, +10 Str / 8% Attack Speed + 4% Movement Speed if you killed recently</td><td>Clear speed</td></tr>
<tr class="hl-row"><td>12</td><td>Overwhelm</td><td>25% increased Damage with Two Handed Weapons; 15% Stun buildup</td><td>Core 2H damage</td></tr>
<tr><td>12–14</td><td>Jewel sockets</td><td>Three sockets 12–14 points from the start</td><td>Fill once you have jewels</td></tr>
<tr><td>13</td><td>Brutal / Press the Advantage</td><td>16% Melee Damage, +10 Str / 20% AoE after stunning with a 2H melee weapon</td><td>More 2H scaling</td></tr>
<tr><td>14</td><td>Ready to Strike</td><td>25% reduced Movement Speed Penalty while Readied</td><td>Fits the stance play while leveling</td></tr>
<tr><td>15</td><td>Perpetual Motion</td><td>50% chance to avoid Stun while Channelling; 25% Mana Cost Efficiency of Channelling skills</td><td>Worth it if Cyclone/Worldcutter channel in your version ${U}</td></tr>
<tr><td>15</td><td>The Frenzied Bear / Greatsword</td><td>25% damage + 5% skill speed after consuming a Frenzy Charge / +30% crit damage bonus and +0.3 m reach with 2H</td><td>Frenzy for Echoing Strikes; reach for Cyclone</td></tr>
<tr class="hl-row"><td>16</td><td>Singular Purpose</td><td>40% increased Damage with Two Handed Weapons; 20% Stun buildup; 5% reduced Attack Speed</td><td>Biggest 2H damage node nearby</td></tr>
</tbody></table></div>
<h3>If you lean into bleed</h3>
<p>Bloodletting (11: 20% attack damage vs bleeding, bleed 10% faster), Staggering Wounds (12: 15% bleed magnitude), Slicing Stance (15: 40% bleed magnitude for skills used while Readied), Aggravation (15), and the <strong>Crimson Assault</strong> keystone (12: your bleeds are Aggravated, 1 s base duration, 50% more bleed magnitude) ${T}. Crit chance is almost gone from the tree ${O}, so skip crit-bleed nodes like Perfectly Placed Knife.</p>
<h3>Skip for this build</h3>
<p>Projectile, crossbow and grenade notables on the Mercenary side (Remorseless, Ricochet, Specialised Shots, Trarthan Ingenuity), dual-wield nodes (Blade Flurry, Cross Strike) and Giant’s Blood (2H weapons in one hand; triples attribute requirements) ${T}.</p>`,
    },
    {
      id: "maa-nodes", title: "Master at Arms: every node as GGG published it",
      html: `
<p class="note">Wording copied from the five pictures in GGG’s official post on X (${a("https://x.com/pathofexile/status/2130860053838385435", "x.com/pathofexile/status/2130860053838385435")}, Dec 10 2026, 03:00 UTC): “Meet the Master at Arms, Path of Exile 2’s latest Ascendancy for the Duelist, coming with the Full Release! He’s travelled far and wide to hone his craft. In his hands, all the world is a weapon.” I read the pictures myself and cross-checked the text against ${a("https://lockit.gg/poe2/1-0/master-at-arms/", "lockit.gg")}, ${a("https://poecaddy.com/blog/path-of-exile-2-master-at-arms-ascendancy", "poecaddy")}, ${a("https://mobalytics.gg/poe-2/guides/master-at-arms", "Mobalytics")} and ${a("https://maxroll.gg/poe2/resources/master-at-arms-ascendancy-overview", "Maxroll")}: all agree. ${O} <strong>Update Dec 10, 7:12 PM:</strong> GGG’s tree export matches this text (small wording changes: “Martial Weapons” instead of “Weapons”; Deadly Current says “creates two Conduits”). Costs and connections are in <a href="#ascendancy">Ascendancy</a> ${T}. Values on granted skills here are the level 13–15 previews; the export lists them at level 1. Official flavour line: “You’ve travelled far and wide to hone your craft: in your hands, all the world is a weapon.”</p>
<details class="fold" open><summary>Lessons in War (notable, choose one skill; also unlocks four notables for that skill)</summary>
<p><strong>Lessons in War:</strong> Select a Skill learned from your time with a Warband. Enables a set of passives associated with the selected Skill. Select One: 1) Grants Skill: Forge of the Molten One · 2) Grants Skill: Tempest of the Snowy Peaks · 3) Grants Skill: Conduit of the Stormy Seas.</p>
<p><strong>Forge of the Molten One</strong> (Attack · Trigger, AoE, Fire, Duration · Level 15 · Cost 66 Mana · Cooldown Time 6.00s · Requires: Level 64 · Requires: Any non-Talisman Melee Martial Weapon). “Superheat your weapon and hurl it at the target location, encapsulating it in a molten sphere. Standing near the sphere periodically grants you Redblade-Forged, which is Consumed by your Strikes to unleash a fiery flare. Slams that hit the sphere cause an eruption of lava. Reusing this Skill recalls your weapon.” Cannot Attack with thrown weapon until recalled · Molten Sphere has 6 base durability · Slams reduce Sphere durability by 1 · Gain Redblade-Forged every 0.6 seconds while within 3 metres of your Molten Sphere · Redblade-Forged causes Strikes to Trigger a Flare · Molten sphere duration is 10 seconds.</p>
<ul>
<li><strong>Forged in Pain:</strong> Molten Eruptions grant Redblade-Forged on Hit</li>
<li><strong>Heat Mirage:</strong> Consuming Redblade-Forged causes a Forged Mirage to Echo the Strike</li>
<li><strong>From the Ashes:</strong> Ignites you inflict spread to other Enemies that stay within 1.5 metres for 0.5 seconds</li>
<li><strong>Molten Offering:</strong> Gain added Fire Attack damage equal to 30% of thrown weapon’s Fire damage</li>
</ul>
<p><strong>Tempest of the Snowy Peaks</strong> (Trigger, Melee, AoE, Cold, Duration · Level 15 · Cooldown Time 6.00s · Requires: Level 64 · Requires: Any non-Talisman Melee Martial Weapon). “Coat your weapon in frost and hurl it at the target location, enveloping it in an icy Tempest. Projectiles that touch the Tempest are copied and Trigger a a burst of ice at the end of their flight. Slamming the Tempest Triggers bursts of ice under nearby enemies. Reusing this Skill recalls your weapon.” Cannot Attack with thrown weapon until recalled · Tempest has 10 base durability · Slams reduce Tempest durability by 2 · Projectiles reduce Tempest durability by 1 · Icy Slam targets enemies within radius of 4 metres · Tempest duration is 10 seconds.</p>
<ul>
<li><strong>Myriad Flurry:</strong> Create 3 Tempests with 40% less Durability · Tempests no longer copy Projectiles</li>
<li><strong>Avalanche:</strong> Tempests destroyed by Projectiles Trigger Icy Slam under enemies within their radius</li>
<li><strong>One with Winter:</strong> Freeze you inflict can be Consumed +1 times before being removed</li>
<li><strong>Mountain’s Favour:</strong> Gain added Cold Attack damage equal to 30% of thrown weapon’s Cold damage</li>
</ul>
<p><strong>Conduit of the Stormy Seas</strong> (Trigger, Melee, Projectile, AoE, Lightning, Duration, Chaining · Level 15 · Cooldown Time 6.00s · Requires: Level 64 · Requires: Any non-Talisman Melee Martial Weapon). “Charge your weapon and hurl it at the target location, creating an electrified Conduit. Striking the Conduit Triggers Living Conduits to emerge and fire lightning bolts at enemies. Projectiles that pass through the Conduit cause it to Trigger deadly Brinerot Arcs. Reusing this Skill recalls your weapon.” Conduit can Trigger Brinerot Arc once every 0.15 seconds · Conduit base Durability is 10 · Cannot Attack with thrown weapon until recalled.</p>
<ul>
<li><strong>Deadly Current:</strong> Brinerot Arcs Chain an additional time · Create an additional Conduit</li>
<li><strong>Lightning Strikes:</strong> Strike Skills you use within the Conduit’s radius also cause it to Trigger Brinerot Arc</li>
<li><strong>The Storm Lord:</strong> Lightning Damage from Hits does not contribute to Shock Chance · Lightning damage from Hits Contributes to Electrocution Buildup · Targets you Electrocute are Shocked</li>
<li><strong>Tsoatha’s Blessing:</strong> Gain added Lightning Attack damage equal to 30% of thrown weapon’s Lightning damage</li>
</ul>
</details>
<details class="fold" open><summary>Formative Years (notable, choose one skill)</summary>
<p><strong>Formative Years:</strong> Select a clever trick learned in your youth. Select one option to allocate: 1. Grants Skill: Blades of the Blackguard · 2. Grants Skill: Blood of the Arena · 3. Grants Skill: Sand of the Dunes.</p>
<p><strong>Blades of the Blackguard</strong> (Attack · Trigger, Melee, Sustained, Duration · Level 13 · Cost 0 Mana · Cooldown Time 0.50s (5 uses) · Attack Damage 66% · Requires: Level 52 · Requires: Any Martial Weapon, Unarmed). “Your Blackguard training showed you the power of shocking brutality. Your Slams Trigger Blades of the Blackguard to erupt at their target location, dealing damage to nearby targets. These blades can be charged with Chaining Lightning beams, causing them to fire their own periodic Chain Lightning.” This Skill is Triggered when you use a Slam · Triggers a Blade eruption per 2.5 square metres of Slam area, up to 5 Blades · Eruption radius is 1 metre · Blade duration is 8 seconds · Blades charge for 4 seconds when Hit by Lightning beams · Limit 10 active Blades.</p>
<p><strong>Blood of the Arena</strong> (Buff · Persistent, Physical · Level 15 · Requires: Level 64). “Your formative years were bathed in blood. Your Physical Hits cause Blood Loss, and Leech Life based on the target’s Blood Loss.” 20% of Physical damage dealt by your Hits causes Blood Loss · 32% of Blood Loss on enemies Leeched as Life on Killing Blow · 18% of Blood Loss Consumed is Leeched as Life.</p>
<p><strong>Sand of the Dunes</strong> (Attack · Trigger, AoE, Sustained, Duration · Level 15 · Attack Damage 47% · Requires: Level 64). “Barely scraping a living surrounded by the sands of a harsh desert has taught you many tricks. Trigger a Sand Disk when you Heavy Stun a target.” Cannot Stun enemies · Disks gain up to 150% more area of effect over their base duration · Disks Hit every 0.15 seconds · Disk duration is 1.4 seconds.</p>
</details>
<details class="fold" open><summary>Traditions of Combat (notable, choose a culture)</summary>
<p><strong>Traditions of Combat:</strong> Choose a culture from which to learn and unlock passive benefits. “After Oriath fell, you studied another culture’s methods of violence and adapted them as your own.”</p>
<ul>
<li><strong>Vaal Artefacts:</strong> 10% chance to Aggravate Bleeding on targets you Hit with Attacks · Weapons have 30% reduced Attribute Requirements · Life Leech recovers based on your Fire damage as well as Physical damage</li>
<li><strong>Maraketh Artefacts:</strong> Cold Damage from Hits also Contributes to Flammability and Ignite Magnitudes · Hits from your Sand Disks inflict 1 Wind Blade · 15% increased Strength</li>
<li><strong>Karui Artefacts:</strong> +200 to maximum Life · Attacks gain added Physical damage equal to 15% of their Life Cost · Using a Mana Flask grants Guard equal to 100% of Flask’s recovery amount for 4 seconds</li>
</ul>
</details>
<details class="fold" open><summary>Defensive Styles (notable, select one option)</summary>
<p><strong>Defensive Styles:</strong> Select one option to allocate.</p>
<ol>
<li>Prevent 0.5% of Life Loss from Hits per Rage up to 50%, then lose that much Life over 4 seconds · 30% less effects of Rage</li>
<li>Life Leech can Overflow maximum Life · 80% less amount of Life Leeched while on Full Life</li>
<li>Deflect the next Hit you take if you haven’t Deflected Recently · Deflecting grants a Frenzy Charge if you haven’t Deflected Recently</li>
</ol>
<p>“The first lesson of the arena? Stay alive. None can slay you if they cannot hit you.”</p>
</details>
<details class="fold" open><summary>Manifold Master (notable) and the seven Weapon Masteries</summary>
<p><strong>Manifold Master:</strong> Gain an additional Weapon Set · Select 1 free Weapon Mastery for each Weapon Set · Weapons have 20% reduced Attribute Requirements · 6 Passive Skill Points become Weapon Set Skill Points. “Even mundane objects are lethal in your hands. Master a weapon, and you’re unstoppable.” Each mastery: “This Passive Skill is free to allocate”.</p>
<ul>
<li><strong>Weapon Mastery: Pinpoint:</strong> 20% more Ignite duration · 20% increased Cooldown Recovery Rate · 20% less Movement Speed Penalty from using Skills while moving</li>
<li><strong>Weapon Mastery: Ruin:</strong> Strikes deal Splash Damage · Generate 1 Glory when you kill an enemy · Warcries Empower an additional Attack</li>
<li><strong>Weapon Mastery: Conviction:</strong> 20% of Blood Loss on enemies Leeched as Life on Killing Blow · Physical Damage with Hits is Lucky · Final Strikes can be performed twice in succession</li>
<li><strong>Weapon Mastery: Malice:</strong> Hits with Empowered Attacks Impale · Ambushing Hits inflict Corrupted Blood equal to 30% of Damage · +5 to Maximum Darkness</li>
<li><strong>Weapon Mastery: Consideration:</strong> +15% to Block chance · 10% increased Spirit · Fissures Branch an additional time</li>
<li><strong>Weapon Mastery: Bombardment:</strong> Repeatable Attacks have 20% chance to Repeat an additional time · Projectiles have 50% additional chance to Chain · Targets can be affected by +1 of your Poisons at the same time</li>
<li><strong>Weapon Mastery: Determination:</strong> Intimidate enemies in your Presence on kill · Parried Debuff lasts for an additional +1 second · Your Strikes are Vampirically Boosted once every 6 seconds</li>
</ul>
<p class="note">Count: 27 choices in total per Maxroll. Whether the same mastery can be reused on several sets is not stated by GGG (Maxroll reads the wording as “no”). ${U}</p>
</details>`,
    },
    {
      id: "gear", title: "Gear priorities and budget",
      html: `
<ul class="checklist" data-group="gear">
  <li><label><input type="checkbox" id="g-sword"><span><strong>2H sword first</strong> (Mordarim: “the two-handed sword comes first”): flat physical, % increased physical, attack speed. Flat lightning/cold is a bonus. Crit is mostly off the tree.</span></label></li>
  <li><label><input type="checkbox" id="g-set2"><span><strong>Second and third weapon (Master at Arms):</strong> Manifold Master gives a third set with a free Weapon Mastery each, and weapons get 20% reduced Attribute Requirements, so a second 2H sword (or a spare weapon for the throw skills) is cheaper to equip. Budget one extra weapon, not a full second build. ${U}</span></label></li>
  <li><label><input type="checkbox" id="g-boots"><span><strong>Boots: movement speed</strong> (Korbyn: most important stat).</span></label></li>
  <li><label><input type="checkbox" id="g-flat"><span>Gloves and rings: flat damage to attacks (physical &gt; lightning &gt; cold &gt; fire).</span></label></li>
  <li><label><input type="checkbox" id="g-life"><span>Life on body armour and belt, resistances and attributes everywhere (Str/Dex).</span></label></li>
  <li><label><input type="checkbox" id="g-amu"><span>Amulet: life, resistances, + level of all melee skills.</span></label></li>
  <li><label><input type="checkbox" id="g-craft"><span>Crafting cheap upgrade: a sword with only about 22 flat physical plus a physical essence is roughly a 3x upgrade (Sejrin/Karn); gold gamble sword bases. ${U}</span></label></li>
</ul>
<h3>Week-1 upgrade path</h3>
<p class="note">Order is my suggestion from the creator priorities; prices unknown until the economy opens.</p>
<ol>
  <li>Vendor / Agnar 2H while leveling.</li>
  <li>Rare 2H with flat physical and attack speed.</li>
  <li>Boots with movement speed plus life and resistances.</li>
  <li>Rings and gloves with flat damage.</li>
  <li>Possible boss swap: <strong>Hiltless</strong> (2H, level 27, about 2x the damage of a normal sword, each attack costs 8% of your life). Sustain is the risk ${U}.</li>
</ol>
<p>Endgame ideas floated by Korbyn (do not buy until prices settle; <strong>The Taming</strong> “if not nerfed”): The Taming (Cyclone is a Wind skill: all three elemental ground types, “Gain 150% of damage”), Vestige of Darkness + Herald of Ice for freeze clear, The Coming Calamity on the Squire. ${U}</p>`,
    },
    {
      id: "defences", title: "Defences",
      html: `
<p class="note">Thin section on purpose: nobody has published a tested defensive setup and Master at Arms is unplayed. Defensive notables near the start are listed in <a href="#tree">Passive tree</a>. ${PEND}</p>
<ul>
  <li><strong>Base:</strong> Str/Dex class: armour/evasion hybrid plus life. Life on every piece (Korbyn). Elemental resistances capped at 75% as usual.</li>
  <li><strong>Master at Arms, Defensive Styles (pick one)</strong> ${O}: (1) Prevent 0.5% of Life Loss from Hits per Rage up to 50%, then lose that much Life over 4 seconds, with 30% less effects of Rage. (2) Life Leech can Overflow maximum Life, with 80% less Life Leeched while on Full Life. (3) Deflect the next Hit you take if you haven’t Deflected Recently, and gain a Frenzy Charge when you do. My lean: option 3 for this build because the Frenzy Charge feeds Echoing Strikes and Sand Scour; option 1 if your supports build a lot of Rage. Real numbers need a PoB. ${U}</li>
  <li><strong>Master at Arms extras:</strong> Karui Artefacts +200 maximum Life and Guard from Mana Flasks (100% of recovery for 4 s); Blood of the Arena leeches Life from Blood Loss (32% on Killing Blow, 18% of Blood Loss consumed) ${O}; Consideration mastery +15% Block chance.</li>
  <li><strong>Knight alternative:</strong> Honourbound Valour. The unique The Knight-errant is officially listed with 1% more armour and evasion per Valour up to 40%; the Knight node’s own values are ${PEND}. Banner aura and Squire for support.</li>
  <li><strong>Parry:</strong> Dance with Death keystone (moved to the Duelist area): “Hits with Parry Heavily Stun enemies unless you have Danced with Death…” ${O}. Parry needs a 1H sword in the off hand, so a 2H sword build has no parry: that is why Master at Arms’ Frenzy/Blood-Loss options matter.</li>
  <li><strong>Charms:</strong> 6 charm slots. <strong>Emergency Aid</strong> keystone (SE of the Duelist/Mercenary start): companions use your life flasks at Low Life, only useful with the Squire ${O}.</li>
  <li><strong>Heavy stun threshold:</strong> Bloodied Blade gives +42% Stun Threshold and +0.8 m melee range while channelling (preview tooltip).</li>
</ul>`,
    },
    {
      id: "bossing", title: "Bossing rotation",
      html: `
<div class="rot"><ol class="rot-steps">
  <li><span class="rot-n">1</span><div><strong>Swap to the boss weapon set</strong> (Manifold Master set 2, Ruin mastery). Knight alternative: open with Liberator’s Chariot and drop the Vaal Standard instead. ${U}</div></li>
  <li><span class="rot-n">2</span><div><strong>Warcries:</strong> Intimidate, then Infernal Cry (they don’t break Ready Stance). Ruin: Warcries Empower an additional Attack ${O}.</div></li>
  <li><span class="rot-n">3</span><div><strong>Charges and stance:</strong> Blood Rage → Frenzy Charges (or a Deflect charge); Sand Scour for Sand Stance, or Bloodied Blade into Blood Stance if Blood of the Arena makes it bleed. ${U}</div></li>
  <li><span class="rot-n">4</span><div><strong>Echoing Strikes</strong> (more repeats per Frenzy Charge).</div></li>
  <li><span class="rot-n">5</span><div><strong>Worldcutter</strong>, three stages, 2.67 s swing. Hard to land: wait for a heavy stun window or an opener. Ruin makes Strikes splash; whether that applies to Worldcutter is ${PEND}.</div></li>
  <li><span class="rot-n">6</span><div><strong>Cyclone</strong> between windows for movement and damage (Pinpoint set).</div></li>
</ol></div>
<p class="note">Source: Mordarim’s boss combo and P4wnyhof’s Dec 10 plan (“a weapon set to Worldcutter and nuke bosses”); GGG’s ExileCon demo for the sand/buried-blade combo. The Earthrend (Pin) + Combat Frenzy → Sand Scour → Blade Plunge combo was described as the strongest boss burst and is <strong>announced to be nerfed</strong>; treat it as a bonus, not the plan. Banners give 50% less Glory from Unique monsters ${O}, which is one reason the Knight alternative is weaker on bosses than previews looked.</p>`,
    },
    {
      id: "fallback", title: "Fallback builds and the level-30 switch",
      html: `
<div class="callout warn"><p class="lead">Decide by about level 30</p><p>If clear is slow, Cyclone feels clunky or defences don’t hold in Acts 3–4, switch rather than push into maps. The Hooded One can reshape gems for gold, tree refund is free, so a re-roll costs little (ascendancy respec rules in 1.0 are unconfirmed).</p></div>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Fallback</th><th>Why</th><th>1.0.0 facts</th><th>Confidence</th></tr></thead>
<tbody>
<tr><td><strong>Knight (same sword build)</strong> — Squire + Vaal Standard</td><td>Stay on the same skills if Master at Arms disappoints on launch day; the Knight was not changed in the Dec 8 / Dec 10 updates</td><td>Banners need 100 Glory, last 10 s, one per type, half Glory per hit, 50% less from Unique monsters</td><td>Medium (the only one with hands-on footage)</td></tr>
<tr><td><strong>Shield Wall Warbringer</strong> — Warrior, the safest melee start after the notes</td><td>Still melee, but blocks and totems carry the defence, so gear matters less</td><td>Shield Wall attack time 1 s (was 1.25 s); Wooden Wall sends 30% of hit damage to the nearest Totem (was 20%); small block passives 8% (was 6%) (geekyinc summary of the notes) ${U}</td><td>Medium-high</td></tr>
<tr><td><strong>Mace Titan / Warbringer</strong> — Warrior, Boneshatter or Earthshatter/Sunder</td><td>Cheap, solid, maces lost their attack-speed penalty</td><td>Boneshatter, Earthquake, Earthshatter, Forge Hammer, Sunder at 100% base speed; Boneshatter gives Endurance Charges on stun; Sunder animation more fluid</td><td>Medium</td></tr>
<tr><td><strong><a href="/poe2/djinn-disciple">Djinn Disciple</a></strong> — the backup character</td><td>If the sword isn’t clicking, there is no shame in pushing the Djinn into maps instead</td><td>Campaign untouched; endgame lost Archon of Undeath and Muster (see its page)</td><td>High for the campaign</td></tr>
</tbody></table></div>
<p class="note">Druid and Monk fallbacks were dropped on purpose (Phil doesn’t want to play them). The full starter shortlist and avoid list are on the <a href="/poe2#shortlist">PoE 2 plan page</a>. Re-check with real poe.ninja data before switching.</p>`,
    },
    {
      id: "sources", title: "Sources and what is unverified",
      html: `
<ul>
  <li>${a("https://pathofexile2.com/community/post/683", "Official 1.0.0 patch notes")} (Dec 7 2026 PST) · GGG ${a("https://store.steampowered.com/news/app/2694490/view/698783137904199598", "launch FAQ, Steam news Dec 6")}.</li>
  <li>GGG: ${a("https://youtu.be/WMo3RYyr4vY", "Duelist Deep Dive")} and ExileCon 2026 ${a("https://www.youtube.com/watch?v=e9-IgmB8glc", "Developing the Duelist and Shadow")} (transcripts read).</li>
  <li>Creators: ${a("https://mobalytics.gg/poe-2/profile/fgkorbyn21/builds/1-0-cyclone-worldcutter-duelist-league-starter-full-guide-breakdown-wip", "FGKorbyn21 Cyclone + Worldcutter")} (Dec 8, WIP) · ${a("https://mobalytics.gg/poe-2/profile/mordarim/builds/duelist-knight-leveling-build-league-starter", "Mordarim Knight leveling")} (Dec 7) · Wudijo LA footage video · Sejrin reacting to Karn’s Munich footage.</li>
  <li>Master at Arms (Dec 10): GGG on X ${a("https://x.com/pathofexile/status/2130860053838385435", "official post, five pictures")} · ${a("https://lockit.gg/poe2/1-0/master-at-arms/", "lockit.gg")} · ${a("https://poecaddy.com/blog/path-of-exile-2-master-at-arms-ascendancy", "poecaddy")} · ${a("https://mobalytics.gg/poe-2/guides/master-at-arms", "Mobalytics")} · ${a("https://maxroll.gg/poe2/news/path-of-exile-2-the-master-at-arms-ascendancy-reveal", "Maxroll news")} and ${a("https://maxroll.gg/poe2/resources/master-at-arms-ascendancy-overview", "overview")} · P4wnyhof ${a("https://www.youtube.com/watch?v=Pizopvaz4Xs", "video")} (transcript read).</li>
  <li>Aggregators: ${a("https://raiddex.com/en/path-of-exile-2/guides/duelist-class", "raiddex Duelist")}, ${a("https://poe2.evergamer.com/duelist-builds-for-1-0", "evergamer Duelist builds")}, ${a("https://lockit.gg/poe2/1-0/knight/", "lockit.gg Knight")}, ${a("https://waypost.gg/poe-2/ascend", "Waypost ascendancy points")}.</li>
  <li><strong>Master at Arms caveat:</strong> I found no news or forum post for the reveal, only GGG’s X post with five pictures; I read the node text from them. Node costs and connections are now confirmed by GGG’s tree export (Dec 10, 7:12 PM). The Reddit post about the tree couldn’t be opened from here; the data came straight from GGG’s GitHub. Fubgun’s reaction post was unreadable.</li>
  <li>${GGG} (1.0.0 preview, pushed Dec 10 2026 7:12 PM Toronto): ascendancy costs, connections and main-tree notables tagged ${T}.</li>
  <li><strong>Unverified:</strong> all creator quotes and levels are from pre-launch guides; Zizaran, ronarray, LilBotQ, Fubgun and Palsteron opinions are second-hand; I could not watch videos or reach Reddit; Cyclone supports and the passive tree are not published. Knowledge-base file: <code>POE2-1.0-sword-duelist-plan-2026-12-08.md</code>.</li>
</ul>`,
    },
  ],
};
