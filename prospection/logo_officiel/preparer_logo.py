"""Prépare les déclinaisons du logo officiel fourni par le client (fond sombre #121216)."""
import numpy as np
from PIL import Image
src = Image.open("Logo_Expressions_Digitales_original.png").convert("RGB")
a = np.array(src).astype(np.float32); bg = np.array([18, 18, 22], np.float32)
# couleur vers transparence (retire le fond sombre)
d = a - bg
lim = np.where(d > 0, 255 - bg, bg)
alpha = np.clip(np.max(np.abs(d) / lim, axis=2), 0, 1)
safe = np.maximum(alpha, 1e-4)[..., None]
col = np.clip(bg + d / safe, 0, 255)
ys, xs = np.where(alpha > 0.05); m = 30
box = (max(xs.min() - m, 0), max(ys.min() - m, 0), min(xs.max() + m, a.shape[1]), min(ys.max() + m, a.shape[0]))
def save(rgb, al, name):
    img = Image.fromarray(np.dstack([rgb, al * 255]).astype(np.uint8), "RGBA").crop(box); img.save(name); return img
dark = save(col, alpha, "Logo_ED_transparent_pour_fond_sombre.png")
# version fond clair : texte blanc -> noir de la marque, bande blanche -> gris clair
c2 = col.copy(); H, W = alpha.shape; X = np.tile(np.arange(W), (H, 1))
white = (col.min(axis=2) > 200) & (np.ptp(col, axis=2) < 40)
c2[white & (X >= 300)] = bg                      # texte
c2[white & (X < 300)] = [205, 205, 210]           # bande blanche du drapeau
save(c2, alpha, "Logo_ED_transparent_pour_fond_clair.png")
# icône : les trois bandes seules
ib = (10, 150, 335, 470)
Image.fromarray(np.dstack([col, alpha * 255]).astype(np.uint8), "RGBA").crop(ib).save("Logo_ED_icone_bandes.png")
# aperçus sur fond blanc et fond sombre
for name, fond in [("Logo_ED_transparent_pour_fond_clair.png", (255, 255, 255)), ("Logo_ED_transparent_pour_fond_sombre.png", (18, 18, 22))]:
    im = Image.open(name); bgimg = Image.new("RGBA", im.size, fond + (255,)); bgimg.alpha_composite(im)
    bgimg.convert("RGB").save(name.replace("transparent_pour", "apercu"))
print(box)
