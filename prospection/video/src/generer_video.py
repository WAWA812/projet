"""Vidéo commerciale Expressions Digitales avec voix off féminine (Piper, voix Siwis CC-BY 4.0)
et musique d'ambiance générée. Produit une version verticale (1080x1920) et horizontale (1920x1080)."""
import os, sys, subprocess, wave, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plaquettes", "src"))
from generer_plaquettes import ICON, SERVICES
MODEL = sys.argv[1]                      # chemin du modèle fr-siwis-medium.onnx
WORK = sys.argv[2]                       # dossier de travail (audio, images)
os.makedirs(WORK, exist_ok=True)
SR = 22050

NARR = [  # (clé, texte, pause après en s)
 ("brand", "Expressions Digitales. Votre partenaire informatique, à Abidjan.", 0.9),
 ("q1", "Une panne qui bloque votre activité ?", 0.35),
 ("q2", "Un site web dépassé ?", 0.35),
 ("q3", "Des données mal protégées ?", 0.7),
 ("occupe", "Pas d'inquiétude. On s'en occupe !", 0.9),
 ("s0", "Maintenance préventive et corrective.", 0.3),
 ("s1", "Sites web et applications.", 0.3),
 ("s2", "Sécurité informatique.", 0.3),
 ("s3", "Réseaux et wifi.", 0.3),
 ("s4", "Formation.", 0.3),
 ("s5", "Et intégration de l'intelligence artificielle.", 0.9),
 ("a0", "Proximité.", 0.25),
 ("a1", "Réactivité.", 0.25),
 ("a2", "Des solutions sur mesure.", 0.25),
 ("a3", "Et sans engagement.", 0.9),
 ("cta", "Profitez d'un diagnostic et d'un devis gratuits.", 0.45),
 ("tel", "Appelez-nous au zéro un, soixante et onze, trente-quatre, treize, quatre-vingt-neuf.", 0.45),
 ("fin", "Expressions Digitales : votre partenaire digital.", 0.0),
]

def synth(key, text):
    out = os.path.join(WORK, f"v_{key}.wav")
    subprocess.run(["piper", "-m", MODEL, "-f", out, "--length-scale", "1.08", "--noise-scale", "0.6",
                    "--sentence-silence", "0"], input=text.encode(), check=True, capture_output=True)
    with wave.open(out) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    # retire les silences de début/fin
    idx = np.where(np.abs(a) > 0.01)[0]
    return a[max(idx[0] - 200, 0): idx[-1] + 600]

T = {}; segs = []; t = 0.9
for key, text, gap in NARR:
    a = synth(key, text); T[key] = round(t, 2); segs.append((t, a)); t += len(a) / SR + gap
END = t + 3.2
DUR = round(END, 2)
voice = np.zeros(int(DUR * SR) + SR, dtype=np.float32)
for st, a in segs:
    i = int(st * SR); voice[i:i + len(a)] += a
voice /= max(1e-6, np.abs(voice).max()); voice *= 0.92

# Musique d'ambiance originale : nappes douces C - Am - F - G
n = len(voice); tt = np.arange(n) / SR
def note(f): return np.sin(2*np.pi*f*tt) + 0.25*np.sin(2*np.pi*2*f*tt) + 0.1*np.sin(2*np.pi*3*f*tt)
chords = [(261.63, 329.63, 392.00, 130.81), (220.00, 261.63, 329.63, 110.00),
          (174.61, 220.00, 261.63, 87.31), (196.00, 246.94, 293.66, 98.00)]
