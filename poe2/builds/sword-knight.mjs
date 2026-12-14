// PoE 2 1.0 — Duelist Knight, two-handed sword, following Zizaran's Knight guide (Dec 13 2026).
// Sources: Zizaran "One of my SMOOTHEST Leveling Experiences! - Day 1 Knight Build Update" (https://www.youtube.com/watch?v=zadlnBHu-8Y, transcript read)
// and his guide planner "Charged Slash Sword Knight Zizaran Guide" (https://maxroll.gg/poe2/planner/zyr0f0jw, Dec 13: gems per act, notes, exact passive order).
// Earlier snapshot planner: https://maxroll.gg/poe2/planner/pqfmkm08 (Dec 12).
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
const PLAN = a("https://maxroll.gg/poe2/planner/zyr0f0jw", "Ziz’s guide planner");
const VID2 = a("https://www.youtube.com/watch?v=huz9Z_iBP9U", "Ziz’s Knight guide video");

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
  planner: "https://maxroll.gg/poe2/planner/zyr0f0jw",
  plannerLabel: "Open Ziz’s guide planner (act by act, Dec 13)",
  quickLinks: [["trial", "Trial cheat sheet"], ["bossing", "Boss tips"]],
  title: "PoE 2 — 1.0 · Sword Duelist Knight (Zizaran’s guide)",
  status: "Launch pick · Ziz guide",
  levelingIntro: `Act by act, zone by zone, following ${PLAN} (Dec 13: his gems act by act and his exact passive order) and his videos. The bar at the bottom always shows your act, next step and skills: press <strong>✓ Done</strong> as you go. Every act ends at a good place to stop. Each act has a <strong>Passive tree</strong> button that shows Ziz’s own points for that act. Progress saves in this browser only.`,
  patch: "1.0.0 (official notes) + launch hotfixes, Dec 11–12 2026",
  compiled: "Tue Dec 8 2026, switched to Zizaran’s Knight route Dec 12, updated to his full guide Sun Dec 13 2026 (America/Toronto)",
  listBlurb: "Duelist → Knight (Zizaran’s route)",
  homeBlurb: "Bloodied Blade → Charged Slash, spammed from Act 1 to maps, lightning supports, Squire + Kalguuran Standard. Follows Zizaran’s Dec 13 guide: his gems, ascendancy order and passive points, act by act.",
  hero: {
    eyebrow: "Path of Exile 2 · Full Release 1.0 · Conquerors of Wraeclast",
    title: "Duelist Knight, two-handed sword (Zizaran’s guide)",
    lede: "Phil’s launch character. Hold Bloodied Blade, press Charged Slash: that’s the whole campaign, bosses included. Lightning supports on Charged Slash, the Squire at the first trial, the Kalguuran Standard at the second. <strong>Follows Zizaran’s Dec 13 guide</strong>: he played it from launch into maps, then wrote it up act by act as a simplified version for the campaign and mapping. The <a href=\"/poe2/djinn-disciple\">Djinn Disciple</a> is still the backup.",
    pills: ["PoE 2 only", "Patch 1.0.0", "Softcore trade", "Proven live (Ziz, maps)", "Updated Dec 13 2026"],
  },
  callouts: [
    { kind: "info", title: "Dec 13: updated to Ziz’s full guide",
      html: `Ziz turned his launch character into a guide: ${PLAN} with gems for every act and notes, plus ${VID2}. It’s a simplified version of what he played: no Echoing Strikes, Gladiator’s Prowess or Blood Rage, just Bloodied Blade → Charged Slash with a Squire and the Kalguuran Standard. He tried Cyclone, Worldcutter and more, and says none of it was worth the effort compared to those two buttons ${Z}. The tree viewer now follows his new passive order.` },
    { kind: "info", title: "Ziz’s best tip: don’t wait for Bloodied Blade",
      html: `You don’t need to let Bloodied Blade finish its animation. Very early in it, press and hold your Charged Slash key. That’s the whole rhythm: tap Bloodied Blade, hold Charged Slash ${Z}.` },
    { kind: "warn", title: "What Ziz skips",
      html: `Heralds barely matter (he tried Thunder and Blood; Herald of Ash is just what he runs). Blood Rage and Frenzy Charge tricks are clunky. Cyclone takes more effort and needs bleed or really good gear. The Greentusk Squire setup is for maps only ${Z}.` },
    { kind: "info", title: "How to read the tags",
      html: `${Z} = from Zizaran’s guide planner or videos. ${O} = from the ${NOTES} or GGG itself. ${T} = read from GGG’s tree export. ${U} = my inference or a detail Ziz didn’t confirm. ${PEND} = not known yet.` },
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
  <li><label><input type="checkbox" id="pz-crusade"><span><strong>Lead the Crusade</strong> (third ascension): Ziz writes “Crusade of Justice”. Confirm the option name on the node in game. ${U}</span></label></li>
  <li><label><input type="checkbox" id="pz-fourth2"><span><strong>Fourth ascension</strong>: answered Dec 13. Block → <strong>Righteous Bastion</strong>, if you use a shield (Ziz does) ${Z}.</span></label></li>
  <li><label><input type="checkbox" id="pz-hotfix"><span>Hotfixes 1–7 (Dec 11–13) fixed crashes and boss bugs; Shroud temporarily can’t kill with hits (still fine for moving). Nothing else changed for this build.</span></label></li>
</ul>`,
    },
    {
      id: "build", title: "The build at a glance",
      html: `
<dl class="props">
<dt>Class</dt><dd>Duelist (Str/Dex, shares its tree start with Mercenary)</dd>
<dt>Ascendancy</dt><dd><strong>Knight</strong>: Squire → Kalguuran Standard → Lead the Crusade → Righteous Bastion (with a shield). See <a href="#ascendancy">Ascendancy</a> ${Z}</dd>
<dt>Weapon</dt><dd>Two-handed sword. Later, Giant’s Blood lets you hold it in one hand: Ziz uses a two-handed sword plus a shield (Svalinn). Weapon set 2: a talisman for Pounce (or a dagger for Shroud) just to move faster.</dd>
<dt>The skill</dt><dd><strong>Bloodied Blade → Charged Slash</strong>, all game, packs and bosses. Most of the damage is lightning, from the supports.</dd>
<dt>Single target</dt><dd>Early: Earthrend yourself, Infernal Cry, War Banner. From Act 2 the Squire casts Earthrend for you. Shock and Awe from the third ascension. See <a href="#bossing">Boss tips</a>.</dd>
<dt>Spirit</dt><dd>War Banner, then Herald of Ash (Act 3), then Berserk in maps if you have Spirit left.</dd>
<dt>Squire</dt><dd>Give him a sword; socket Earthrend with Galvanising Blades (and Upheaval from Act 4). Maps: Greentusk swap (see Acts 5–6).</dd>
<dt>Risks</dt><dd>Not very tanky early. The Squire sometimes gets stuck on walls, mostly in maps with the Greentusk setup.</dd>
</dl>
<h3>How it works</h3>
<ul>
  <li><strong>Ready Stance:</strong> Bloodied Blade puts you in Ready Stance and Charged Slash spends it for a big lightning slash. Press Charged Slash early in Bloodied Blade’s animation; you don’t have to wait ${Z}.</li>
  <li><strong>The Squire</strong> fights next to you and uses the gems you socket in his skill. Galvanising Blades I is about 15% more damage, and your Charged Slash electrocutes his Earthrend spires (Ziz’s notes ${Z}).</li>
  <li><strong>War Banner + Kalguuran Standard:</strong> place the banner before fights; the standard rides on it and adds lightning explosions and lightning buffs.</li>
  <li><strong>Glory</strong> (from the third ascension) pays for Shock and Awe, extra damage that is easy to keep ready.</li>
</ul>`,
    },
  ],
  stages: [
    {
      n: 1, title: "Two buttons to Ogham Manor", meta: "Bloodied Blade → Charged Slash",
      intro: "Tap Bloodied Blade, then press and hold Charged Slash early in its animation. Do it on everything, bosses included. Bold zones have a permanent reward.",
      steps: [
        ["s1z1", "Start: <strong>Bloodied Blade</strong> (Rage I, Rapid Attacks I) + <strong>Charged Slash</strong> (Elemental Armament I, Lightning Attunement). Press Charged Slash early in Bloodied Blade’s animation."],
        ["s1s2", "<strong>Clearfell:</strong> kill <strong>Beira of the Rotten Pack</strong> → +10% Cold Resistance. Mysterious Campsite: uncut skill gem."],
        ["s1s3", "<strong>Mud Burrow:</strong> kill <strong>The Devourer</strong> → uncut skill gem + support."],
        ["s1s4", "<strong>Red Vale:</strong> the <strong>Refined Armaments</strong> always drop a level 5+ weapon base: craft it into your next two-handed sword."],
        ["s1z2b", "Level ~6–7: <strong>Infernal Cry</strong> before bosses. <strong>Earthrend</strong> (Galvanising Blades I, Upheaval) for extra single target until the Squire takes it over. Optional: a talisman on weapon set 2 for <strong>Pounce</strong> to move faster."],
        ["s1s6", "<strong>Hunting Grounds:</strong> kill <strong>Crowbell</strong> → +2 weapon set passive points."],
        ["s1z3b", "<strong>Freythorn:</strong> kill <strong>The King in the Mists</strong> → <strong>+30 Spirit</strong>. At level ~10: <strong>War Banner</strong> (Magnified Area I, Prolonged Duration I). Skip Herald of Blood."],
        ["s1z4b", "Tree: attack speed → <strong>Guts and Glory</strong> → <strong>Armed to the Teeth</strong>, then two-handed damage to <strong>Colossal Weapon</strong>. Press <em>Passive tree for act 1</em>."],
        ["s1s9", "<strong>Ogham Farmlands:</strong> Una’s Lute → +2 weapon set points. <strong>Ogham Manor:</strong> Candlemass → +20 maximum Life, then finish the act. Good place to stop."],
      ],
      setups: [
        card("Everything · tap, then hold", "2 + 2 supports", [mk("Bloodied Blade", "main"), mk("Rage I"), mk("Rapid Attacks I"), mk("Charged Slash", "main"), mk("Elemental Armament I"), mk("Lightning Attunement")]),
        card("Single target · until the Squire", "2 supports", [mk("Earthrend", "main"), mk("Galvanising Blades I"), mk("Upheaval"), mk("Infernal Cry", "main")]),
        card("Spirit · after Freythorn", "2 supports", [mk("War Banner", "main"), mk("Magnified Area I"), mk("Prolonged Duration I")]),
        card("Weapon set 2 · optional", "talisman", [mk("Pounce", "main")]),
      ],
      note: `Gems from ${PLAN}, “Act 1” step ${Z}. Gem levels are approximate (from the gem tier). Intimidate is no longer in his setup.`,
    },
    {
      n: 2, title: "Squire at the first trial", meta: "ascend ~20 · Knight",
      intro: "Same two buttons. At the Sekhemas trial around level 20, pick the Knight and take the Squire: he now casts Earthrend for you.",
      steps: [
        ["s2s1", "<strong>Vastiri Outskirts:</strong> camp reward → uncut support gem."],
        ["s2s2", "<strong>Traitor’s Passage:</strong> kill <strong>Balbala</strong> → <strong>Balbala’s Barya</strong> (trial key). The Bellchest here has an uncut skill gem. Check the <a href=\"#trial\">trial cheat sheet</a>."],
        ["s2z3", "<strong>Trial of the Sekhemas</strong> (~level 20): choose <strong>Knight</strong>. Take Companion Damage → <strong>Esteemed Mentor</strong> (Summon Squire). Good place to stop."],
        ["s2z4b", "Set up the <strong>Squire</strong>: give him a sword (two-handed works; Ancestrally Boosted is a bonus). Move <strong>Earthrend</strong> with <strong>Galvanising Blades</strong> into his gem."],
        ["s2z5b", "<strong>Elemental Armament II</strong> on Charged Slash when you find it."],
        ["s2s5", "Save Orbs of Alchemy for a level 16 two-handed sword base in this act. Highest damage wins; lightning damage is great for this build."],
        ["s2s6", "<strong>Keth:</strong> kill <strong>Kabala, Constrictor Queen</strong> → +2 weapon set points. <strong>Valley of the Titans:</strong> relic → <strong>+1 charm slot</strong>."],
        ["s2s7", "<strong>Deshar:</strong> Final Letter to Shambrin → +2 weapon set points. <strong>Spires of Deshar:</strong> Sisters of Garukhan shrine → +10% Lightning Resistance."],
        ["s2z8b", "Tree: <strong>Overwhelm</strong>, then Rage on Hit → <strong>Prolonged Fury</strong>. Kill the act boss. Good place to stop."],
      ],
      setups: [
        card("Everything", "unchanged", [mk("Bloodied Blade", "main"), mk("Rage I"), mk("Rapid Attacks I"), mk("Charged Slash", "main"), mk("Elemental Armament II"), mk("Lightning Attunement")]),
        card("Squire’s gem", "from the trial", [mk("Summon Squire", "main"), mk("Earthrend", "main"), mk("Galvanising Blades I")]),
        card("Ascendancy · points 1–2", "Knight", [mk("Companion Damage", "node"), mk("Esteemed Mentor (Squire)", "node")]),
      ],
      note: `“Act 2” step of ${PLAN}: the main change is ascending and getting the Squire ${Z}. Costs and connections ${T}.`,
      html: `
<article class="cp-card trial-sheet" id="trial"><p class="cp-kicker">Trial cheat sheet · Act 2</p><h3>Everything for the first ascension</h3>
<ul class="checklist" data-group="trial">
  <li><label><input type="checkbox" id="st-level"><span>Level <strong>~20</strong> and <strong>Balbala’s Barya</strong> in your inventory.</span></label></li>
  <li><label><input type="checkbox" id="st-weapon"><span>Best two-handed sword you can get, plus a <strong>spare sword for the Squire</strong> (keep one from the floor).</span></label></li>
  <li><label><input type="checkbox" id="st-res"><span>Flasks topped up; resistances as high as you can manage.</span></label></li>
  <li><label><input type="checkbox" id="st-gems"><span>Earthrend and Galvanising Blades ready to move into the Squire.</span></label></li>
</ul>
<p><strong>In the trial:</strong> Bloodied Blade → Charged Slash for everything. War Banner down and Infernal Cry before the boss.</p>
<p><strong>At the Ascension device:</strong></p>
<ol>
  <li>Choose <strong>Knight</strong>.</li>
  <li>Point 1: <strong>Companion Damage</strong> (small). Point 2: <strong>Esteemed Mentor</strong>: grants Summon Squire.</li>
  <li>Open the Skills panel: give the Squire a sword and socket Earthrend + Galvanising Blades in his skill.</li>
</ol>
<p class="cp-rule">Then: keep spamming Charged Slash. Next trial is the Kalguuran Standard.</p>
</article>`,
    },
    {
      n: 3, title: "Kalguuran Standard and Herald of Ash", meta: "second ascension",
      intro: "The Trial of Chaos gives the Kalguuran Standard: lightning explosions and lightning buffs around your banner. Spend the Act 3 Spirit on Herald of Ash.",
      steps: [
        ["s3s1", "<strong>Jungle Ruins:</strong> Mighty Silverfist → +2 weapon set points. <strong>Venom Crypts:</strong> Venom Vial to Servi → 25% increased Stun Threshold."],
        ["s3s2", "<strong>Chimeral Wetlands:</strong> kill <strong>Xyclucian</strong> → <strong>Chimeral Inscribed Ultimatum</strong> (Trial of Chaos key)."],
        ["s3z3", "<strong>Trial of Chaos:</strong> Banner Duration → <strong>Bannerlord</strong>, pick the <strong>Kalguuran Standard</strong>. It uses your War Banner. Good place to stop."],
        ["s3z4b", "<strong>Kalguuran Standard</strong> with <strong>Living Lightning I</strong> and <strong>Shock</strong>. Add <strong>Volt</strong> to Charged Slash."],
        ["s3s6", "<strong>Jiquani’s Machinarium:</strong> Blackjaw → +10% Fire Resistance. <strong>Azak Bog:</strong> Ignagduk → <strong>+30 Spirit</strong>: <strong>Herald of Ash</strong>. <strong>Aggorat:</strong> Sacrificial Heart → +2 weapon set points."],
        ["s3z7b", "Tree: attack speed → <strong>Mass Hysteria</strong>, max Rage → <strong>Battle Trance</strong>, skill speed → <strong>Blood Rush</strong>. Finish the act. Good place to stop."],
      ],
      setups: [
        card("Everything", "3 supports", [mk("Bloodied Blade", "main"), mk("Rage I"), mk("Rapid Attacks I"), mk("Charged Slash", "main"), mk("Elemental Armament II"), mk("Lightning Attunement"), mk("Volt")]),
        card("Standard · Bannerlord", "2 supports", [mk("Kalguuran Standard", "main"), mk("Living Lightning I"), mk("Shock")]),
        card("Spirit", "after Azak Bog", [mk("War Banner", "main"), mk("Herald of Ash", "main")]),
        card("Ascendancy · points 3–4", "Knight", [mk("Banner Duration", "node"), mk("Bannerlord: Kalguuran", "node")]),
      ],
      note: `“Act 3” step of ${PLAN} ${Z}. Act 3 rewards from the last Early Access checklist ${U}.`,
    },
    {
      n: 4, title: "Lead the Crusade, two-handed nodes", meta: "Act 4 · third ascension",
      intro: "Nothing changes in how you play. The third ascension adds Glory generation, the tree picks up Singular Purpose, Smash, Shockwaves and Greatsword.",
      steps: [
        ["s4s1", "<strong>Isle of Kin:</strong> Blind Beast → Greater Rune. <strong>Journey’s End:</strong> Omniphobia (with the Dark Mists) → +2 weapon set points."],
        ["s4s2", `<strong>Whakapanu Island:</strong> Great White One → permanent choice: read both and take the Life/defence one. ${U}`],
        ["s4s3", "<strong>Halls of the Dead:</strong> three trials → resistance tattoo. <strong>Trial of the Ancestors:</strong> Yama the White → +2 weapon set points. <strong>Abandoned Prison:</strong> Goddess of Justice → Life flask recovery."],
        ["s4z4", "<strong>Third ascension:</strong> Banner Area → <strong>Lead the Crusade</strong> (Ziz: Crusade of Justice). Skills that need Glory generate it over time."],
        ["s4z5b", "Add <strong>Innervate</strong> to the Kalguuran Standard and <strong>Upheaval</strong> to the Squire’s Earthrend."],
        ["s4z6b", "Tree: two-handed damage → <strong>Singular Purpose</strong>, <strong>Smash</strong>, <strong>Shockwaves</strong>, <strong>Greatsword</strong> and a <strong>jewel socket</strong>. Cap resistances, finish the act. Good place to stop."],
        ["s4o1", "Optional: Eye of Hinekora (+5% max Mana), Singing Caverns clam (all-res amulet).", true],
      ],
      setups: [
        card("Standard", "3 supports", [mk("Kalguuran Standard", "main"), mk("Living Lightning I"), mk("Shock"), mk("Innervate")]),
        card("Squire’s gem", "+ Upheaval", [mk("Summon Squire", "main"), mk("Earthrend", "main"), mk("Galvanising Blades I"), mk("Upheaval")]),
        card("Ascendancy · points 5–6", "Knight", [mk("Banner Area", "node"), mk("Lead the Crusade", "node")]),
      ],
      note: `“Act 4” step of ${PLAN} ${Z}. Act 4 rewards from the last Early Access checklist ${U}.`,
    },
    {
      n: 5, label: "5–6", title: "New acts, then maps", meta: "upgrades · shield later",
      intro: "Acts 5 and 6 upgrade the supports to their II and III tiers. In maps, Shock and Awe and Berserk join, and later the Squire switches to the Greentusk setup.",
      steps: [
        ["s5s1", "Before Act 5: resistances capped, life on every slot, movement speed boots."],
        ["s5z2", "Take every permanent reward you see (Spirit, resistances, passive points, life)."],
        ["s5z7", "Acts 5–6 upgrades: Bloodied Blade → <strong>Rapid Attacks II, Rage III, Charge Inhibitor</strong>. Charged Slash + <strong>Ancestral Call II</strong>. Kalguuran → <strong>Living Lightning II</strong>. Squire → <strong>Galvanising Blades II</strong>. War Banner → Prolonged Duration II, Magnified Area II."],
        ["s5z8", "Tree: <strong>For Battle</strong> and <strong>For Justice</strong> (Boosted Skills: Onslaught on kill, Intimidate on hit), sword nodes, a second jewel socket."],
        ["s5z3b", "<strong>Giant’s Blood</strong> (two-handers in one hand) when you want a <strong>shield</strong> with your two-handed sword, and only with the Strength for it: it triples weapon attribute requirements and halves the Life you get from Strength. Ziz uses Jarngreipr gloves and Strength on several slots."],
        ["s5z5b", "<strong>Fourth ascension:</strong> Block → <strong>Righteous Bastion</strong> if you use a shield (Ziz does)."],
        ["s5z9", "Maps: <strong>Shock and Awe</strong> (Prolonged Duration II, Elemental Armament III, Elemental Focus, Stoicism II), <strong>Berserk</strong> with spare Spirit, <strong>Lightning Exposure</strong> on the Standard, <strong>Pounce</strong> + Mark of Siphoning II, Voltaic Mark, Holy Descent."],
        ["s5z10", "Later in maps, the <strong>Greentusk swap</strong>: Squire gets <strong>one</strong> Greentusk in the off-hand and Lochtonial Caress gloves, and spams Engage to feed you Frenzy Charges for Eviscerate. One Greentusk only: Ziz found it makes the Squire behave much better. Bind the <strong>Direct Minions</strong> hotkey; he can get stuck on walls."],
      ],
      setups: [
        card("Everything · Acts 5–6", "upgrades", [mk("Bloodied Blade", "main"), mk("Rapid Attacks II"), mk("Rage III"), mk("Charge Inhibitor"), mk("Charged Slash", "main"), mk("Ancestral Call II")]),
        card("Glory · maps", "4 supports", [mk("Shock and Awe", "main"), mk("Prolonged Duration II"), mk("Elemental Armament III"), mk("Elemental Focus"), mk("Stoicism II")]),
        card("Ascendancy · points 7–8", "with a shield", [mk("Block", "node"), mk("Righteous Bastion", "node")]),
      ],
      note: `“Act 5&6”, “Maps” and “Greentusk” profiles of ${PLAN} ${Z}. Ziz’s current gear: Foe Bane two-handed sword, Svalinn shield, Jarngreipr gloves, a talisman on weapon set 2. Items there are what he had, not a shopping list.`,
    },
  ],
  after: [
    {
      id: "ascendancy", title: "Ascendancy: Knight (Ziz’s order), Master at Arms as the alternative",
      html: `
<div class="callout info"><p class="lead">Knight, in Ziz’s order</p><p>Esteemed Mentor (Squire) first, then the Kalguuran Standard, then Crusade of Justice, then Righteous Bastion if you use a shield. That’s the order in Ziz’s guide notes ${Z}. Each Knight notable costs 2 points (a small node + the notable) ${T}.</p></div>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Ascension</th><th>Points</th><th>Take</th><th>Why</th></tr></thead>
<tbody>
<tr class="hl-row"><td>1 · Act 2 Sekhemas (~20)</td><td>2</td><td>Companion Damage → <strong>Esteemed Mentor</strong></td><td>Grants <strong>Summon Squire</strong>: a reviving companion one level below you who takes 80% less damage, wears the sword you give him and uses the gems you socket ${T}.</td></tr>
<tr class="hl-row"><td>2 · Act 3 Trial of Chaos</td><td>2</td><td>Banner Duration → <strong>Bannerlord</strong>: Kalguuran Standard</td><td>Lightning standard on your War Banner. Ziz runs it with shock and lightning exposure supports.</td></tr>
<tr><td>3</td><td>2</td><td>Banner Area → <strong>Lead the Crusade</strong></td><td>Skills that need Glory generate 3 Glory every 2 seconds ${T}, so the banner comes back faster. Ziz picks “Crusade of Justice” ${U}.</td></tr>
<tr><td>4</td><td>2</td><td>Block → <strong>Righteous Bastion</strong></td><td>Only with a shield (Giant’s Blood lets you hold the two-hander one-handed). Ziz takes it ${Z}. Without a shield, Honourbound or Glorious Entrance are the other options ${T}.</td></tr>
</tbody></table></div>
<h3>The Squire</h3>
<ul>
  <li><strong>Campaign and early maps:</strong> any sword (his planner shows a two-handed one). In his gem: <strong>Earthrend</strong> with <strong>Galvanising Blades</strong>, <strong>Upheaval</strong> from Act 4, Rapid Attacks II in maps ${Z}.</li>
  <li><strong>Later maps, the Greentusk swap:</strong> <strong>one</strong> Greentusk in his off-hand and Lochtonial Caress gloves; his gem becomes Engage (Rapid Attacks II, Meat Shield II, Enormity) and he feeds you Frenzy Charges for Eviscerate and Slicing Winds. He has little range and can get stuck on walls or be useless on bosses he can’t reach; bind the <strong>Direct Minions</strong> hotkey ${Z}.</li>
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
<p class="note">Interactive tree: GGG’s official 1.0 tree data, with <strong>Ziz’s own allocation order</strong> copied node for node from the Leveling profile of ${PLAN} (113 tree points, Dec 13) ${Z}. The act buttons cut his order at about the points you’ll have by then (levels plus quest points); that cut-off is my estimate ${U}. Two notables near the start (Guts and Glory, Armed to the Teeth) and the small nodes before them are named as in his planner: GGG’s Dec 10 preview export still calls that cluster Projectile, so read their text in game.</p>
<h3>His order, notable by notable</h3>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Points</th><th>Notable</th><th>What it gives</th></tr></thead>
<tbody>
<tr><td>5–8</td><td>Guts and Glory, Armed to the Teeth</td><td>Attack cluster next to the start (text in game) ${U}</td></tr>
<tr class="hl-row"><td>17–19</td><td>Colossal Weapon, Overwhelm</td><td>12% attack area, +10 Strength; 25% two-handed damage, 15% stun buildup ${T}</td></tr>
<tr><td>27</td><td>Prolonged Fury</td><td>Rage is lost 25% slower (after three Rage on Hit nodes) ${T}</td></tr>
<tr><td>33</td><td>Mass Hysteria</td><td>6% attack speed for you and allies in your Presence ${T}</td></tr>
<tr><td>40</td><td>Battle Trance</td><td>+8 maximum Rage (after three +2 Rage nodes) ${T}</td></tr>
<tr><td>48</td><td>Blood Rush</td><td>6% increased Skill Speed; 6% of skill mana costs paid with life ${T}</td></tr>
<tr class="hl-row"><td>53</td><td>Singular Purpose</td><td>40% increased two-handed damage, 20% stun buildup, 5% reduced attack speed ${T}</td></tr>
<tr><td>56–58</td><td>Smash, Shockwaves</td><td>20% melee damage (40% vs heavy-stunned); 25% area after a two-handed stun ${T}</td></tr>
<tr><td>64–65</td><td>Greatsword, jewel socket</td><td>+30% critical damage bonus and +0.3 m reach with two-handers ${T}</td></tr>
<tr><td>71–74</td><td>For Battle, For Justice</td><td>Boosted Skills: Onslaught for 8 s on killing blow; 50% chance to Intimidate, 30% stronger Intimidate ${T}</td></tr>
<tr><td>82–86</td><td>Jewel socket, Spirit of Daresso, Heavy Blade, Ripping Blade</td><td>Sword skills from Ready Stance 20% chance to be Echoed; area and attack speed per recent kill ${T}</td></tr>
<tr><td>89–93</td><td>Battle Dance, Beef</td><td>35% attack damage while moving; +25 Strength ${T}</td></tr>
<tr><td>96</td><td>Giant’s Blood (keystone)</td><td>Two-handers in one hand (so a shield fits), but triples weapon attribute requirements and halves Life from Strength. <strong>Only with the gear</strong> ${T}</td></tr>
<tr><td>100–105</td><td>Bladekeeper, Throne of Blades</td><td>Rage effect per Buried Blade; 35% damage with 5+ Buried Blades in your Presence (from Earthrend) ${T}</td></tr>
<tr><td>111–113</td><td>Presence Present, Adrenaline Rush</td><td>35% attack damage with an ally in your Presence; speed after a kill ${T}</td></tr>
</tbody></table></div>
<p class="note">Changed on Dec 13: his guide takes Colossal Weapon and Overwhelm right after the first cluster, where his Dec 12 snapshot took them near the end.</p>`,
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
  <li><label><input type="checkbox" id="gz-squire"><span><strong>A sword for the Squire</strong> from the first trial on. Any sword works; Ancestrally Boosted is a bonus. Later maps: one Greentusk + Lochtonial Caress gloves for him ${Z}.</span></label></li>
  <li><label><input type="checkbox" id="gz-set2"><span><strong>Weapon set 2:</strong> a cheap talisman (Pounce) or dagger (Shroud) for moving faster ${Z}.</span></label></li>
  <li><label><input type="checkbox" id="gz-shield"><span><strong>Shield, later:</strong> with Giant’s Blood a shield fits next to the two-hander, and Righteous Bastion becomes the fourth ascension. Ziz uses Svalinn ${Z}.</span></label></li>
  <li><label><input type="checkbox" id="g-boots"><span><strong>Boots: movement speed</strong>, plus life and resistances.</span></label></li>
  <li><label><input type="checkbox" id="gz-def"><span><strong>Armour and life</strong> on body, helmet, belt; resistances everywhere. Ziz says he isn’t very tanky and would add a lot more armour on hardcore ${Z}.</span></label></li>
  <li><label><input type="checkbox" id="gz-str"><span><strong>Strength</strong> on rings, amulet and helmet once you plan Giant’s Blood: two two-handers with tripled requirements need a lot. Ziz used <strong>Jarngreipr</strong> gloves for the Strength ${Z}.</span></label></li>
  <li><label><input type="checkbox" id="g-craft"><span>Cheap upgrades: craft the Red Vale base and the Act 2 level-16 base with Orbs of Alchemy; gold-gamble sword bases at vendors.</span></label></li>
</ul>
<p class="note">Ziz’s current gear (none required): a rare two-handed sword (Foe Bane), Svalinn, Jarngreipr, Constricting Command, Rage Loop, Bramble Trap, Tempest Beads, Maelström Shell, Mind Sole. He says he’ll explain sword crafting in a separate video.</p>`,
    },
    {
      id: "defences", title: "Defences",
      html: `
<ul>
  <li><strong>Base:</strong> armour/evasion hybrid with life on every slot, elemental resistances capped at 75%.</li>
  <li><strong>Squire:</strong> he takes 80% less damage and has +30% to all elemental resistances, so he rarely dies and keeps aggro off you ${T}.</li>
  <li><strong>Banner:</strong> keep it up; Lead the Crusade makes it come back sooner.</li>
  <li><strong>Shield + Righteous Bastion</strong> later, for block ${Z}.</li>
  <li><strong>Charms:</strong> 6 charm slots in 1.0 ${O}. Fill them as you find them.</li>
  <li>If you die a lot in Acts 4–6, slow down and buy armour and life before more damage (Ziz’s own advice for hardcore).</li>
</ul>`,
    },
    {
      id: "bossing", title: "Boss tips",
      html: `
<div class="rot"><ol class="rot-steps">
  <li><span class="rot-n">1</span><div><strong>War Banner down</strong> before the fight (the Kalguuran Standard comes with it from the second ascension).</div></li>
  <li><span class="rot-n">2</span><div><strong>Infernal Cry</strong>.</div></li>
  <li><span class="rot-n">3</span><div><strong>Shock and Awe</strong> when you have it (maps; costs Glory, which Lead the Crusade keeps topped up).</div></li>
  <li><span class="rot-n">4</span><div><strong>Bloodied Blade → Charged Slash</strong>, holding Charged Slash early in the Bloodied Blade animation. Repeat.</div></li>
</ol></div>
<p class="note">From ${PLAN} ${Z}. Early on single target is the weak spot; Earthrend (yours in Act 1, the Squire’s from Act 2) is the fix. Echoing Strikes from his Dec 12 video still works as an extra (Bloodied Blade → Echoing Strikes → Charged Slash), but his guide dropped it.</p>`,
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
  <li>Zizaran, ${a("https://maxroll.gg/poe2/planner/zyr0f0jw", "Charged Slash Sword Knight Zizaran Guide (Maxroll planner)")} (Dec 13: gems per act, notes, gear and passive order read directly) and ${a("https://www.youtube.com/watch?v=huz9Z_iBP9U", "This build is even better now! - Knight Update")} (Dec 13; transcript not available when read).</li>
  <li>Zizaran, ${a("https://www.youtube.com/watch?v=zadlnBHu-8Y", "One of my SMOOTHEST Leveling Experiences! - Day 1 Knight Build Update")} (Dec 12, transcript read) and his earlier ${a("https://maxroll.gg/poe2/planner/pqfmkm08", "“Knight for video” planner")}.</li>
  <li>Zizaran, ${a("https://www.youtube.com/watch?v=u_sjIG39jGk", "My League Start Build! - Duelist KNIGHT Ascended Guide")} (Dec 11, pre-launch plan).</li>
  <li>${a("https://pathofexile2.com/community/post/683", "Official 1.0.0 patch notes")} and ${GGG} (1.0.0 preview, Dec 10) for node text and costs.</li>
  <li>Zone rewards for Acts 1–4 come from the last Early Access checklist; Acts 5–6 have no route here yet.</li>
  <li><strong>Not verified:</strong> the names and text of the first notable cluster (see Still open), the “Crusade of Justice” option name, gem levels (from gem tiers) and the act cut-offs in the tree viewer.</li>
</ul>`,
    },
  ],
};
