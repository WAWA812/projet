"""Génère les 4 modèles de plaquettes Expressions Digitales en HTML (A4 et A5)."""
import os
OUT = os.path.dirname(os.path.abspath(__file__))

ICON = {
 "tool": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
 "code": '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/>',
 "wifi": '<path d="M5 12.55a11 11 0 0 1 14.08 0"/><path d="M1.42 9a16 16 0 0 1 21.16 0"/><path d="M8.53 16.11a6 6 0 0 1 6.95 0"/><line x1="12" y1="20" x2="12.01" y2="20"/>',
 "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
 "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><line x1="9" y1="1" x2="9" y2="4"/><line x1="15" y1="1" x2="15" y2="4"/><line x1="9" y1="20" x2="9" y2="23"/><line x1="15" y1="20" x2="15" y2="23"/><line x1="20" y1="9" x2="23" y2="9"/><line x1="20" y1="14" x2="23" y2="14"/><line x1="1" y1="9" x2="4" y2="9"/><line x1="1" y1="14" x2="4" y2="14"/>',
}
def svg(name, color, size):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="{color}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>')

SERVICES = [
 ("tool", "Maintenance préventive & corrective", "Entretien régulier et dépannage de vos ordinateurs (PC et Mac), serveurs et imprimantes. Contrats mensuels ou interventions ponctuelles.", "Entretien et dépannage PC, Mac, serveurs"),
 ("code", "Sites web & applications", "Sites vitrines, boutiques en ligne, applications de gestion sur mesure (stocks, inscriptions, facturation, rendez-vous).", "Sites vitrines, e-commerce, applis de gestion"),
 ("shield", "Sécurité informatique", "Audit de vos postes, accès et messageries, sauvegardes automatiques, protection contre les virus et rançongiciels.", "Audit, sauvegardes, antivirus"),
 ("wifi", "Réseaux & Wi-Fi", "Étude, câblage, installation et sécurisation de votre réseau d'entreprise et de votre Wi-Fi clients.", "Câblage, installation, Wi-Fi sécurisé"),
 ("book", "Formation", "Formation de vos équipes aux outils bureautiques et numériques, et aux bons réflexes de cybersécurité.", "Bureautique, numérique, cybersécurité"),
 ("cpu", "Intégration de l'IA", "Mise en place d'outils d'intelligence artificielle pour gagner du temps au quotidien.", "Outils d'IA pour gagner du temps"),
]
ATOUTS = [("Proximité", "Basés à Abidjan, nous intervenons dans toute la Côte d'Ivoire", "Basés à Abidjan"),
          ("Réactivité", "Intervention rapide sur site ou à distance", "Intervention rapide"),
          ("Sur mesure", "Des solutions adaptées à votre taille et à votre budget", "Adapté à votre budget"),
          ("Sans engagement", "Diagnostic et devis gratuits", "Devis gratuit")]
CIBLES = "Cliniques et cabinets médicaux · Écoles et centres de formation · Cabinets d'avocats, comptables et notaires · Hôtels et restaurants · PME de commerce et de services · ONG et associations · Immobilier et BTP"
CIBLES_C = "Santé · Écoles · Cabinets · Hôtels · PME · ONG · Immobilier"
NOM, FONCTION = "Wawa Rodolphe", "Fondateur & Directeur Général"
TEL1, TEL2 = "+225 01 71 34 13 89", "+225 07 14 10 77 70"
MAIL, WEB1, WEB2 = "info@expressionsdigitales.com", "www.expressionsdigitales.com", "www.wawarodolphe.com"

