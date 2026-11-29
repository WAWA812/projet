"""Certificat de formation Expressions Digitales / CEFICI Formation (A4 paysage).
Usage : python3 certificat.py <sortie.html> [--vierge] [--champs] nom formation date numero"""
import sys, math, html as H
args = [a for a in sys.argv[1:] if not a.startswith("--")]
VIERGE = "--vierge" in sys.argv        # lignes pointillées pour remplir à la main
CHAMPS = "--champs" in sys.argv        # zones vides : des champs PDF seront ajoutés par-dessus
out = args[0]
nom, formation, date, numero = (args[1:5] + ["", "", "", ""])[:4]
A = "../assets/"
NOIR, OR, VERT, OR2 = "#121216", "#F77F00", "#009E60", "#B8862B"

def guilloche():
    """Motif de sécurité discret : deux familles de lignes ondulées entrecroisées."""
    p = []
    for fam, (amp, per, ph, col) in enumerate([(2.2, 9.0, 0.35, "#C9A45C"), (2.2, 9.0, -0.35, "#9DBFAE")]):
        for k in range(0, 54):
            y0 = 4 + k * 3.9
            pts = " ".join(f"{x:.1f},{y0 + amp*math.sin(x/per + k*ph + fam*1.6):.2f}" for x in range(0, 298, 3))
            p.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width=".13" opacity=".45"/>')
    return f'<svg class="bgsvg" viewBox="0 0 297 210" preserveAspectRatio="none">{"".join(p)}</svg>'

def sceau():
    txt = "EXPRESSIONS DIGITALES • CERTIFICAT DE FORMATION • "
    rays = "".join(f'<path d="M50 50 L{50+48*math.cos(math.radians(a)):.2f} {50+48*math.sin(math.radians(a)):.2f} L{50+48*math.cos(math.radians(a+5)):.2f} {50+48*math.sin(math.radians(a+5)):.2f} Z" fill="{OR2}"/>' for a in range(0, 360, 10))
    return f'''<svg viewBox="0 0 100 100" class="sceau"><defs><path id="c" d="M50 50 m-33 0 a33 33 0 1 1 66 0 a33 33 0 1 1 -66 0"/></defs>
{rays}<circle cx="50" cy="50" r="44" fill="#D9A93F"/><circle cx="50" cy="50" r="41" fill="none" stroke="#fff" stroke-width=".8"/>
<circle cx="50" cy="50" r="25" fill="{NOIR}"/><circle cx="50" cy="50" r="23" fill="none" stroke="#D9A93F" stroke-width=".6"/>
<text font-family="Inter" font-size="6.1" font-weight="700" fill="#fff" letter-spacing=".6"><textPath href="#c">{txt}{txt[:12]}</textPath></text>
<g transform="translate(37.5 39) scale(.072)"><image href="{A}icone_ed.png" width="325" height="320"/></g>
<text x="50" y="67.5" text-anchor="middle" font-family="Inter" font-size="4.2" font-weight="800" fill="#fff" letter-spacing=".4">QUALITÉ</text></svg>'''

def champ(val, cls, w):
    if CHAMPS: return f'<span class="{cls} vide" style="width:{w}mm"></span>'
    if VIERGE or not val: return f'<span class="{cls} ligne" style="width:{w}mm"></span>'
    return f'<span class="{cls}">{H.escape(val)}</span>'

page = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Certificat – Expressions Digitales</title><style>
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:297mm;height:210mm;overflow:hidden}}
body{{position:relative;background:#FFFDF8;font-family:Inter,Arial,sans-serif;color:#22222a;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.bgsvg{{position:absolute;inset:0;width:297mm;height:210mm}}
.wm{{position:absolute;left:118mm;top:70mm;width:62mm;opacity:.05}}
.f1{{position:absolute;inset:7mm;border:2.2mm solid {NOIR}}}
.f2{{position:absolute;inset:10.6mm;border:.5mm solid {OR2}}}
.f3{{position:absolute;inset:11.8mm;border:.2mm solid {OR2}}}
.coin{{position:absolute;width:30mm;height:30mm;overflow:hidden}}
.coin i{{position:absolute;width:4.2mm;height:60mm;transform:rotate(45deg);transform-origin:top left}}
.tl{{left:9.2mm;top:9.2mm}}.br{{right:9.2mm;bottom:9.2mm;transform:rotate(180deg)}}
.coin i:nth-child(1){{left:12mm;top:-6mm;background:{OR}}}.coin i:nth-child(2){{left:18mm;top:-6mm;background:#fff;box-shadow:0 0 0 .15mm #ddd}}.coin i:nth-child(3){{left:24mm;top:-6mm;background:{VERT}}}
.hd{{position:absolute;left:22mm;right:22mm;top:17mm;height:27mm;display:flex;align-items:center;justify-content:space-between}}
.rep{{width:78mm;font-size:7.4pt;line-height:1.35;color:#333}}
.flag{{display:flex;width:13mm;height:3mm;margin-bottom:1.3mm}}.flag b{{flex:1}}
.rep strong{{font-size:8.2pt;letter-spacing:.4px;color:{NOIR}}}.rep em{{font-style:italic}}
.fdfp{{display:flex;align-items:center;gap:2mm;margin-top:1.4mm}}.fdfp img{{height:6.2mm;mix-blend-mode:multiply}}.fdfp span{{font-size:6pt;color:#555;white-space:nowrap}}
.ed{{height:21mm}}.cef{{height:21mm;width:78mm;text-align:right}}.cef img{{height:21mm;mix-blend-mode:multiply}}
.titre{{position:absolute;left:0;right:0;top:47mm;text-align:center}}
.titre h1{{font-family:Caladea,"Liberation Serif",serif;font-size:44pt;letter-spacing:7mm;margin-right:-7mm;color:{NOIR};line-height:1}}
.titre p{{font-size:10.5pt;letter-spacing:2.2mm;color:{OR};font-weight:700;margin-top:2mm}}
.orn{{display:flex;align-items:center;justify-content:center;gap:3mm;margin-top:2.2mm}}.orn i{{width:28mm;height:.35mm;background:{OR2}}}.orn b{{width:2.2mm;height:2.2mm;transform:rotate(45deg);background:{VERT}}}
.txt{{position:absolute;left:30mm;right:30mm;text-align:center;font-size:11pt;line-height:1.55;color:#333}}
.t1{{top:80mm}}.t2{{top:106.5mm}}.t3{{top:131mm;font-size:10pt;color:#555;font-style:italic}}
.nomz{{position:absolute;left:40mm;right:40mm;top:89mm;height:15mm;display:flex;align-items:flex-end;justify-content:center;border-bottom:.3mm solid {OR2}}}
.nom{{font-family:Caladea,serif;font-weight:700;font-style:italic;font-size:30pt;color:{NOIR};line-height:1}}
.formz{{position:absolute;left:40mm;right:40mm;top:115mm;height:13mm;display:flex;align-items:center;justify-content:center}}
.form{{font-size:19pt;font-weight:800;color:{OR};letter-spacing:.8mm;text-transform:uppercase}}
.ligne{{display:inline-block;border-bottom:.35mm dotted #888;height:9mm}}.vide{{display:inline-block;height:9mm}}.nom.vide{{height:13mm}}
.datez{{position:absolute;left:0;right:0;top:140mm;text-align:center;font-size:10.5pt;color:#333}}
.date{{font-weight:700}}.datez .ligne,.datez .vide{{height:5mm;vertical-align:-1mm}}
.sig{{position:absolute;top:150mm;width:78mm;text-align:center}}
.sig.g{{left:30mm}}.sig.d{{right:30mm}}
.sig small{{display:block;font-size:7.5pt;letter-spacing:1.6px;color:{OR};font-weight:700;text-transform:uppercase}}
.sig b{{display:block;font-size:10.5pt;color:{NOIR};margin-top:.8mm}}
.sig span{{display:block;font-size:8.3pt;color:#555}}
.sig i{{display:block;margin:15mm auto 0;width:62mm;border-top:.3mm solid #999;font-style:normal;font-size:7pt;color:#888;padding-top:1mm}}
.sceau{{position:absolute;left:131mm;top:148mm;width:35mm;height:35mm;filter:drop-shadow(0 .6mm .8mm rgba(0,0,0,.25))}}
.ft{{position:absolute;left:0;right:0;bottom:15.5mm;text-align:center;font-family:Caladea,serif;font-style:italic;font-size:11pt;color:{NOIR}}}
.num{{position:absolute;left:22mm;bottom:15.8mm;font-size:7.5pt;color:#666}}.num .ligne,.num .vide{{height:4mm;vertical-align:-1mm}}.num b{{color:#333}}
.ref{{position:absolute;right:44mm;bottom:15.8mm;font-size:7.5pt;color:#666}}
</style></head><body>
{guilloche()}<img class="wm" src="{A}icone_ed.png">
<div class="f1"></div><div class="f2"></div><div class="f3"></div>
<div class="coin tl"><i></i><i></i><i></i></div><div class="coin br"><i></i><i></i><i></i></div>
<div class="hd">
 <div class="rep"><div class="flag"><b style="background:{OR}"></b><b style="background:#fff;box-shadow:inset 0 0 0 .1mm #ccc"></b><b style="background:{VERT}"></b></div>
  <strong>RÉPUBLIQUE DE CÔTE D'IVOIRE</strong><br><em>Union – Discipline – Travail</em>
  <div class="fdfp"><img src="{A}logo_fdfp.png"><span>N° FDFP/SG-D2EQPC/N°012-2025/NKP/AD/AL/ed</span></div></div>
 <img class="ed" src="{A}logo_ed.png">
 <div class="cef"><img src="{A}logo_cefici.png"></div>
</div>
<div class="titre"><h1>CERTIFICAT</h1><p>DE FORMATION</p><div class="orn"><i></i><b></b><i></i></div></div>
<div class="txt t1">Nous soussignés, <b>M. WAWA Rodolphe</b>, formateur, agissant pour le compte de <b>CEFICI Formation</b> et d'<b>Expressions Digitales</b>, certifions que</div>
<div class="nomz">{champ(nom, "nom", 190)}</div>
<div class="txt t2">a suivi avec assiduité et réussite la formation pratique en</div>
<div class="formz">{champ(formation, "form", 190)}</div>
<div class="txt t3">Le présent certificat lui est délivré pour servir et valoir ce que de droit.</div>
<div class="datez">Fait à Abidjan, le {champ(date, "date", 45)}</div>
<div class="sig g"><small>Le formateur</small><b>WAWA Rodolphe</b><span>Expressions Digitales</span><i>Signature</i></div>
{sceau()}
<div class="sig d"><small>La Direction</small><b>CEFICI Formation</b><span>&nbsp;</span><i>Signature et cachet</i></div>
<div class="num">Certificat n° {champ(numero, "numv", 32) if (VIERGE or CHAMPS or not numero) else "<b>"+H.escape(numero)+"</b>"}</div>
<div class="ft">« La bonne qualité de nos formations fera toujours la différence. »</div>
<div class="ref">www.expressionsdigitales.com</div>
</body></html>"""
open(out, "w").write(page)
