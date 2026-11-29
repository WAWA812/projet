"""5 propositions de logo pour Expressions Digitales. Texte vectorisé (police Inter / JetBrains Mono, licence OFL)."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "svg"); os.makedirs(OUT, exist_ok=True)
F = {"xb": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", "b": "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
     "m": "/usr/share/fonts/opentype/inter/Inter-Medium.otf", "sb": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
     "mono": "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"}
_c = {}
def font(k):
    if k not in _c: _c[k] = TTFont(F[k])
    return _c[k]
def text(s, k, size, x, y, fill, ls=0.0, anchor="start"):
    """Renvoie (élément SVG, largeur) du texte vectorisé. ls = interlettrage en em."""
    f = font(k); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm; sc = size / upm
    parts, adv = [], 0
    for ch in s:
        g = cmap.get(ord(ch))
        if g is None: continue
        pen = SVGPathPen(gs); gs[g].draw(pen); d = pen.getCommands()
        if d: parts.append(f'<path transform="translate({adv:.1f} 0)" d="{d}"/>')
        adv += gs[g].width + ls * upm
    adv -= ls * upm; w = adv * sc
    if anchor == "middle": x -= w / 2
    return f'<g fill="{fill}" transform="translate({x:.2f} {y:.2f}) scale({sc:.5f} {-sc:.5f})">{"".join(parts)}</g>', w

NAVY, ORANGE, TEAL, INK, GREY = "#1F3A5F", "#E8792B", "#0F766E", "#14213D", "#5B6B7F"
TAG = "INFORMATIQUE · WEB · SÉCURITÉ"

def wrap(w, h, body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'

# ---------- 1. Monogramme ----------
def icon1(acc=ORANGE, base=NAVY, fg="#fff"):
    return (f'<rect width="120" height="120" rx="28" fill="{base}"/>'
            f'<g fill="{fg}"><rect x="24" y="30" width="13" height="60" rx="2"/><rect x="24" y="30" width="36" height="12" rx="2"/>'
            f'<rect x="24" y="54" width="30" height="12" rx="2"/><rect x="24" y="78" width="36" height="12" rx="2"/></g>'
            f'<path d="M68 36 h6 a24 24 0 0 1 0 48 h-6 z" fill="none" stroke="{acc}" stroke-width="12" stroke-linejoin="round"/>')
def logo1(dark=False):
    p = "#fff" if dark else NAVY; g = "#C9D6E8" if dark else GREY
    t1, w1 = text("Expressions", "xb", 44, 148, 58, p); t2, w2 = text("Digitales", "xb", 44, 148, 104, ORANGE)
    t3, w3 = text(TAG, "sb", 11.5, 150, 128, g, ls=0.14)
    ic = icon1(base="#fff" if dark else NAVY, fg=NAVY if dark else "#fff")
    return wrap(160 + max(w1, w2, w3), 140, f'<g transform="translate(0 6)">{ic}</g>{t1}{t2}{t3}')

# ---------- 2. Bulle de code ----------
def icon2(base=ORANGE, fg="#fff"):
    return (f'<path d="M24 8 h72 a20 20 0 0 1 20 20 v48 a20 20 0 0 1 -20 20 h-44 l-22 18 v-18 h-6 a20 20 0 0 1 -20 -20 v-48 a20 20 0 0 1 20 -20 z" fill="{base}"/>'
            f'<g fill="none" stroke="{fg}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">'
            f'<polyline points="44,36 28,52 44,68"/><polyline points="76,36 92,52 76,68"/><line x1="66" y1="30" x2="54" y2="74"/></g>')
def logo2(dark=False):
    p = "#fff" if dark else NAVY
    t1, w1 = text("expressions", "xb", 46, 142, 60, p, ls=-0.02); t2, w2 = text("digitales", "m", 46, 142, 108, ORANGE, ls=-0.01)
    return wrap(150 + max(w1, w2), 130, f'<g transform="translate(0 4)">{icon2()}</g>{t1}{t2}')

# ---------- 3. Pixels ----------
def icon3(base=NAVY, acc=ORANGE):
    cells = [(0,0),(1,0),(2,0),(0,1),(0,2),(1,2),(0,3),(0,4),(1,4),(2,4)]
    s, g = 22, 4; out = "".join(f'<rect x="{x*(s+g)}" y="{y*(s+g)}" width="{s}" height="{s}" rx="4" fill="{base}"/>' for x, y in cells)
    out += f'<rect x="{2*(s+g)}" y="{2*(s+g)}" width="{s}" height="{s}" rx="4" fill="{acc}"/>'
    out += f'<rect x="{3*(s+g)+2}" y="{1*(s+g)+6}" width="14" height="14" rx="3" fill="{acc}" opacity=".75"/>'
    out += f'<rect x="{4*(s+g)}" y="{0*(s+g)+12}" width="9" height="9" rx="2" fill="{acc}" opacity=".45"/>'
    return out
def logo3(dark=False):
    p = "#fff" if dark else NAVY
    t1, w1 = text("EXPRESSIONS", "xb", 40, 140, 62, p, ls=0.06); t2, w2 = text("DIGITALES", "m", 30, 141, 104, ORANGE, ls=0.42)
    return wrap(146 + max(w1, w2), 130, f'<g transform="translate(0 0)">{icon3(base=p)}</g>{t1}{t2}')

# ---------- 4. Circuit ----------
def icon4(base=TEAL, fg="#fff"):
    return (f'<circle cx="60" cy="60" r="58" fill="{base}"/>'
            f'<g fill="none" stroke="{fg}" stroke-width="9" stroke-linecap="round">'
            f'<path d="M34 60 H86 A26 26 0 1 0 79 78"/></g>'
            f'<circle cx="86" cy="60" r="7" fill="{base}" stroke="{fg}" stroke-width="5"/>'
            f'<circle cx="79" cy="78" r="7" fill="{base}" stroke="{fg}" stroke-width="5"/>'
            f'<path d="M93 60 H108" stroke="{fg}" stroke-width="5" stroke-linecap="round"/>'
            '')
def logo4(dark=False):
    p = "#fff" if dark else "#17312E"; acc = "#5EEAD4" if dark else TEAL; g = "#BFE3DE" if dark else "#4A5F5C"
    t1, w1 = text("Expressions", "b", 44, 144, 58, acc); t2, w2 = text("Digitales", "m", 44, 144, 104, p)
    t3, w3 = text(TAG, "sb", 11.5, 146, 128, g, ls=0.14)
    return wrap(156 + max(w1, w2, w3), 140, f'<g transform="translate(0 4)">{icon4(base=TEAL)}</g>{t1}{t2}{t3}')

# ---------- 5. Curseur (terminal) ----------
def icon5(base=INK, acc=ORANGE, fg="#fff"):
    return (f'<rect width="120" height="120" rx="26" fill="{base}"/>'
            f'<polyline points="30,40 54,60 30,80" fill="none" stroke="{acc}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="62" y="74" width="30" height="11" rx="3" fill="{fg}"/>')
def logo5(dark=False):
    p = "#fff" if dark else INK
    t0, w0 = text(">", "mono", 40, 140, 58, ORANGE)
    t1, w1 = text("expressions", "mono", 40, 140 + w0 + 12, 58, p)
    t2, w2 = text("digitales", "mono", 40, 140 + w0 + 12, 104, p)
    cx = 140 + w0 + 12 + w2 + 6
    cur = f'<rect x="{cx:.1f}" y="74" width="22" height="34" fill="{ORANGE}"/>'
    return wrap(max(cx + 30, 140 + w0 + 12 + w1 + 8), 130, f'<g transform="translate(0 5)">{icon5(base="#fff" if dark else INK, fg=INK if dark else "#fff")}</g>{t0}{t1}{t2}{cur}')

LOGOS = [
 ("Logo_1_Monogramme", logo1, lambda: wrap(120, 120, icon1()), "Monogramme « ED »",
  "Un E solide et un D en arc orange dans un carré arrondi : sérieux, stable, facile à reconnaître en petit (favicon, tampon, cachet)."),
 ("Logo_2_Bulle_de_code", logo2, lambda: wrap(120, 124, icon2()), "Bulle de code",
  "La bulle évoque l'« expression » et la communication ; le symbole </> évoque le numérique et le développement web."),
 ("Logo_3_Pixels", logo3, lambda: wrap(126, 126, icon3()), "Pixels",
  "Un E dessiné en pixels dont les derniers carrés s'envolent : la transformation numérique de votre entreprise."),
 ("Logo_4_Circuit", logo4, lambda: wrap(120, 120, icon4()), "Circuit",
  "Un « e » tracé comme un circuit électronique, en vert sarcelle : technologie, fiabilité, maintenance."),
 ("Logo_5_Terminal", logo5, lambda: wrap(120, 120, icon5()), "Terminal",
  "Une invite de commande « >_ » et une typographie de code : un look expert et technique, très parlant pour les informaticiens."),
]
if __name__ == "__main__":
    for name, fn, ic, *_ in LOGOS:
        open(os.path.join(OUT, f"{name}_couleur.svg"), "w").write(fn(False))
        open(os.path.join(OUT, f"{name}_negatif.svg"), "w").write(fn(True))
        open(os.path.join(OUT, f"{name}_icone.svg"), "w").write(ic())
    print("ok")
