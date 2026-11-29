"""Place deux A5 côte à côte sur une feuille A4 paysage, avec un trait de coupe."""
import glob, io, os
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
from reportlab.pdfgen import canvas
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")
W, H = 841.89, 595.28
buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H))
c.setDash(4, 4); c.setStrokeColorRGB(.55, .55, .55); c.setLineWidth(.5); c.line(W/2, 0, W/2, H)
c.setFont("Helvetica", 6); c.setFillColorRGB(.55, .55, .55); c.drawString(W/2 + 3, 4, "couper ici")
c.save(); cut = PdfReader(io.BytesIO(buf.getvalue())).pages[0]
for f in sorted(glob.glob(os.path.join(B, "*_A5.pdf"))):
    a5 = PdfReader(f).pages[0]; aw = float(a5.mediabox.width)
    page = PageObject.create_blank_page(width=W, height=H)
    for x in (0, W/2):
        page.merge_transformed_page(a5, Transformation().scale((W/2)/aw).translate(x, 0))
    page.merge_page(cut)
    wr = PdfWriter(); wr.add_page(page); wr.write(f.replace("_A5.pdf", "_2xA5_sur_A4.pdf"))
print("ok")
