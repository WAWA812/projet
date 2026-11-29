"""Ajoute des champs de formulaire remplissables sur le fond du certificat."""
import sys, json, io
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, NumberObject, BooleanObject
fond, zones, sortie = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3]
MM = 72 / 25.4; W, H = 297 * MM, 210 * MM
CONF = {"nom": ("nom_etudiant", "Nom et prénoms de l'étudiant", "Times-BoldItalic", 26, "#121216", 1),
        "form": ("formation", "Intitulé de la formation", "Helvetica-Bold", 18, "#F77F00", 1),
        "date": ("date", "Date de délivrance (ex. 20 juin 2026)", "Helvetica-Bold", 10.5, "#22222A", 0),
        "numv": ("numero", "Numéro du certificat (ex. ED-2026-0001)", "Helvetica-Bold", 8, "#333333", 0)}
buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H)); f = c.acroForm
for z in zones:
    name, tip, font, size, col, _ = CONF[z["cls"]]
    f.textfield(name=name, tooltip=tip, x=z["x"] * MM, y=H - (z["y"] + z["h"]) * MM, width=z["w"] * MM, height=z["h"] * MM,
                fontName=font, fontSize=size, textColor=HexColor(col), fillColor=None, borderWidth=0, borderColor=None, forceBorder=False)
c.showPage(); c.save()
w = PdfWriter(clone_from=io.BytesIO(buf.getvalue()))
w.pages[0].merge_page(PdfReader(fond).pages[0], over=False)   # le fond passe sous les champs
af = w._root_object["/AcroForm"]; af[NameObject("/NeedAppearances")] = BooleanObject(True)
for a in w.pages[0]["/Annots"]:
    o = a.get_object(); key = [k for k, v in CONF.items() if v[0] == o["/T"]][0]
    o[NameObject("/Q")] = NumberObject(CONF[key][5])
w.write(sortie); print("ok")