L = 4.0; music = np.zeros(n, dtype=np.float32)
for k in range(int(DUR // L) + 2):
    c = chords[k % 4]; s0 = k * L
    env = np.clip((tt - s0) / 1.2, 0, 1) * np.clip((s0 + L + 1.2 - tt) / 1.2, 0, 1)
    if env.max() == 0: continue
    sig = sum(note(f) for f in c[:3]) / 3 + 0.6 * np.sin(2*np.pi*c[3]*tt)
    music += (env * sig).astype(np.float32)
# arpège léger
arp = np.zeros(n, dtype=np.float32); step = 0.5
for k in range(int(DUR / step)):
    c = chords[int(k * step // L) % 4]; f = c[k % 3] * 2; s = int(k * step * SR); m = min(n - s, int(0.45 * SR))
    if m <= 0: break
    x = np.arange(m) / SR; arp[s:s+m] += np.sin(2*np.pi*f*x) * np.exp(-x * 7)
music = music / np.abs(music).max() * 0.11 + arp / max(1e-6, np.abs(arp).max()) * 0.035
fade = np.clip(tt / 1.5, 0, 1) * np.clip((DUR - tt) / 2.5, 0, 1); music *= fade
# léger effacement de la musique sous la voix
from numpy.lib.stride_tricks import sliding_window_view
envv = np.convolve(np.abs(voice), np.ones(2205) / 2205, mode="same")
duck = 1 - 0.35 * np.clip(envv / 0.05, 0, 1)
mix = voice + music * duck
mix = (mix / max(1, np.abs(mix).max() / 0.97) * 32767).astype(np.int16)
with wave.open(os.path.join(WORK, "bande_son.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(mix.tobytes())

# ---------- HTML ----------
def svg(nm, col, s): return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICON[nm]}</svg>'
def sc(a, b): return f"animation:in .6s ease {a}s both, out .5s ease {b}s forwards;"
def it(a, kind="up"): return f"animation:{kind} .7s cubic-bezier(.2,.8,.2,1) {a:.2f}s both;"
ATOUTS = [("Proximité", "Basés à Abidjan, partout en Côte d'Ivoire"), ("Réactivité", "Intervention rapide, sur site ou à distance"),
          ("Sur mesure", "Adapté à votre taille et à votre budget"), ("Sans engagement", "Diagnostic et devis gratuits")]

LOGO = "../../logo_officiel/Logo_ED_transparent_pour_fond_sombre.png"

def html(W, H):
    V = H > W
    k = 1.0 if V else 0.82            # échelle typo
    pad = 90 if V else 140
    cards = "".join(f'<div class="card" style="{it(T[f"s{i}"]-0.15)}"><div class="ic">{svg(ic,"#fff",int(64*k))}</div><div><h3>{t}</h3><p>{s}</p></div></div>' for i, (ic, t, d, s) in enumerate(SERVICES))
    at = "".join(f'<div class="at" style="{it(T[f"a{i}"]-0.1,"left")}"><b>{i+1}</b><div><h3>{a}</h3><p>{d}</p></div></div>' for i, (a, d) in enumerate(ATOUTS))
    grid = "grid-template-columns:1fr" if V else "grid-template-columns:1fr 1fr 1fr"
    agrid = "grid-template-columns:1fr" if V else "grid-template-columns:1fr 1fr"
    end6 = "flex-direction:column" if V else "flex-direction:row;align-items:center;gap:90px"
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#121216;font-family:Inter,Arial,sans-serif;color:#fff}}
.bg{{position:absolute;inset:0;background:radial-gradient(circle at 85% 8%,rgba(247,127,0,.30),transparent 45%),radial-gradient(circle at 8% 95%,rgba(0,158,96,.30),transparent 50%),#121216}}
.ring{{position:absolute;width:900px;height:900px;border:70px solid rgba(255,255,255,.05);border-radius:50%;right:-380px;top:-300px;animation:spin 40s linear 0s both}}
.scene{{position:absolute;inset:0;padding:0 {pad}px;display:flex;flex-direction:column;justify-content:center;opacity:0}}
.bar{{height:14px;background:linear-gradient(90deg,#F77F00 0 33.3%,#fff 33.3% 66.6%,#009E60 66.6%);width:0;animation:grow 1s cubic-bezier(.7,0,.2,1) .3s both;margin-bottom:{60*k}px}}
.brand{{font-family:"Inter Display",Inter;font-weight:900;font-size:{128*k*(1 if V else 1.25)}px;line-height:1}}.brand span{{color:#F77F00;{"display:block" if V else ""}}}
.logo{{width:{900 if V else 1150}px;display:block;margin-left:-14px}}
.logo2{{width:{620 if V else 560}px;display:block;margin:0 auto {50 if V else 0}px}}
.sarl{{font-size:{34*k}px;letter-spacing:10px;text-transform:uppercase;opacity:.8;margin-top:{40*k}px}}
.q{{font-family:"Inter Display",Inter;font-weight:800;font-size:{84*k*(1 if V else 1.2)}px;line-height:1.1;margin:{22*k}px 0}}.q span{{color:#F77F00}}
.big{{font-family:"Inter Display",Inter;font-weight:900;font-size:{150*k*(1 if V else 1.3)}px;line-height:1;color:#F77F00}}
.big small{{display:block;color:#fff;font-size:{56*k}px;font-weight:600;margin-top:{40*k}px;line-height:1.3}}
.kick{{font-size:{34*k}px;letter-spacing:8px;text-transform:uppercase;color:#F77F00;font-weight:700;margin-bottom:{46*k}px}}
.grid{{display:grid;{grid};gap:{26*k}px}}
.card{{display:flex;gap:{36*k}px;align-items:center;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.12);border-radius:30px;padding:{30*k}px {36*k}px}}
.ic{{flex:none;width:{112*k}px;height:{112*k}px;border-radius:28px;background:#F77F00;display:flex;align-items:center;justify-content:center}}
.card h3{{font-size:{44*k}px;font-weight:800;line-height:1.15}}.card p{{font-size:{32*k}px;opacity:.8;margin-top:8px}}
.ag{{display:grid;{agrid};gap:{54*k}px {80*k}px}}
.at{{display:flex;gap:{36*k}px;align-items:center}}
.at b{{flex:none;width:{110*k}px;height:{110*k}px;border-radius:50%;background:#009E60;display:flex;align-items:center;justify-content:center;font-size:{56*k}px}}
.at h3{{font-size:{56*k}px;font-weight:800}}.at p{{font-size:{34*k}px;opacity:.8;margin-top:6px}}
.end{{display:flex;{end6}}}
.cta{{background:#F77F00;border-radius:36px;padding:{56*k}px {50*k}px;text-align:center;{"" if V else "flex:1"}}}
.cta h2{{font-family:"Inter Display",Inter;font-size:{78*k*(1 if V else 1.15)}px;font-weight:900;line-height:1.08}}.cta p{{font-size:{36*k}px;margin-top:20px;font-weight:600}}
.contact{{margin-top:{70 if V else 0}px;font-size:{46*k}px;line-height:1.6;text-align:center;{"" if V else "flex:1"}}}.contact b{{color:#F77F00}}
.contact .web{{font-size:{38*k}px;opacity:.9}}
.foot{{position:absolute;left:{pad}px;right:{pad}px;bottom:{90 if V else 60}px;font-size:{28*k}px;letter-spacing:6px;text-transform:uppercase;opacity:.6;text-align:center}}
@keyframes in{{from{{opacity:0;transform:scale(1.03)}}to{{opacity:1;transform:none}}}}
@keyframes out{{from{{opacity:1}}to{{opacity:0;transform:scale(.97)}}}}
@keyframes up{{from{{opacity:0;transform:translateY(60px)}}to{{opacity:1;transform:none}}}}
@keyframes left{{from{{opacity:0;transform:translateX(-80px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{0%{{opacity:0;transform:scale(.6)}}70%{{opacity:1;transform:scale(1.06)}}100%{{opacity:1;transform:none}}}}
@keyframes grow{{to{{width:320px}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes pulse{{0%,100%{{transform:none}}50%{{transform:scale(1.035)}}}}
</style></head><body><div class="bg"></div><div class="ring"></div>
<div class="scene" style="{sc(0, T['q1']-0.6)}"><div class="bar"></div>
 <img class="logo" src="{LOGO}" style="{it(.5)}">
 <div class="sarl" style="{it(1.3)}">SARL · Abidjan · Côte d'Ivoire</div></div>
<div class="scene" style="{sc(T['q1']-0.3, T['occupe']-0.5)}">
 <div class="q" style="{it(T['q1']-0.1)}">Une <span>panne</span> qui bloque votre activité ?</div>
 <div class="q" style="{it(T['q2']-0.1)}">Un <span>site web</span> dépassé ?</div>
 <div class="q" style="{it(T['q3']-0.1)}">Des <span>données</span> mal protégées ?</div></div>
<div class="scene" style="{sc(T['occupe']-0.3, T['s0']-0.6)}"><div class="big" style="animation:pop .7s ease {T['occupe']+0.6:.2f}s both">On s'en{"<br>" if V else " "}occupe.<small style="{it(T['occupe']+1.1)}">Votre partenaire informatique de proximité.</small></div></div>
<div class="scene" style="{sc(T['s0']-0.4, T['a0']-0.6)}"><div class="kick" style="{it(T['s0']-0.4)}">Nos services</div><div class="grid">{cards}</div></div>
<div class="scene" style="{sc(T['a0']-0.4, T['cta']-0.6)}"><div class="kick" style="{it(T['a0']-0.4)}">Pourquoi nous choisir</div><div class="ag">{at}</div></div>
<div class="scene" style="{sc(T['cta']-0.4, 999)}"><img class="logo2" src="{LOGO}" style="{it(T['cta']-0.3)}"><div class="end">
 <div class="cta" style="animation:pop .8s ease {T['cta']-0.2:.2f}s both, pulse 1.6s ease-in-out {T['fin']:.2f}s 2"><h2>Diagnostic &amp; devis gratuits</h2><p>Réponse sous 24 h ouvrées</p></div>
 <div class="contact" style="{it(T['tel']-0.2)}"><b>Wawa Rodolphe</b><br>+225 01 71 34 13 89<br>+225 07 14 10 77 70<br><span class="web">info@expressionsdigitales.com<br>www.expressionsdigitales.com<br>www.wawarodolphe.com</span></div></div>
 <div class="foot" style="{it(T['fin'])}">Votre partenaire digital · Abidjan</div></div>
</body></html>"""

for name, (W, H) in {"vertical": (1080, 1920), "horizontal": (1920, 1080)}.items():
    open(os.path.join(HERE, f"video_{name}.html"), "w").write(html(W, H))
json.dump({"duree": DUR, "temps": T}, open(os.path.join(WORK, "timeline.json"), "w"), indent=1)
print(DUR, T)
