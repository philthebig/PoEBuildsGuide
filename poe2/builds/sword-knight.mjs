// PoE 2 1.0 — Duelist Knight, two-handed sword, following Zizaran's live route (Dec 12 2026).
// Sources: Zizaran "One of my SMOOTHEST Leveling Experiences! - Day 1 Knight Build Update" (https://www.youtube.com/watch?v=zadlnBHu-8Y, transcript read)
// and his Maxroll planner "Knight for video" (https://maxroll.gg/poe2/planner/pqfmkm08, level 68: gems, items, exact passive order).
// Earlier Master at Arms plan: git history before Dec 12. Rendered by build.mjs into dist/poe2/sword-knight.html (own storageKey).
const U = '<span class="tag tag-unc" title="Creator claim or inference, not confirmed by GGG or by live play">UNCONFIRMED</span>';
const O = '<span class="tag tag-off" title="From the official 1.0.0 patch notes or a GGG source">OFFICIAL</span>';
const PEND = '<span class="tag tag-pend" title="Not known yet">PENDING</span>';
const Z = '<span class="tag tag-ziz" title="From Zizaran’s Dec 12 video or his Maxroll planner: he is in maps on this build">ZIZ</span>';
const a = (href, t) => `<a href="${href}" target="_blank" rel="noopener">${t}</a>`;
const GGG = a("https://github.com/grindinggear/poe2-skilltree-export", "GGG’s official tree export");
const T = '<span class="tag tag-off" title="Read from GGG’s official passive tree export (1.0.0 preview, Dec 10 2026)">TREE DATA</span>';
const NOTES = a("https://pathofexile2.com/community/post/683", "official 1.0.0 patch notes");
const VID = a("https://www.youtube.com/watch?v=zadlnBHu-8Y", "Ziz’s Day 1 Knight update");
const PLAN = a("https://maxroll.gg/poe2/planner/pqfmkm08", "Ziz’s planner");

const mk = (name, kind = "sup", extra = "") => ({ name, kind, extra });
const card = (slot, tag, gems) => ({ slot, nlink: tag, gems });

