"""Construit la planche de présentation HTML des 5 logos (une page de synthèse + une page par logo)."""
import os
from generer_logos import LOGOS
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(D, "..", "svg")
def img(n, h): return f'<img src="../svg/{n}.svg" style="height:{h}mm">'
pages = []
rows = "".join(f'<tr><td class="n">{i+1}</td><td class="l">{img(n+"_couleur",17)}</td><td class="d">{img(n+"_negatif",17)}</td><td class="t"><b>{titre}</b><br>{desc}</td></tr>'
               for i, (n, _, _, titre, desc) in enumerate(LOGOS))
pages.append(f'<section><h1>5 propositions de logo – Expressions Digitales</h1><p class="s">Chaque logo existe en couleur (fond clair), en négatif (fond sombre) et en icône seule. Fichiers SVG (vectoriels, agrandissables à l\'infini) et PNG transparents.</p><table>{rows}</table></section>')
for i, (n, _, _, titre, desc) in enumerate(LOGOS):
    pages.append(f'''<section><h1><span>{i+1}</span>{titre}</h1><p class="s">{desc}</p>
<div class="big light">{img(n+"_couleur",42)}</div><div class="big dark">{img(n+"_negatif",42)}</div>
<div class="row"><div class="cell light">{img(n+"_icone",30)}<small>Icône</small></div>
<div class="cell light">{img(n+"_icone",12)}{img(n+"_icone",7)}{img(n+"_icone",4)}<small>Petites tailles (réseaux sociaux, favicon)</small></div>
<div class="cell card"><div class="bc">{img(n+"_couleur",11)}<p><b>Wawa Rodolphe</b><br>Fondateur &amp; Directeur Général<br>+225 01 71 34 13 89 · info@expressionsdigitales.com</p></div><small>Exemple carte de visite</small></div></div></section>''')
html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Logos Expressions Digitales</title><style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,Arial,sans-serif;color:#1d2733}}
section{{width:210mm;height:297mm;padding:16mm 15mm;page-break-after:always;position:relative}}
h1{{font-size:18pt;color:#1F3A5F;margin-bottom:2mm}}h1 span{{display:inline-block;background:#E8792B;color:#fff;border-radius:50%;width:9mm;height:9mm;text-align:center;line-height:9mm;font-size:12pt;margin-right:3mm;vertical-align:2px}}
.s{{font-size:9.5pt;color:#555;margin-bottom:7mm;line-height:1.5}}
table{{width:100%;border-collapse:collapse}}td{{padding:4mm 3mm;border-bottom:1px solid #E3E8EF;vertical-align:middle}}
td.n{{font-weight:800;color:#E8792B;font-size:14pt;width:8mm}}td.l{{background:#fff;width:60mm}}td.d{{background:#14213D;width:60mm}}td.t{{font-size:8.5pt;line-height:1.4;color:#444}}td.t b{{color:#1F3A5F;font-size:10pt}}
td img{{max-width:54mm;height:auto!important;max-height:17mm;object-fit:contain}}
.big{{height:72mm;display:flex;align-items:center;justify-content:center;border-radius:4mm;margin-bottom:5mm}}.big img{{max-width:160mm}}
.light{{background:#F4F6F9}}.dark{{background:#14213D}}
.row{{display:grid;grid-template-columns:1fr 1.2fr 1.6fr;gap:4mm}}
.cell{{height:62mm;border-radius:4mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3mm;position:relative}}
.cell small{{position:absolute;bottom:3mm;font-size:7.5pt;color:#666}}
.cell.card{{background:#E9EDF2}}.bc{{background:#fff;width:85mm;height:52mm;border-radius:2mm;box-shadow:0 1mm 3mm rgba(0,0,0,.15);padding:6mm;display:flex;flex-direction:column;justify-content:space-between;transform:scale(.62)}}
.bc img{{align-self:flex-start;max-width:73mm}}.bc p{{font-size:8pt;line-height:1.5;color:#333}}
</style></head><body>{"".join(pages)}</body></html>'''
open(os.path.join(D, "planche_logos.html"), "w").write(html); print("ok")
