# 12 Nov 2026: Earthshatter becomes the main build, Penance the backup; adds "Why this guide" comparison.
# Patches the generator sources (es_data.py, pb_data.py) in place, then run: python3 es_data.py
# NOTE: pb_data.py is a stale generator (writes to ../../poe-guide-330-site and still has the Heist text that was removed by
# hand from builds/penance-brand-elementalist.json). The PB JSON is edited directly by patch4_pb_json.py.
import re
def patch(path, pairs):
    p=open(path,encoding='utf8').read()
    for old,new in pairs:
        if new in p and old not in p: continue   # idempotent
        assert old in p, (path, old[:80])
        p=p.replace(old,new,1)
    open(path,'w',encoding='utf8').write(p)

ES=[
('"status":"Backup 3.30",\n "statusNote":"Melee backup to Penance Brand (requested 11 Nov 2026). 3.30 audit: green, about 85%. The author expects an investment ceiling.",\n "featured":False,"order":2,',
 '"status":"Main 3.30",\n "statusNote":"Phil’s main since 12 Nov 2026: most of his playtime is launch night and the next few days, so a smooth, tanky first night beats an Uber ceiling. Penance Brand is the alternative. 3.30 audit: green, about 85%. The author expects an investment ceiling.",\n "featured":True,"order":1,'),
('League start reference · Backup build','League start reference · Main build'),
('"lede":"A personal backup guide for GreySky: softcore, limited playtime, in case you want melee or Penance Brand doesn’t work out. Build data comes from',
 '"lede":"A personal guide for GreySky: softcore, limited playtime, most of the playing on launch night and the days right after. You chose this on 12 November 2026 for a smooth first night; Penance Brand is the alternative if you later want a higher Uber ceiling. Build data comes from'),
('<p>This is the melee backup to the Penance Brand page, for league start','<p>This is your main-build page, for league start'),
("You asked for a full page in case Penance Brand isn’t good enough, or you want melee. This is that page. It’s the <strong>backup</strong>, not the main pick.</p>",
 "On 12 November 2026 you made this your <strong>main build</strong>: you’ll play mostly on launch night and the days right after (and much less once GTA is out), so a smooth, tanky first night and weekend matters more than an Uber ceiling. Penance Brand Elementalist is now the backup. The comparison with the best guide alternatives is in the next section.</p>"),
('"Earthshatter Berserker (backup)","Penance Brand Elementalist (main)"','"Earthshatter Berserker (main)","Penance Brand Elementalist (backup)"'),
('<h3>When to pick this instead</h3>\n<ul>\n<li>You decide you want melee, or you dislike spell-and-brand play.</li>\n<li>Penance Brand goes red on launch day (a Fate, a changed Fate pool, or a missed nerf).</li>\n<li>You want the tankier documented league-start-to-Ubers build and accept a lower damage ceiling. Marauder can later ascendancy-swap (see respec path).</li>\n</ul>',
 '<h3>When to switch to Penance Brand instead</h3>\n<ul>\n<li>You keep playing past the first weeks and want a higher Uber ceiling: Penance documents a Headhunter and DoT-cap path on the same character.</li>\n<li>Earthshatter goes red on launch day (a Fate, a changed Fate pool, or a missed nerf).</li>\n<li>You find melee warcry-juggling tiring and prefer a caster. The tankier Marauder can later ascendancy-swap (see respec path).</li>\n</ul>'),
('<li><strong>The ceiling:</strong> the main reason this is the backup.</li>','<li><strong>The ceiling:</strong> the reason Penance Brand is kept as the alternative.</li>'),
('"before":[start,why,audit,changes,stages],','"before":[start,why,gchoice,audit,changes,stages],'),
('(no 3.30.0a hotfix seen as of the morning of 11 November 2026, America/Toronto). If the author posts a 3.30 version, use it over this page.',
 '(no 3.30.0a hotfix seen as of about 8 a.m. on 12 November 2026, America/Toronto; the official patch-notes forum list still ends at 3.30.0). If the author posts a 3.30 version, use it over this page.'),
('<p>Socket colours: red = strength,',
 '<p><span class="tag-330">3.30</span> <strong>3.30-dated cross-check (not used to rewrite the plan below).</strong> bananananna’s Sunder Berserker leveling sheet (last updated 10 November 2026; the author writes “PATCHNOTES look good!”) has a PoB with a gem set after each boss from Hillock through Malachai: <a href="https://pobb.in/3w71EwxJJwbR" target="_blank" rel="noopener">pobb.in/3w71EwxJJwbR</a>, sheet at <a href="https://docs.google.com/spreadsheets/d/1ClUgptA1BTg-yvMnYq9yhm3afzxq7I348JeOFuFilcE/" target="_blank" rel="noopener">Google Sheets</a>. It also says Ground Slam to 12, then Sunder, and mules Momentum from a Ranger, the same as this page. It keeps Sunder as the endgame skill instead of Earthshatter, so use it for leveling only. Dale and Dale’s “The BEST Leaguestarter of ALL TIME! (3.30)” video has a level-40 Berserker PoB with Sunder and Earthshatter gem sets: <a href="https://maxroll.gg/poe/pob/lx126g0g" target="_blank" rel="noopener">maxroll.gg/poe/pob/lx126g0g</a>. I read the PoB listing, not the video.</p>\n<p>Socket colours: red = strength,'),
]
patch('es_data.py',ES)

# --- new section source, inserted before fast_extra_list/data
p=open('es_data.py',encoding='utf8').read()
if 'gchoice' not in p.split('fast_extra_list=fast_extra')[0]:
    k=p.index('fast_extra_list=fast_extra')
    p=p[:k]+"from es_gchoice import make as _mk_gchoice\ngchoice=_mk_gchoice(GUIDE,IMX,IMXPOB,AOEAH)\n\n"+p[k:]
open('es_data.py','w',encoding='utf8').write(p)

PB=[
('"status":"Main 3.30","statusNote":"Phil’s pick for Covens of Umbra (approved 11 Nov 2026). 3.30 audit: green, about 85%."',
 '"status":"Backup 3.30","statusNote":"Phil’s main since 12 Nov 2026 is Earthshatter Berserker. This is the alternative if he wants a higher Uber ceiling later. 3.30 audit: green, about 85%."'),
('"featured":True,"order":1,','"featured":False,"order":2,'),
('League start reference · Main build','League start reference · Backup build'),
('"lede":"A personal guide for GreySky: softcore, limited playtime, one character that should go all the way to Ubers.',
 '"lede":"The backup guide for GreySky (your main since 12 November 2026 is Earthshatter Berserker): softcore, limited playtime, one character that should go all the way to Ubers, with a higher Uber ceiling than Earthshatter.'),
('<p>The backup if this goes red on launch day is Earthshatter Berserker. It was also untouched by the notes and was the tankiest documented league-start-to-Ubers option in the audit.</p>',
 '<p>Your main is now Earthshatter Berserker (chosen 12 November 2026 for a smoother first night, since most of your playtime is launch night and the days after). This page is the alternative: switch if you keep playing and want the higher Uber ceiling, or if Earthshatter goes red on launch day.</p>'),
]
patch('pb_data.py',PB)
print('patched')