export default {
  slug: "sword-knight",
  order: 1,
  featured: true,
  storageKey: "poe2-1-0-sword-knight",
  stageWord: "Act",
  treePlan: "sword-knight",
  treeActs: 5,
  planner: "https://maxroll.gg/poe2/planner/pqfmkm08",
  plannerLabel: "Open Ziz’s planner (his level-68 Knight, Dec 12)",
  quickLinks: [["trial", "Trial cheat sheet"], ["bossing", "Boss combo"]],
  title: "PoE 2 — 1.0 · Sword Duelist Knight (Zizaran’s route)",
  status: "Launch pick · Ziz route",
  levelingIntro: `Act by act, zone by zone, following ${VID} and ${PLAN} (Dec 12: he is in maps on this exact build). The bar at the bottom always shows your act, next step and skills: press <strong>✓ Done</strong> as you go. Every act ends at a good place to stop. Each act has a <strong>Passive tree</strong> button that shows Ziz’s own points for that act. Progress saves in this browser only.`,
  patch: "1.0.0 (official notes) + launch hotfixes, Dec 11–12 2026",
  compiled: "Tue Dec 8 2026, switched to Zizaran’s Knight route Sat Dec 12 2026 (America/Toronto)",
  listBlurb: "Duelist → Knight (Zizaran’s route)",
  homeBlurb: "Bloodied Blade → Charged Slash, spammed from Act 1 to maps, lightning supports, Squire + Kalguuran Standard. Follows Zizaran’s Dec 12 video and planner: his exact gems, ascendancy order and passive points, act by act.",
  hero: {
    eyebrow: "Path of Exile 2 · Full Release 1.0 · Conquerors of Wraeclast",
    title: "Duelist Knight, two-handed sword (Zizaran’s route)",
    lede: "Phil’s launch character. Hold Bloodied Blade, press Charged Slash: that’s the whole campaign, bosses included. Lightning supports on Charged Slash, the Squire at the first trial, the Kalguuran Standard at the second. <strong>Switched Dec 12</strong> to Zizaran’s route: he played it straight from launch into maps and calls it one of his strongest league starts. The <a href=\"/poe2/djinn-disciple\">Djinn Disciple</a> is still the backup.",
    pills: ["PoE 2 only", "Patch 1.0.0", "Softcore trade", "Proven live (Ziz, maps)", "Updated Dec 12 2026"],
  },
  callouts: [
    { kind: "info", title: "Dec 12: the plan is now Zizaran’s Knight",
      html: `Ziz stayed up from launch and reached maps on a Knight. His verdict: Charged Slash is absurdly strong, he was one-shotting most bosses with it, and the bleed, Cyclone and Worldcutter setups he tried felt like much more work for less. So this page now follows his ${VID} and the gems and points in ${PLAN} ${Z}. The earlier Master at Arms / bleed / Cyclone plan is gone; Master at Arms stays as the <a href="#ascendancy">alternative</a>.` },
    { kind: "warn", title: "What Ziz says to skip",
      html: `Herald of Blood and Vitality don’t matter much. Blood Rage and the Frenzy Charge tricks are clunky, and he tells newer players to stay away from them. Cyclone takes more effort and needs bleed or really good gear. Dual-wielding two two-handers comes late (level 45–50) and needs a lot of Strength: ignore it until then ${Z}.` },
    { kind: "info", title: "How to read the tags",
      html: `${Z} = from Zizaran’s Dec 12 video or planner. ${O} = from the ${NOTES} or GGG itself. ${T} = read from GGG’s tree export. ${U} = my inference or a detail Ziz didn’t confirm. ${PEND} = not known yet.` },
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
      id: "pending", title: "Still open (check as you go)",
      html: `
<ul class="checklist" data-group="pending">
  <li><label><input type="checkbox" id="pz-names"><span>The first two notables, <strong>Guts and Glory</strong> and <strong>Armed to the Teeth</strong>, have those names in Ziz’s planner but different names (Projectile) in GGG’s Dec 10 preview export. Read their text in game; the tree viewer marks them. ${U}</span></label></li>
  <li><label><input type="checkbox" id="pz-crusade"><span><strong>Lead the Crusade</strong> (third ascension): Ziz says he takes “Crusade of Justice” there. Confirm the option name on the node in game. ${U}</span></label></li>
  <li><label><input type="checkbox" id="pz-fourth"><span><strong>Fourth ascension:</strong> Ziz hadn’t done it yet (he was about to do his third). ${PEND}</span></label></li>
  <li><label><input type="checkbox" id="pz-standard"><span><strong>Kalguuran Standard supports</strong> (Living Lightning, Shock, Potent Exposure, Lightning Exposure): Ziz says he is still testing them. ${Z}</span></label></li>
  <li><label><input type="checkbox" id="pz-hotfix"><span>Launch hotfixes so far fixed crashes, a third-weapon-set display bug and an Ogham Prison lock-in; nothing changed for this build.</span></label></li>
</ul>`,
    },
    {
      id: "build", title: "The build at a glance",
      html: `
<dl class="props">
<dt>Class</dt><dd>Duelist (Str/Dex, shares its tree start with Mercenary)</dd>
<dt>Ascendancy</dt><dd><strong>Knight</strong>: Squire → Kalguuran Standard → Lead the Crusade. See <a href="#ascendancy">Ascendancy</a> ${Z}</dd>
<dt>Weapon</dt><dd>Two-handed sword. Ziz used one until about level 45–50, then two two-handers with Giant’s Blood once his gear had the Strength.</dd>
<dt>The skill</dt><dd><strong>Bloodied Blade → Charged Slash</strong>, all game, packs and bosses. Most of the damage is lightning, from the supports.</dd>
<dt>Boss burst</dt><dd>Banner down → Bloodied Blade (Ready Stance) → <strong>Echoing Strikes</strong> → Charged Slash. Echoing Strikes then repeats the Charged Slash. See <a href="#bossing">Boss combo</a>.</dd>
<dt>Spirit</dt><dd>War Banner first (it’s what the Kalguuran Standard needs), then Herald of Ash and Seething Metal as Spirit allows.</dd>
<dt>Squire</dt><dd>Give him any sword and socket Earthrend (Galvanising Blades, Upheaval) and Intimidate in his gem.</dd>
<dt>Risks</dt><dd>Not very tanky: Ziz says he’d go slower and pick up more armour on hardcore. Gear late on needs a lot of Strength.</dd>
</dl>
<h3>How Charged Slash works with Bloodied Blade</h3>
<ul>
  <li><strong>Ready Stance:</strong> hold Bloodied Blade and your <em>next</em> sword skill is empowered. Charged Slash is that next skill: a big lightning slash. Warcries don’t break the stance.</li>
  <li><strong>Echoing Strikes</strong> is a buff: use it after Bloodied Blade and before Charged Slash, and the slash gets repeated by afterimages.</li>
  <li><strong>The Squire</strong> fights next to you and uses the gems you socket in his skill. Galvanising Blades alone adds about 20% more damage and electrifies his Earthrend blades (Ziz’s numbers ${Z}).</li>
  <li><strong>War Banner + Kalguuran Standard:</strong> place the banner before fights; the standard rides on it.</li>
</ul>`,
    },
  ],
  stages: [
    {
      n: 1, title: "Two buttons to Ogham Manor", meta: "Bloodied Blade → Charged Slash",
      intro: "Hold Bloodied Blade until you are in Ready Stance, then press Charged Slash. Do it on everything, bosses included. Bold zones have a permanent reward.",
      steps: [
        ["s1z1", "Start: <strong>Bloodied Blade</strong> (Rage I, Rapid Attacks I) + <strong>Charged Slash</strong> (Elemental Armament I, Lightning Attunement). Ziz’s early mistake: trying to auto-attack a lot in Act 1. Just Bloodied Blade → Charged Slash."],
        ["s1s2", "<strong>Clearfell:</strong> kill <strong>Beira of the Rotten Pack</strong> → +10% Cold Resistance. Mysterious Campsite: uncut skill gem."],
        ["s1s3", "<strong>Mud Burrow:</strong> kill <strong>The Devourer</strong> → uncut skill gem + support."],
        ["s1s4", "<strong>Red Vale:</strong> the <strong>Refined Armaments</strong> always drop a level 5+ weapon base: craft it into your next two-handed sword."],
        ["s1z2", "As soon as you have the gem: <strong>Volt</strong> on Charged Slash. Level ~6–7: <strong>Intimidate</strong> (press before big hits; it moves to the Squire later)."],
        ["s1s6", "<strong>Hunting Grounds:</strong> kill <strong>Crowbell</strong> → +2 weapon set passive points."],
        ["s1z3", "<strong>Freythorn:</strong> kill <strong>The King in the Mists</strong> → <strong>+30 Spirit</strong>. At level ~10: <strong>War Banner</strong> (Prolonged Duration I, Magnified Area I). Ziz: the banner is very important. Skip Herald of Blood."],
        ["s1z4", "Level ~10: <strong>Rapid Attacks II</strong> on Bloodied Blade when you have it. Rage I → II → III as they come."],
        ["s1s9", "<strong>Ogham Farmlands:</strong> Una’s Lute → +2 weapon set points. <strong>Ogham Manor:</strong> Candlemass → +20 maximum Life, then finish the act. Good place to stop."],
        ["s1z5", "Optional: Perforate and Rending Dash for bosses (the old plan). Ziz doesn’t bother: Charged Slash is his single target too.", true],
      ],
      setups: [
        card("Everything · hold, then press", "2 + 3 supports", [mk("Bloodied Blade", "main"), mk("Rage I"), mk("Rapid Attacks I"), mk("Charged Slash", "main"), mk("Elemental Armament I"), mk("Lightning Attunement"), mk("Volt")]),
        card("Before big hits", "—", [mk("Intimidate", "main")]),
        card("Spirit · after Freythorn", "2 supports", [mk("War Banner", "main"), mk("Prolonged Duration I"), mk("Magnified Area I")]),
      ],
      note: `Gems from ${VID} and ${PLAN} ${Z}. Gem levels are approximate (from the gem tier). <strong>Tree:</strong> Ziz’s first points go attack speed → <strong>Guts and Glory</strong> → <strong>Armed to the Teeth</strong>, then the Strength/Dexterity path toward Blood Rush. Press <em>Passive tree for act 1</em> to see his exact 17 points.`,
    },
    {
      n: 2, title: "Squire at the first trial", meta: "ascend ~20 · Knight",
      intro: "Same two buttons. At the Sekhemas trial around level 20, pick the Knight and take the Squire. From then on he fights next to you with your Earthrend and Intimidate.",
      steps: [
        ["s2s1", "<strong>Vastiri Outskirts:</strong> camp reward → uncut support gem."],
        ["s2s2", "<strong>Traitor’s Passage:</strong> kill <strong>Balbala</strong> → <strong>Balbala’s Barya</strong> (trial key). The Bellchest here has an uncut skill gem. Check the <a href=\"#trial\">trial cheat sheet</a>."],
        ["s2z3", "<strong>Trial of the Sekhemas</strong> (~level 20): choose <strong>Knight</strong>. Take Companion Damage → <strong>Esteemed Mentor</strong> (Summon Squire). Good place to stop."],
        ["s2z4", "Set up the <strong>Squire</strong>: give him any one- or two-handed sword (not a talisman; one with Ancestrally Boosted is a bonus). Socket <strong>Earthrend</strong> with <strong>Galvanising Blades</strong> and <strong>Upheaval</strong>, plus <strong>Intimidate</strong>, into his gem."],
        ["s2z5", "<strong>Ancestral Call</strong> on Charged Slash as soon as you have it: Ziz loves it there. Keep upgrading Elemental Armament and Rage as new tiers drop."],
        ["s2s5", "Save Orbs of Alchemy for a level 16 two-handed sword base in this act. Highest damage wins; lightning damage is great for this build."],
        ["s2s6", "<strong>Keth:</strong> kill <strong>Kabala, Constrictor Queen</strong> → +2 weapon set points. <strong>Valley of the Titans:</strong> relic → <strong>+1 charm slot</strong>."],
        ["s2s7", "<strong>Deshar:</strong> Final Letter to Shambrin → +2 weapon set points. <strong>Spires of Deshar:</strong> Sisters of Garukhan shrine → +10% Lightning Resistance."],
        ["s2z8", "Tree: <strong>Blood Rush</strong> (skill speed), then <strong>Smash</strong> and <strong>Beef</strong> (+25 Strength). Kill the act boss. Good place to stop."],
      ],
      setups: [
        card("Everything", "unchanged", [mk("Bloodied Blade", "main"), mk("Charged Slash", "main"), mk("Ancestral Call")]),
        card("Squire’s gem", "from the trial", [mk("Summon Squire", "main"), mk("Earthrend", "main"), mk("Galvanising Blades"), mk("Upheaval"), mk("Intimidate", "main")]),
        card("Ascendancy · points 1–2", "Knight", [mk("Companion Damage", "node"), mk("Esteemed Mentor (Squire)", "node")]),
      ],
      note: `Order from ${VID}: Squire first, then the Kalguuran Standard ${Z}. Costs and connections ${T}.`,
      html: `
<article class="cp-card trial-sheet" id="trial"><p class="cp-kicker">Trial cheat sheet · Act 2</p><h3>Everything for the first ascension</h3>
<ul class="checklist" data-group="trial">
  <li><label><input type="checkbox" id="st-level"><span>Level <strong>~20</strong> and <strong>Balbala’s Barya</strong> in your inventory.</span></label></li>
  <li><label><input type="checkbox" id="st-weapon"><span>Best two-handed sword you can get, plus a <strong>spare sword for the Squire</strong> (any sword; keep one from the floor).</span></label></li>
  <li><label><input type="checkbox" id="st-res"><span>Flasks topped up; resistances as high as you can manage.</span></label></li>
  <li><label><input type="checkbox" id="st-gems"><span>Earthrend, Galvanising Blades and Upheaval ready for the Squire (Intimidate moves to him).</span></label></li>
</ul>
<p><strong>In the trial:</strong> Bloodied Blade → Charged Slash for everything. War Banner down before the boss.</p>
<p><strong>At the Ascension device:</strong></p>
<ol>
  <li>Choose <strong>Knight</strong>.</li>
  <li>Point 1: <strong>Companion Damage</strong> (small). Point 2: <strong>Esteemed Mentor</strong>: grants Summon Squire.</li>
  <li>Open the Skills panel: give the Squire a sword and socket his gems.</li>
</ol>
<p class="cp-rule">Then: keep spamming Charged Slash. Next trial is the Kalguuran Standard.</p>
</article>`,
    },
    {
      n: 3, title: "Kalguuran Standard and Echoing Strikes", meta: "second ascension",
      intro: "The Trial of Chaos gives the Kalguuran Standard. Echoing Strikes arrives around level 31 and turns Charged Slash into the boss burst.",
      steps: [
        ["s3s1", "<strong>Jungle Ruins:</strong> Mighty Silverfist → +2 weapon set points. <strong>Venom Crypts:</strong> Venom Vial to Servi → 25% increased Stun Threshold."],
        ["s3s2", "<strong>Chimeral Wetlands:</strong> kill <strong>Xyclucian</strong> → <strong>Chimeral Inscribed Ultimatum</strong> (Trial of Chaos key)."],
        ["s3z3", "<strong>Trial of Chaos:</strong> Banner Duration → <strong>Bannerlord</strong>, pick the <strong>Kalguuran Standard</strong> (Ziz: he’d take it from the start; skip the Vaal one). It uses your War Banner. Good place to stop."],
        ["s3z4", "Kalguuran Standard supports (Ziz is testing them): <strong>Living Lightning</strong>, <strong>Shock</strong>, <strong>Potent Exposure</strong>, <strong>Lightning Exposure</strong>: the standard shocks and adds lightning exposure."],
        ["s3z5", "Level ~31: <strong>Echoing Strikes</strong> (Second Wind, Heightened Charges). Boss combo: banner down → Bloodied Blade → Echoing Strikes → Charged Slash. See <a href=\"#bossing\">Boss combo</a>."],
        ["s3s6", "<strong>Jiquani’s Machinarium:</strong> Blackjaw → +10% Fire Resistance. <strong>Azak Bog:</strong> Ignagduk → <strong>+30 Spirit</strong>: <strong>Herald of Ash</strong> (Vitality). <strong>Aggorat:</strong> Sacrificial Heart → +2 weapon set points."],
        ["s3z7", "Tree: <strong>Shockwaves</strong>, <strong>Singular Purpose</strong>, then Rage on Hit → <strong>Prolonged Fury</strong>. Finish the act. Good place to stop."],
        ["s3z8", "Optional, Ziz’s level-68 setup: <strong>Gladiator’s Prowess</strong> (level ~31) in place of Bloodied Blade, with Rage III, Rapid Attacks II and Charge Inhibitor. Bloodied Blade is fine until then.", true],
      ],
      setups: [
        card("Everything", "lightning", [mk("Bloodied Blade", "main"), mk("Charged Slash", "main"), mk("Elemental Armament II"), mk("Lightning Attunement"), mk("Volt"), mk("Ancestral Call")]),
        card("Boss burst · from ~31", "2 supports", [mk("Echoing Strikes", "main"), mk("Second Wind"), mk("Heightened Charges")]),
        card("Standard · Bannerlord", "Ziz testing", [mk("Kalguuran Standard", "main"), mk("Living Lightning"), mk("Shock"), mk("Potent Exposure"), mk("Lightning Exposure")]),
        card("Ascendancy · points 3–4", "Knight", [mk("Banner Duration", "node"), mk("Bannerlord: Kalguuran", "node")]),
      ],
      note: `Act 3 rewards from the last Early Access checklist ${U}. Gems ${Z}.`,
    },
    {
      n: 4, title: "Lead the Crusade, sword nodes", meta: "Act 4 · third ascension",
      intro: "Nothing changes in how you play. The third ascension adds Glory for the banner, the tree picks up sword speed, a jewel socket and Spirit of Daresso.",
      steps: [
        ["s4s1", "<strong>Isle of Kin:</strong> Blind Beast → Greater Rune. <strong>Journey’s End:</strong> Omniphobia (with the Dark Mists) → +2 weapon set points."],
        ["s4s2", `<strong>Whakapanu Island:</strong> Great White One → permanent choice: read both and take the Life/defence one. ${U}`],
        ["s4s3", "<strong>Halls of the Dead:</strong> three trials → resistance tattoo. <strong>Trial of the Ancestors:</strong> Yama the White → +2 weapon set points. <strong>Abandoned Prison:</strong> Goddess of Justice → Life flask recovery."],
        ["s4z4", "<strong>Third ascension:</strong> Banner Area → <strong>Lead the Crusade</strong> (Ziz picks Crusade of Justice). Skills that need Glory generate it over time, so the banner is up more often."],
        ["s4z5", "Upgrades as they drop: <strong>Rage III</strong> on Bloodied Blade, <strong>Ancestral Call II</strong> on Charged Slash, <strong>Seething Metal</strong> if you have Spirit left."],
        ["s4z6", "Tree: <strong>Battle Dance</strong>, sword damage and speed, a <strong>jewel socket</strong> (attack speed, damage, lightning), <strong>Spirit of Daresso</strong> (sword skills from Ready Stance can be Echoed), <strong>Heavy Blade</strong>, <strong>Ripping Blade</strong>. Cap resistances, finish the act. Good place to stop."],
        ["s4o1", "Optional: Eye of Hinekora (+5% max Mana), Singing Caverns clam (all-res amulet).", true],
      ],
      setups: [
        card("Everything", "upgrades", [mk("Bloodied Blade", "main"), mk("Rage III"), mk("Rapid Attacks II"), mk("Charged Slash", "main"), mk("Ancestral Call II")]),
        card("Spirit", "as it allows", [mk("War Banner", "main"), mk("Herald of Ash", "main"), mk("Seething Metal", "main")]),
        card("Ascendancy · points 5–6", "Knight", [mk("Banner Area", "node"), mk("Lead the Crusade", "node")]),
      ],
      note: `Act 4 rewards from the last Early Access checklist ${U}. Ziz hadn’t done his third ascension when he recorded; the order is what he said he’d take ${Z}.`,
    },
    {
      n: 5, label: "5–6", title: "New acts, then maps", meta: "Giant’s Blood later",
      intro: "Acts 5 and 6 are new in 1.0 and Ziz didn’t describe them. Keep playing the same way; the tree continues into Rage, Mass Hysteria and two-handed damage.",
      steps: [
        ["s5s1", "Before Act 5: resistances capped, life on every slot, movement speed boots."],
        ["s5z2", "Take every permanent reward you see (Spirit, resistances, passive points, life)."],
        ["s5z3", "<strong>Giant’s Blood</strong> (two-handers in one hand) <strong>only</strong> when you have a second good two-handed sword <em>and</em> the Strength for both. Ziz got there around level 45–50 with Strength on his ring, amulet and helmet and Jarngreipr gloves. Without the gear, skip it and take the next nodes."],
        ["s5z4", "Tree after that: max Rage → <strong>Battle Trance</strong>, attack speed → <strong>Mass Hysteria</strong>, two-handed damage → <strong>Colossal Weapon</strong>, <strong>Overwhelm</strong>, <strong>Adrenaline Rush</strong>, dual-wield speed → <strong>Blade Flurry</strong>."],
        ["s5z5", `<strong>Fourth ascension:</strong> Ziz hadn’t taken it yet ${PEND}. Check his planner when you get there.`],
        ["s5z6", "Entering maps: re-check gear, then Ziz’s planner for anything he changed."],
        ["s5o1", "Optional, his weapon set 2: a dagger for <strong>Shroud</strong> (mobility; resets on kill) and a shield for <strong>Parry</strong>. He barely parries.", true],
      ],
      setups: [
        card("Mapping", "unchanged", [mk("Bloodied Blade", "main"), mk("Charged Slash", "main")]),
        card("Weapon set 2 · optional", "dagger + shield", [mk("Shroud", "main"), mk("Parry", "main")]),
      ],
      note: `Ziz’s level-68 gear: two two-handed swords, Jarngreipr gloves, Strength on several slots ${Z}. Items in his planner are what he had, not a shopping list.`,
    },
  ],
  after: [
    {
      id: "ascendancy", title: "Ascendancy: Knight (Ziz’s order), Master at Arms as the alternative",
      html: `
<div class="callout info"><p class="lead">Knight, in Ziz’s order</p><p>Squire first, then the Kalguuran Standard, then Lead the Crusade. Ziz said that if he could start again he’d take the Kalguuran Standard from the beginning and skip the Vaal one and the bleed setup ${Z}. Each Knight notable costs 2 points (a small node + the notable) ${T}.</p></div>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Ascension</th><th>Points</th><th>Take</th><th>Why</th></tr></thead>
<tbody>
<tr class="hl-row"><td>1 · Act 2 Sekhemas (~20)</td><td>2</td><td>Companion Damage → <strong>Esteemed Mentor</strong></td><td>Grants <strong>Summon Squire</strong>: a reviving companion one level below you who takes 80% less damage, wears the sword you give him and uses the gems you socket ${T}.</td></tr>
<tr class="hl-row"><td>2 · Act 3 Trial of Chaos</td><td>2</td><td>Banner Duration → <strong>Bannerlord</strong>: Kalguuran Standard</td><td>Lightning standard on your War Banner. Ziz runs it with shock and lightning exposure supports.</td></tr>
<tr><td>3</td><td>2</td><td>Banner Area → <strong>Lead the Crusade</strong></td><td>Skills that need Glory generate 3 Glory every 2 seconds ${T}, so the banner comes back faster. Ziz picks “Crusade of Justice” ${U}.</td></tr>
<tr><td>4</td><td>2</td><td>${PEND}</td><td>Not taken in Ziz’s video. Options: Honourbound (Valour, waves of justice), Glorious Entrance (Liberator’s Chariot), Righteous Bastion (Guard from blocked damage, needs a shield) ${T}.</td></tr>
</tbody></table></div>
<h3>The Squire</h3>
<ul>
  <li><strong>Lazy setup (what Ziz uses):</strong> any sword, ideally with Ancestrally Boosted. In his gem: <strong>Earthrend</strong> with <strong>Galvanising Blades</strong> (most important) and <strong>Upheaval</strong>, then <strong>Intimidate</strong>. Ziz’s maths: Galvanising Blades is about 20% more damage plus electrified blades, Intimidate about 10% more ${Z}.</li>
  <li><strong>Try-hard setup (skip for now):</strong> one or two Greentusk uniques and Engage with Faster Attacks so the Squire spams Frenzy Charges while you stand next to him. Ziz calls it brain-melting.</li>
  <li>The Squire can’t use talismans, only melee martial weapons, and gets +25 to an attribute per socketed gem that needs it ${T}.</li>
</ul>
<h3>Master at Arms instead?</h3>
<p>Still a fine pick and one of the most played ascendancies on the day-1 ladder. The skills on this page work with it too. The old Master at Arms order was Blood of the Arena → Manifold Master (Ruin on the main set) → Defensive Styles → Traditions of Combat (Karui Artefacts, +200 Life); every node is listed below in <a href="#maa-nodes">Master at Arms: every node</a>. Ziz’s route is the one proven into maps, so it’s the one to follow ${U}.</p>
<h3>Where the points come from</h3>
<p>8 points total, 2 per ascension: Act 2 Trial of the Sekhemas (Balbala’s Barya), Act 3 Trial of Chaos (Chimeral Inscribed Ultimatum), then later trials ${U}.</p>`,
    },
    {
      id: "tree", title: "Passive tree (Ziz’s exact points)",
      html: `
<div class="p2tree" data-plan="sword-knight"><p class="note">Loading the passive tree…</p></div>
<p class="note">Interactive tree: GGG’s official 1.0 tree data, with <strong>Ziz’s own allocation order</strong> copied node for node from ${PLAN} (91 points at level 68) ${Z}. The act buttons cut his order at about the points you’ll have by then (levels plus quest points); that cut-off is my estimate ${U}. Two notables near the start (Guts and Glory, Armed to the Teeth) and the small nodes before them are named as in his planner: GGG’s Dec 10 preview export still calls that cluster Projectile, so read their text in game.</p>
<h3>His order, notable by notable</h3>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Points</th><th>Notable</th><th>What it gives</th></tr></thead>
<tbody>
<tr><td>5</td><td>Guts and Glory</td><td>Attack cluster next to the start (text in game) ${U}</td></tr>
<tr><td>8</td><td>Armed to the Teeth</td><td>Same cluster (text in game) ${U}</td></tr>
<tr class="hl-row"><td>24</td><td>Blood Rush</td><td>6% increased Skill Speed; part of skill mana costs converted to life costs ${T}</td></tr>
<tr><td>27</td><td>Smash</td><td>20% increased melee damage, 40% increased against heavy-stunned enemies ${T}</td></tr>
<tr><td>31</td><td>Beef</td><td>+25 Strength ${T}</td></tr>
<tr><td>36</td><td>Shockwaves</td><td>25% increased area of effect after stunning with a two-handed melee weapon ${T}</td></tr>
<tr class="hl-row"><td>38</td><td>Singular Purpose</td><td>40% increased damage with two-handed weapons; 20% stun buildup; 5% reduced attack speed ${T}</td></tr>
<tr><td>42</td><td>Prolonged Fury</td><td>Rage is lost 25% slower (after three Rage on Hit nodes) ${T}</td></tr>
<tr><td>54</td><td>Battle Dance</td><td>35% increased attack damage while moving ${T}</td></tr>
<tr><td>59–60</td><td>Jewel socket, Spirit of Daresso</td><td>Sword skills used from Ready Stance have 20% chance to be Echoed ${T}</td></tr>
<tr><td>62–63</td><td>Heavy Blade, Ripping Blade</td><td>Sword area and attack speed per enemy killed recently ${T}</td></tr>
<tr><td>67</td><td>Giant’s Blood (keystone)</td><td>Two-handers in one hand, but triples weapon attribute requirements. <strong>Only with the gear</strong> (see Acts 5–6) ${T}</td></tr>
<tr><td>71</td><td>Battle Trance</td><td>+8 maximum Rage (after three +2 Rage nodes) ${T}</td></tr>
<tr><td>75</td><td>Mass Hysteria</td><td>Attack speed for you and allies in your Presence ${T}</td></tr>
<tr><td>80–82</td><td>Colossal Weapon, Overwhelm</td><td>12% attack area +10 Strength; 25% two-handed damage ${T}</td></tr>
<tr><td>86–91</td><td>Adrenaline Rush, Blade Flurry</td><td>Speed if you killed recently; attack speed while dual wielding ${T}</td></tr>
</tbody></table></div>
<p class="note">His video order differs a little from the planner (he mentions Prolonged Fury, then Mass Hysteria, then max Rage); the planner is his snapshot of the finished character, so the viewer follows it. He also says he may go for lightning nodes or the Greatsword area next.</p>`,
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
      id: "gear", title: "Gear priorities",
      html: `
<ul class="checklist" data-group="gear">
  <li><label><input type="checkbox" id="gz-sword"><span><strong>Two-handed sword:</strong> damage first; lightning damage is great since most of the build’s damage is lightning. Ziz barely upgraded and was still fine on a level-22 sword at level 44 ${Z}.</span></label></li>
  <li><label><input type="checkbox" id="gz-squire"><span><strong>A sword for the Squire</strong> from the first trial on. Any sword works; Ancestrally Boosted is a bonus.</span></label></li>
  <li><label><input type="checkbox" id="g-boots"><span><strong>Boots: movement speed</strong>, plus life and resistances.</span></label></li>
  <li><label><input type="checkbox" id="gz-def"><span><strong>Armour and life</strong> on body, helmet, belt; resistances everywhere. Ziz says he isn’t very tanky and would add a lot more armour on hardcore ${Z}.</span></label></li>
  <li><label><input type="checkbox" id="gz-str"><span><strong>Strength</strong> on rings, amulet and helmet once you plan Giant’s Blood: two two-handers with tripled requirements need a lot. Ziz used <strong>Jarngreipr</strong> gloves for the Strength ${Z}.</span></label></li>
  <li><label><input type="checkbox" id="g-craft"><span>Cheap upgrades: craft the Red Vale base and the Act 2 level-16 base with Orbs of Alchemy; gold-gamble sword bases at vendors.</span></label></li>
</ul>
<p class="note">Uniques Ziz mentions (none required): Wake of Destruction boots (he wants to replace them) and Blood Price. He is also trying Seething Metal, a Spirit skill: fun, not overpowered. Prices unknown until the economy settles.</p>`,
    },
    {
      id: "defences", title: "Defences",
      html: `
<ul>
  <li><strong>Base:</strong> armour/evasion hybrid with life on every slot, elemental resistances capped at 75%.</li>
  <li><strong>Squire:</strong> he takes 80% less damage and has +30% to all elemental resistances, so he rarely dies and keeps aggro off you ${T}.</li>
  <li><strong>Banner:</strong> keep it up; Lead the Crusade makes it come back sooner.</li>
  <li><strong>Herald of Ash with Vitality</strong> in Ziz’s planner; he says Vitality isn’t essential ${Z}.</li>
  <li><strong>Charms:</strong> 6 charm slots in 1.0 ${O}. Fill them as you find them.</li>
  <li>If you die a lot in Acts 4–6, slow down and buy armour and life before more damage (Ziz’s own advice for hardcore).</li>
</ul>`,
    },
    {
      id: "bossing", title: "Boss combo",
      html: `
<div class="rot"><ol class="rot-steps">
  <li><span class="rot-n">1</span><div><strong>War Banner down</strong> before the fight (the Kalguuran Standard comes with it from the second ascension).</div></li>
  <li><span class="rot-n">2</span><div><strong>Blood Rage</strong> if you use it (Ziz’s lazy setup has it; optional).</div></li>
  <li><span class="rot-n">3</span><div><strong>Bloodied Blade</strong> (or Gladiator’s Prowess later): hold until Ready Stance.</div></li>
  <li><span class="rot-n">4</span><div><strong>Echoing Strikes</strong> while in Ready Stance: afterimages repeat your next strike.</div></li>
  <li><span class="rot-n">5</span><div><strong>Charged Slash</strong>: it gets echoed. Repeat from 3.</div></li>
</ol></div>
<p class="note">From ${VID} ${Z}. Ziz says he got the combo wrong half the time and still melted bosses, so don’t stress the order. Before level ~31 (no Echoing Strikes) it’s just Bloodied Blade → Charged Slash with Intimidate from the Squire.</p>`,
    },
    {
      id: "fallback", title: "Fallbacks",
      html: `
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Fallback</th><th>Why</th></tr></thead>
<tbody>
<tr><td><strong>Master at Arms</strong> (same skills)</td><td>If you prefer it at a trial; see <a href="#ascendancy">Ascendancy</a>. Popular on the day-1 ladder.</td></tr>
<tr><td><strong><a href="/poe2/djinn-disciple">Djinn Disciple</a></strong></td><td>The backup character if swords stop being fun.</td></tr>
<tr><td><strong>Shield Wall Warbringer</strong></td><td>Safest melee alternative; blocks and totems carry the defence.</td></tr>
</tbody></table></div>
<p class="note">Druid and Monk are left out on purpose. The full shortlist is on the <a href="/poe2#shortlist">PoE 2 plan page</a>.</p>`,
    },
    {
      id: "sources", title: "Sources",
      html: `
<ul>
  <li>Zizaran, ${a("https://www.youtube.com/watch?v=zadlnBHu-8Y", "One of my SMOOTHEST Leveling Experiences! - Day 1 Knight Build Update")} (Dec 12 2026, transcript read) and his ${a("https://maxroll.gg/poe2/planner/pqfmkm08", "Maxroll planner “Knight for video”")} (level 68: gems, gear, passive order read directly).</li>
  <li>Zizaran, ${a("https://www.youtube.com/watch?v=u_sjIG39jGk", "My League Start Build! - Duelist KNIGHT Ascended Guide")} (Dec 11, pre-launch plan).</li>
  <li>${a("https://pathofexile2.com/community/post/683", "Official 1.0.0 patch notes")} and ${GGG} (1.0.0 preview, Dec 10) for node text and costs.</li>
  <li>Zone rewards for Acts 1–4 come from the last Early Access checklist; Acts 5–6 have no route here yet.</li>
  <li><strong>Not verified:</strong> the names and text of the first notable cluster (see Still open), the “Crusade of Justice” option name, and the act cut-offs in the tree viewer.</li>
</ul>`,
    },
  ],
};
