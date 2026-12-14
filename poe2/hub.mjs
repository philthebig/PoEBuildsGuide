// PoE 2 1.0 hub page (/poe2): the plan, shared launch info, build list, starter shortlist. Build pages live in poe2/builds/*.mjs.
const U = '<span class="tag tag-unc" title="Creator claim, second-hand report or inference, not confirmed by GGG or by live 1.0 play">UNCONFIRMED</span>';
const O = '<span class="tag tag-off" title="From the official 1.0.0 patch notes or a GGG source">OFFICIAL</span>';
const a = (href, t) => `<a href="${href}" target="_blank" rel="noopener">${t}</a>`;

export default {
  storageKey: "poe2-1-0-hub",
  // Old single-page links (/poe2#pending, /poe2#maa-nodes, ...) pointed at the sword guide.
  legacyHashTarget: "sword-knight",
  hero: {
    eyebrow: "Path of Exile 2 · Full Release 1.0 · Conquerors of Wraeclast",
    title: "PoE 2 1.0 launch plan",
    lede: "Launch plan: the <strong>sword Duelist Knight</strong>, following Zizaran’s live route (Bloodied Blade → Charged Slash, Squire, Kalguuran Standard). The <strong>Djinn summoner</strong> is the safe backup if swords don’t click by the level 30 check. Monk and Druid are left out on purpose.",
    pills: ["PoE 2 only", "Patch 1.0.0", "Softcore trade", "Launch Fri Dec 11 · 2 PM Toronto", "Updated Dec 13 2026"],
  },
  plan: [
    ["Fri–Sun", "Sword Duelist", "Level act by act with the bottom bar: Bloodied Blade → Charged Slash all the way. Knight at the first trial (~20) for the Squire. The tree shows Ziz’s own points per act."],
    ["Level 30", "Honest check", "Clear and defence feel fine? Keep going. If not, the tree refund is free: switch skills, or start the Djinn backup."],
    ["Mid-week", "Check the data", "poe.ninja class shares, day-1 hotfixes and the sword page’s Pending list. Fill in the Act 5–6 route as you go."],
  ],
  sections: [
    {
      id: "launch", title: "Launch overview",
      html: `
<dl class="props">
<dt>Launch</dt><dd><strong>Fri Dec 11 2026, 2:00 PM Toronto</strong> (11:00 AM PST, 19:00 UTC), all platforms at once ${O}</dd>
<dt>Realms down</dt><dd>Dec 10, 11:00 PM PST = <strong>Fri Dec 11, 2:00 AM Toronto</strong>, 12 hours early so existing players can download the update ${O}</dd>
<dt>Download</dt><dd>About <strong>150 GB</strong>. New players: standalone PC client downloadable from realm shutdown; other platforms only at launch; Mac link at launch ${O}</dd>
<dt>League</dt><dd><strong>Conquerors of Wraeclast</strong> (Standard, Hardcore and Solo Self-Found variants); you start it in Act 1 by freeing Varek near Clearfell. Runes of Aldur / Forbidden Rites ended Dec 7 PST ${O}</dd>
<dt>Patch</dt><dd>${a("https://pathofexile2.com/community/post/683", "Official 1.0.0 patch notes")} (Dec 7 2026) · GGG launch FAQ: ${a("https://store.steampowered.com/news/app/2694490/view/698783137904199598", "Steam news, Dec 6")}</dd>
<dt>Campaign</dt><dd>Acts 5 and 6 added, Interludes removed; Duelist and Shadow are new classes ${O}</dd>
</dl>
<p class="note">Times checked against GGG’s FAQ and several Dec 9–10 launch-time articles that agree on 11:00 AM PST. Toronto is on EST (UTC−5) in December, so 2:00 PM is right. GGG normally posts a “launches soon” note the evening before: glance at it in case of a delay.</p>
<h3>Launch-night pre-flight</h3>
<ul class="checklist" data-group="preflight">
  <li><label><input type="checkbox" id="pf-space"><span>Enough free disk space for the ~150 GB download.</span></label></li>
  <li><label><input type="checkbox" id="pf-reg"><span>Registered on pathofexile2.com (existing Early Access players have to register too, per GGG, Oct 19 2026). It also unlocks the free launch rewards.</span></label></li>
  <li><label><input type="checkbox" id="pf-dl"><span>Update/download started after realms go down (Fri Dec 11, 2 AM Toronto), so it’s ready by 2 PM.</span></label></li>
  <li><label><input type="checkbox" id="pf-filter"><span>Loot filter ready (FilterBlade) before you log in.</span></label></li>
  <li><label><input type="checkbox" id="pf-first"><span>First character: <a href="/poe2/sword-knight">sword Duelist</a> in <strong>Conquerors of Wraeclast (softcore)</strong>.</span></label></li>
</ul>`,
    },
    {
      id: "shortlist", title: "Starter shortlist after the 1.0 notes (no Monk, no Druid)",
      html: `
<p class="note">Updated Dec 10 from the 1.0.0 notes and creator guides published after them. Ratings are a judgement call, not official. “Campaign” = how safely it gets through Acts 1–6 with little gear; “Endgame” = how far it scales. Nobody has played 1.0 live yet.</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>#</th><th>Build</th><th>Campaign</th><th>Endgame</th><th>What 1.0 did</th><th>Confidence</th></tr></thead>
<tbody>
<tr class="hl-row"><td>1</td><td><strong><a href="/poe2/djinn-disciple">Djinn Disciple of Varashta</a></strong> (Sorceress) — backup</td><td>5</td><td>3.5</td><td>Campaign untouched; Archon of Undeath and Muster now Undead-only, so the endgame lost its biggest multipliers ${O}. Creators: “nerfed, but still strong”, “very tanky”.</td><td>High (campaign), medium (endgame)</td></tr>
<tr><td>2</td><td>Lightning Arrow Deadeye (Ranger)</td><td>4</td><td>4</td><td>Lightning Arrow attack speed raised to 100% of base; Fubgun’s 1.0 leveling guide (Dec 7) is the consensus Ranger pick. Squishy early. ${U}</td><td>Medium-high</td></tr>
<tr><td>3</td><td>Shield Wall Warbringer (Warrior)</td><td>4.5</td><td>3</td><td>Every Warbringer change is a buff: Shield Wall attack time 1 s (was 1.25 s), more damage to Totems, block passives 8% (was 6%). ${U}</td><td>Medium-high</td></tr>
<tr class="hl-row"><td>4</td><td><strong><a href="/poe2/sword-knight">Sword Duelist</a></strong> (Knight, Zizaran’s route) — launch pick</td><td>4?</td><td>4?</td><td>Zizaran reached maps on it from launch (Dec 12): Charged Slash with lightning supports one-shots most campaign bosses. Not very tanky.</td><td>Medium-high (proven live)</td></tr>
<tr><td>5</td><td>Galvanic Rounds crossbow (Mercenary)</td><td>4</td><td>3.5</td><td>Galvanic Rounds damage greatly increased, with chaining beams; the guide is built to work with bad gear. Mercenary was reworked, so check the tree. ${U}</td><td>Medium</td></tr>
<tr><td>6</td><td>Essence Drain / Contagion Lich (Witch)</td><td>4</td><td>3</td><td>Contagion now spreads each poison to one enemy and has 20% more area (was 50%) ${O}; Essence Drain scales better late.</td><td>Medium</td></tr>
<tr><td>7</td><td>Infiltrator / Assassin (Shadow)</td><td>?</td><td>?</td><td>New class, zero live data; Eclipse Assassin is described as powerful but complex.</td><td>Low</td></tr>
</tbody></table></div>
<h3>Avoid / nerfed</h3>
<ul>
  <li><strong>Twister</strong> (Gemling Legionnaire, Amazon): base damage cut to 65–171% (was 80–232%), and Twisters hit the same target only once per second.</li>
  <li><strong>Ice Shot Deadeye</strong>: Ice Shot now fires a fixed 7 shards that can’t be modified, and the tree lost almost all crit chance. Still fast, no longer the top pick. ${U}</li>
  <li><strong>Spark</strong> and <strong>Cast on Crit</strong> setups: Spark hits a target once per second at most ${O}; Cast on Crit lost a hidden multiplier ${U}.</li>
  <li><strong>Crit-stack builds</strong> in general: almost no crit chance left on the tree; jewels can no longer roll crit chance.</li>
  <li><strong>Gas Grenade Pathfinder</strong>: reported “appears dead” (Dreamcore, Mobalytics Dec 8); clouds capped one per monster; Persistent Ground III removed.</li>
  <li><strong>Witchhunter Sorcery Ward</strong>: cap 5,000 (was 32,000).</li>
  <li><strong>Minion builds that relied on Muster / Archon of Undeath</strong> with non-Undead minions (this includes old Djinn endgame setups).</li>
  <li>Setups needing Poison I–III, Bleed I–IV, Persistent Ground III or Upwelling I/II (can no longer be obtained).</li>
  <li>Monk and Druid builds are excluded on purpose (Grim Pillars Oracle and Whirling Assault were also nerfed).</li>
</ul>
<p class="note">Sources: ${a("https://www.getrekt.com/news/poe2-1-0-league-starter-builds-every-class/", "GetRekt per-class 1.0 starters")}, ${a("https://www.geekyinc.com/path-of-exile-2-best-league-starter-builds-1-0/", "geekyinc (after the notes)")}, ${a("https://www.gamsgo.com/blog/poe2-tier-list", "GamsGo tier list with Forbidden Rites ladder shares")}, ${a("https://poexile.com/news/what-1-0-changes/classes/", "poexile class diff")}, and the Dec 8 starter survey in the knowledge base. Reddit could not be reached. Re-check against poe.ninja about a week into the league.</p>`,
    },
  ],
};