def page(title, w, h, css, body):
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{title}</title><style>
@page{{size:{w}mm {h}mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{w}mm;height:{h}mm;overflow:hidden}}body{{position:relative;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
{css}</style></head><body>{body}</body></html>"""

# Facteurs : m = espacements (mm), f = polices (pt)
SIZES = {"A4": (210, 297, 1.0, 1.0, False), "A5": (148, 210, 0.705, 0.80, True)}

# ---------------- Modèle 1 : Classique ----------------
def m1(size):
    w, h, m, f, c = SIZES[size]
    css = f"""
body{{font-family:Arial,Helvetica,sans-serif;color:#1d2733;background:#fff}}
.top{{background:#1F3A5F;color:#fff;padding:{14*m}mm {14*m}mm {10*m}mm;position:relative}}
.top:after{{content:"";position:absolute;left:0;right:0;bottom:-{4*m}mm;height:{4*m}mm;background:#E8792B}}
.brand{{font-size:{30*f}pt;font-weight:800}}.brand span{{color:#E8792B}}
.sarl{{font-size:{10*f}pt;opacity:.8;margin-top:{1*m}mm;letter-spacing:2px;text-transform:uppercase}}
.tag{{font-size:{15*f}pt;margin-top:{6*m}mm;line-height:1.35}}
main{{padding:{10*m}mm {14*m}mm 0}}
h2{{font-size:{12.5*f}pt;color:#1F3A5F;text-transform:uppercase;letter-spacing:1px;margin:0 0 {4*m}mm;border-left:{4*m}mm solid #E8792B;border-left-width:{max(3,4*m)}px;padding-left:{3*m}mm}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:{4*m}mm;margin-bottom:{8*m}mm}}
.card{{background:#EAF0F7;border-radius:{3*m}mm;padding:{4*m}mm {4.5*m}mm}}
.card h3{{font-size:{11*f}pt;color:#1F3A5F;margin-bottom:{1.5*m}mm}}
.card p{{font-size:{9*f}pt;line-height:1.4;color:#33414f}}
.why{{display:grid;grid-template-columns:repeat(4,1fr);gap:{3*m}mm;margin-bottom:{6*m}mm}}
.why div{{border:1px solid #C9D3DF;border-radius:{3*m}mm;padding:{3.5*m}mm;text-align:center}}
.why b{{display:block;color:#E8792B;font-size:{10.5*f}pt;margin-bottom:{1*m}mm}}
.why span{{font-size:{8.5*f}pt;color:#33414f;line-height:1.35}}
.for{{font-size:{9.5*f}pt;line-height:1.5;margin-bottom:{6*m}mm;color:#33414f}}
.cta{{background:#E8792B;color:#fff;border-radius:{3*m}mm;padding:{5*m}mm {6*m}mm;font-size:{12*f}pt;font-weight:700;text-align:center}}
.cta small{{display:block;font-weight:400;font-size:{9.5*f}pt;margin-top:{1*m}mm}}
footer{{position:absolute;bottom:0;left:0;width:100%;background:#1F3A5F;color:#fff;padding:{7*m}mm {14*m}mm;display:flex;justify-content:space-between;font-size:{9.5*f}pt;line-height:1.6}}
footer b{{color:#E8792B}}"""
    cards = "".join(f'<div class="card"><h3>{t}</h3><p>{s if c else d}</p></div>' for _, t, d, s in SERVICES)
    why = "".join(f'<div><b>{a}</b><span>{s if c else d}</span></div>' for a, d, s in ATOUTS)
    body = f"""<div class="top"><div class="brand">Expressions <span>Digitales</span></div>
<div class="sarl">SARL · Abidjan · Côte d'Ivoire</div>
<div class="tag">Votre partenaire informatique de proximité : maintenance, sites web et applications, sécurité, formation.</div></div>
<main><h2>Nos services</h2><div class="grid">{cards}</div>
<h2>Pourquoi nous choisir</h2><div class="why">{why}</div>
<h2>Ils ont besoin de nous</h2><p class="for">{CIBLES_C if c else CIBLES}.</p>
<div class="cta">Diagnostic informatique et devis gratuits<small>Appelez-nous ou écrivez-nous : réponse sous 24 h ouvrées.</small></div></main>
<footer><div><b>{NOM}</b><br>{FONCTION}</div><div>{TEL1}<br>{TEL2}</div><div>{MAIL}<br>{WEB1}<br>{WEB2}</div></footer>"""
    return page("Modèle 1 – Classique", w, h, css, body)

# ---------------- Modèle 2 : Tech sombre ----------------
def m2(size):
    w, h, m, f, c = SIZES[size]
    css = f"""
body{{font-family:Inter,Arial,sans-serif;background:#0B1220;color:#E6EDF7}}
body:before{{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(34,211,238,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(34,211,238,.06) 1px,transparent 1px);background-size:{8*m}mm {8*m}mm}}
.glow{{position:absolute;width:{140*m}mm;height:{140*m}mm;border-radius:50%;background:radial-gradient(circle,rgba(34,211,238,.25),transparent 65%);top:-{50*m}mm;right:-{50*m}mm}}
.wrap{{position:relative;padding:{16*m}mm {15*m}mm 0}}
.mono{{font-family:"JetBrains Mono",monospace;color:#22D3EE;font-size:{9*f}pt;letter-spacing:1px}}
.brand{{font-size:{13*f}pt;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-top:{2*m}mm}}
.brand span{{color:#22D3EE}}
h1{{font-family:"Inter Display",Inter,sans-serif;font-size:{36*f}pt;line-height:1.05;font-weight:800;margin:{9*m}mm 0 {4*m}mm}}
h1 em{{font-style:normal;background:linear-gradient(90deg,#22D3EE,#A78BFA);-webkit-background-clip:text;color:transparent}}
.lead{{font-size:{12*f}pt;color:#9FB0C8;line-height:1.5;max-width:{150*m}mm}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:{4*m}mm;margin:{10*m}mm 0 {8*m}mm}}
.card{{border:1px solid rgba(34,211,238,.35);background:rgba(15,25,45,.85);border-radius:{3*m}mm;padding:{4.5*m}mm;display:flex;gap:{3.5*m}mm;align-items:flex-start}}
.ic{{flex:none;width:{11*m}mm;height:{11*m}mm;border-radius:{2.5*m}mm;background:rgba(34,211,238,.12);display:flex;align-items:center;justify-content:center}}
.card h3{{font-size:{11*f}pt;margin-bottom:{1.2*m}mm}}.card p{{font-size:{8.8*f}pt;color:#9FB0C8;line-height:1.4}}
.atouts{{display:flex;justify-content:space-between;gap:{3*m}mm;margin-bottom:{8*m}mm}}
.atouts div{{flex:1;border-left:2px solid #A78BFA;padding-left:{3*m}mm}}
.atouts b{{display:block;font-size:{10.5*f}pt}}.atouts span{{font-size:{8.5*f}pt;color:#9FB0C8;line-height:1.35}}
.cta{{background:linear-gradient(90deg,#22D3EE,#A78BFA);color:#0B1220;border-radius:{3*m}mm;padding:{5*m}mm {6*m}mm;display:flex;justify-content:space-between;align-items:center}}
.cta b{{font-size:{13*f}pt}}.cta span{{font-size:{9.5*f}pt;font-weight:600}}
footer{{position:absolute;bottom:0;left:0;right:0;padding:{7*m}mm {15*m}mm;border-top:1px solid rgba(34,211,238,.3);display:flex;justify-content:space-between;font-size:{9*f}pt;line-height:1.6;color:#C9D6E8;background:rgba(5,10,20,.9)}}
footer b{{color:#22D3EE}}"""
    cards = "".join(f'<div class="card"><div class="ic">{svg(i,"#22D3EE",f"{6*m}mm")}</div><div><h3>{t}</h3><p>{s if c else d}</p></div></div>' for i, t, d, s in SERVICES)
    at = "".join(f'<div><b>{a}</b><span>{s if c else d}</span></div>' for a, d, s in ATOUTS)
    body = f"""<div class="glow"></div><div class="wrap">
<div class="mono">&lt;/&gt; SERVICES INFORMATIQUES · ABIDJAN</div>
<div class="brand">Expressions <span>Digitales</span> SARL</div>
<h1>Votre informatique,<br><em>sans interruption.</em></h1>
<p class="lead">Maintenance, développement web, sécurité et formation : un partenaire unique pour que votre technologie travaille pour vous{"" if c else ", et non l'inverse"}.</p>
<div class="grid">{cards}</div>
<div class="atouts">{at}</div>
<div class="cta"><b>Diagnostic &amp; devis gratuits</b><span>Réponse sous 24 h ouvrées</span></div></div>
<footer><div><b>{NOM}</b><br>{FONCTION}</div><div>{TEL1}<br>{TEL2}</div><div>{MAIL}<br>{WEB1}<br>{WEB2}</div></footer>"""
    return page("Modèle 2 – Tech", w, h, css, body)

# ---------------- Modèle 3 : Épuré (colonne latérale) ----------------
def m3(size):
    w, h, m, f, c = SIZES[size]
    css = f"""
body{{font-family:Inter,Arial,sans-serif;color:#17312E;background:#fff;display:flex}}
aside{{width:{68*m}mm;height:100%;background:#0F766E;color:#fff;padding:{16*m}mm {9*m}mm {12*m}mm;display:flex;flex-direction:column}}
.logo{{width:{16*m}mm;height:{16*m}mm;border-radius:50%;background:#fff;color:#0F766E;font-weight:800;font-size:{16*f}pt;display:flex;align-items:center;justify-content:center}}
.brand{{font-family:"Inter Display",Inter;font-size:{20*f}pt;font-weight:800;line-height:1.1;margin-top:{6*m}mm}}
.sarl{{font-size:{8.5*f}pt;letter-spacing:2px;opacity:.8;margin-top:{2*m}mm;text-transform:uppercase}}
.sep{{height:2px;width:{14*m}mm;background:#F4B942;margin:{8*m}mm 0}}
aside h4{{font-size:{9*f}pt;letter-spacing:2px;text-transform:uppercase;color:#F4B942;margin-bottom:{3*m}mm}}
.at{{margin-bottom:{4*m}mm}}.at b{{display:block;font-size:{10.5*f}pt}}.at span{{font-size:{8.5*f}pt;opacity:.85;line-height:1.35}}
.contact{{margin-top:auto;font-size:{8.6*f}pt;line-height:1.7}}.contact b{{font-size:{10.5*f}pt;display:block}}.contact i{{font-style:normal;opacity:.8;display:block;margin-bottom:{2*m}mm}}
main{{flex:1;padding:{16*m}mm {12*m}mm {12*m}mm}}
.kicker{{font-size:{9*f}pt;letter-spacing:2px;text-transform:uppercase;color:#0F766E;font-weight:700}}
h1{{font-family:"Inter Display",Inter;font-size:{27*f}pt;line-height:1.12;font-weight:800;margin:{3*m}mm 0 {5*m}mm}}
.lead{{font-size:{10.5*f}pt;color:#4A5F5C;line-height:1.55;margin-bottom:{8*m}mm}}
.svc{{display:flex;gap:{4*m}mm;padding:{4*m}mm 0;border-bottom:1px solid #E2EBE9}}
.svc .n{{flex:none;width:{10*m}mm;height:{10*m}mm;border-radius:50%;border:1.5px solid #0F766E;display:flex;align-items:center;justify-content:center}}
.svc h3{{font-size:{11*f}pt;margin-bottom:{1*m}mm}}.svc p{{font-size:{8.8*f}pt;color:#4A5F5C;line-height:1.4}}
.for{{font-size:{8.8*f}pt;color:#4A5F5C;margin:{6*m}mm 0;line-height:1.5}}.for b{{color:#17312E}}
.cta{{border:2px solid #0F766E;border-radius:{2*m}mm;padding:{4.5*m}mm;text-align:center}}
.cta b{{display:block;font-size:{12.5*f}pt;color:#0F766E}}.cta span{{font-size:{9*f}pt;color:#4A5F5C}}"""
    svc = "".join(f'<div class="svc"><div class="n">{svg(i,"#0F766E",f"{5*m}mm")}</div><div><h3>{t}</h3><p>{s if c else d}</p></div></div>' for i, t, d, s in SERVICES)
    at = "".join(f'<div class="at"><b>{a}</b><span>{s if c else d}</span></div>' for a, d, s in ATOUTS)
    body = f"""<aside><div class="logo">ED</div><div class="brand">Expressions<br>Digitales</div><div class="sarl">SARL · Abidjan</div>
<div class="sep"></div><h4>Nos atouts</h4>{at}
<div class="contact"><b>{NOM}</b><i>{FONCTION}</i>{TEL1}<br>{TEL2}<br>{MAIL}<br>{WEB1}<br>{WEB2}</div></aside>
<main><div class="kicker">Services informatiques</div><h1>L'informatique de votre entreprise, entre de bonnes mains.</h1>
<p class="lead">{"Un partenaire unique, à Abidjan." if c else "De la maintenance au développement web, en passant par la sécurité et la formation : un seul partenaire, de proximité, pour toute votre informatique."}</p>
{svc}<p class="for"><b>Pour :</b> {CIBLES_C if c else CIBLES}.</p>
<div class="cta"><b>Diagnostic et devis gratuits</b><span>Réponse sous 24 h ouvrées</span></div></main>"""
    return page("Modèle 3 – Épuré", w, h, css, body)

# ---------------- Modèle 4 : Dynamique ----------------
def m4(size):
    w, h, m, f, c = SIZES[size]
    css = f"""
body{{font-family:Inter,Arial,sans-serif;color:#14213D;background:#FFF8F2}}
.hero{{background:#F26B1D;color:#fff;padding:{13*m}mm {14*m}mm {21*m}mm;clip-path:polygon(0 0,100% 0,100% 78%,0 100%);position:relative}}
.hero:after{{content:"";position:absolute;right:{-38*m}mm;top:{-38*m}mm;width:{90*m}mm;height:{90*m}mm;border:{9*m}mm solid rgba(255,255,255,.14);border-radius:50%}}
.brand{{font-size:{12*f}pt;font-weight:800;letter-spacing:2px;text-transform:uppercase}}.brand span{{color:#14213D}}
h1{{font-family:"Inter Display",Inter;font-size:{38*f}pt;font-weight:900;line-height:1;margin:{6*m}mm 0 {3*m}mm}}
h1 span{{color:#14213D}}
.hero p{{font-size:{12.5*f}pt;line-height:1.4;max-width:{140*m}mm;font-weight:500}}
main{{padding:0 {14*m}mm;margin-top:-{4*m}mm}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:{3.5*m}mm}}
.t{{background:#fff;border-radius:{3*m}mm;padding:{4.5*m}mm {3.5*m}mm;box-shadow:0 1px 0 #F0D9C8,0 0 0 1px #F3E3D6;text-align:center}}
.t .ic{{width:{13*m}mm;height:{13*m}mm;margin:0 auto {2.5*m}mm;border-radius:50%;background:#14213D;display:flex;align-items:center;justify-content:center}}
.t h3{{font-size:{10.2*f}pt;line-height:1.2;margin-bottom:{1.5*m}mm}}.t p{{font-size:{8.3*f}pt;color:#4B5568;line-height:1.35}}
.band{{display:grid;grid-template-columns:repeat(4,1fr);gap:{3*m}mm;margin:{6*m}mm 0 {5*m}mm}}
.band div{{text-align:center}}.band b{{display:flex;margin:0 auto {2*m}mm;width:{11*m}mm;height:{11*m}mm;border-radius:50%;background:#F26B1D;color:#fff;align-items:center;justify-content:center;font-size:{13*f}pt}}
.band strong{{display:block;font-size:{10*f}pt}}.band span{{font-size:{8.2*f}pt;color:#4B5568;line-height:1.3}}
.for{{font-size:{8.8*f}pt;color:#4B5568;text-align:center;margin-bottom:{4.5*m}mm;line-height:1.5}}
.cta{{background:#14213D;color:#fff;border-radius:{40*m}mm;padding:{4.5*m}mm {8*m}mm;text-align:center;font-weight:800;font-size:{13*f}pt}}
.cta span{{color:#F26B1D}}
footer{{position:absolute;bottom:0;left:0;right:0;padding:{6.5*m}mm {14*m}mm;display:flex;justify-content:space-between;font-size:{9*f}pt;line-height:1.6;border-top:{1.5*m}mm solid #F26B1D;background:#fff}}
footer b{{color:#F26B1D}}"""
    tiles = "".join(f'<div class="t"><div class="ic">{svg(i,"#FFFFFF",f"{6.5*m}mm")}</div><h3>{t}</h3><p>{s if c else d}</p></div>' for i, t, d, s in SERVICES)
    band = "".join(f'<div><b>{k+1}</b><strong>{a}</strong><span>{s if c else d}</span></div>' for k, (a, d, s) in enumerate(ATOUTS))
    body = f"""<div class="hero"><div class="brand">Expressions <span>Digitales</span> · SARL</div>
<h1>Une panne ?<br><span>On s'en occupe.</span></h1>
<p>{"Maintenance, web, sécurité, formation : votre partenaire informatique à Abidjan." if c else "Maintenance, sites web, applications, sécurité, formation : votre partenaire informatique de proximité à Abidjan et dans toute la Côte d'Ivoire."}</p></div>
<main><div class="grid">{tiles}</div><div class="band">{band}</div>
<p class="for">{CIBLES_C if c else CIBLES}</p>
<div class="cta">Diagnostic &amp; devis <span>gratuits</span> – réponse sous 24 h</div></main>
<footer><div><b>{NOM}</b><br>{FONCTION}</div><div>{TEL1}<br>{TEL2}</div><div>{MAIL}<br>{WEB1}<br>{WEB2}</div></footer>"""
    return page("Modèle 4 – Dynamique", w, h, css, body)

MODELES = {"Modele_1_Classique": m1, "Modele_2_Tech": m2, "Modele_3_Epure": m3, "Modele_4_Dynamique": m4}
if __name__ == "__main__":
    for name, fn in MODELES.items():
        for size in ("A4", "A5"):
            with open(os.path.join(OUT, f"{name}_{size}.html"), "w") as fh:
                fh.write(fn(size))
    print("ok")
