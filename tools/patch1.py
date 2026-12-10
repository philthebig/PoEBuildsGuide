p=open('es_data.py',encoding='utf8').read()
def rep(old,new,cnt=1):
    global p
    assert old in p, old[:90]
    p=p.replace(old,new,cnt)
rep('<a href="https://imexile.com" rel="noopener" target="_blank" style="display:none"></a>','')
rep('''ImExile’s PoB with leveling tabs (1–20, Normal Lab, Cruel Lab, Maps…): {a(IMXPOB)}.</p>''','''The same post also links the PoB on {a("https://maxroll.gg/poe/pob/ycfcql0i","Maxroll")} and {a("https://pob.codes/b/teCPY7qKHCe","pob.codes")}. ImExile’s PoB with leveling tabs (1–20, Normal Lab, Cruel Lab, Maps…): {a(IMXPOB)}.</p>''')
rep("<strong>Week 3 – Lv 100 MinMax</strong>, and <strong>God Tier</strong>.","<strong>Week 3 – Level 100 MinMax</strong>, and <strong>God Tier</strong>. (The post itself describes four snapshots plus the God Tier variant added 31 August.)")
i=p.index('{rq("My take on a classic build'); j=p.index('<h3>Numbers: the guide text')
new_why='''{rq("My take on a classic build: Earthshatter Berserker from league start all the way through Ubers, level 100, and min/max.")}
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
'''
p=p[:i]+new_why+p[j:]
rep('["Guide text ("+T329+")","123M conservative (2 of 8 spikes); 339M max (8 spikes); 370M+ with Perforate of Duality for single target","64K, no guard skill","4k+ recovery per second (life/ES regen + leech)"]','["Guide text ("+T329+")","123M conservative (only 2 of 8 spike explosions hit); 339M maximum (8 spikes); “370mill+ dps for single target” with Perforate of Duality and Concentrated Effect","64K, no guard skill","“4k+ recovery per second between Life/ES regen and Leech”"]')
rep('Life 4,028, ES 646, Armour 68,481, 90/90/90 resists, 77% chaos, 3.47 attacks/s','Life 4,028, ES 646, Armour 68,481, 90% resists (stored), 3.47 attacks per second')
rep("These don’t reconcile. The post’s numbers likely assume warcry-spike config that the stored PoB stats don’t include, but that’s my guess. Don’t plan around either as a measured Uber DPS.","These don’t reconcile and I can’t tell why from the files (the spike and config settings may differ from what was saved). Don’t plan around either as a measured Uber DPS.")
rep('"Caster; ignite and brands"','"Caster; ignite, auto-explode clear, brand for bosses"')
rep('"Block and Mind over Matter (see that page)"','"Armour, block and Mind over Matter (that page: 78% block, 899K simulated EHP in the DoT-cap PoB)"')
rep('"Budget mapper on Day 1"','"Budget mapper on Day 1, per that page"')
rep('"Headhunter then DoT cap (36M card)"','"Headhunter, then the DoT cap (the guide’s card shows 36M)"')
rep('"Green, ~85%; golem nerf −1.5–2.3% DPS"','"Green, ~85%; only the golem-aura nerfs touch it"')
rep('"Fates pool; Heist farm"','"Fates pool; Headhunter, cluster and Grace of the Goddess prices"')
rep('"No boss-kill claims in the guide"','"No boss-kill claims on that page"')
rep('"Uber Sirus and Uber Uber Elder farmed; Eater nasty (guide)"','"Uber Sirus and Uber Uber Elder farmed; Eater nasty (guide). Counter-evidence: alkaizer 3.28 “outscaled”"')
i=p.index('<h3>Popularity'); j=p.index('<h3>Risks</h3>')
p=p[:i]+'''<h3>Popularity (poe.ninja, previous league)</h3>
<p>{T329} From the poe.ninja Allflame snapshot 1728-20261110-00435 (3.29, softcore trade; Earthshatter main skill, Berserker): <strong>483</strong> characters in the late snapshot and <strong>1,102</strong> in the one labelled week 1. Of the 483: 92 (19%) wore Mageblood, 110 (23%) wore Echoes of Creation and 68 (14%) wore Ashes of the Stars. poe.ninja only lists the main skill, so this is a popularity proxy and not an Uber-kill count.</p>
'''+p[j:]
rep("ImExile’s PoB notes say not to use it until you have the full setup. See Gear.","ImExile’s PoB notes and Maxroll both warn about it. See Gear.")
rep('(The notes’','(The notes’') if False else None
rep('Tattoo of the Tukohama Warcaller","Not named. <strong>Amethyst','Tattoo of the Tukohama Warcaller","Not named. <strong>Amethyst') if False else None
rep('Runegraft of Treachery, Tattoo of the Tukohama Warcaller","Not named.','Runegraft of Treachery, Tattoo of the Tukohama Warcaller","Not named (the notes’ “Runegraft of Suffering” line is a different runegraft).')
rep('"Karui Chopper, Vaal Axe, Royal Plate, Leviathan gloves/boots, Royal Burgonet, Onyx Amulet, Heavy Belt, Stygian Vise, Cedar Tower Shield"','"Karui Chopper, Vaal Axe, Lordly Plate, Royal Plate, Steelscale Gauntlets, Leviathan gloves and boots, Hydrascale Boots, Lacquered Helmet, Royal Burgonet, Onyx and Turquoise amulets, Heavy Belt, Rustic Sash, Stygian Vise, Two-Stone and Amethyst rings, Cedar Tower Shield"')
rep("Not named except Stygian Vise, which is now Item-Tier-gated (quoted below). Item Tier also changes base and link chances for weapons and armour.","Not named except Stygian Vise and Amethyst Ring (quoted below). Item Tier also changes base, quality and link chances for weapons and armour.")
rep("Notes and gems post last read about 8:29 PM America/Toronto on 10 November 2026; nothing new at the forum on 11 November (no 3.30.0a hotfix seen).","Notes and gems post read on 10–11 November 2026. No 3.30.0a hotfix had been posted when I last checked (morning of 11 November, America/Toronto).")
rep('"Gems post: Golems grant <strong>24% increased Damage</strong> (old 29%) and 15% increased Area of Effect (old 20%) at the level the post lists. Dropped from Week 1 on, so negligible."','"Notes: “Golems now grant 15% increased Area of Effect (previously 20%), and Golems now grant 15-24% increased Damage at gem levels 1-20 (previously 20-29%).” Only the Day-1 set has it, so negligible."')
rep("Maxroll’s Earthshatter guide and ImExile both swap to Earthshatter only after Act 10, so you stay on Sunder for the whole campaign.","Maxroll’s Earthshatter guide swaps to Earthshatter on killing Kitava in Act 10, so you stay on Sunder for the whole campaign. The Reddit guide doesn’t state a swap point.")
open('es_data.py','w',encoding='utf8').write(p)
print('patched')
