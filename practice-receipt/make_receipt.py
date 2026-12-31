"""Generate a fictional practice receipt PDF.

Edit the values in DETAILS and re-run to practice changing the name,
address and date:  python3 make_receipt.py
"""
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

DETAILS = {
    "name": "JANE SAMPLE",
    "street": "123 Example St Apt 1",
    "city": "Sampletown, ZZ 00000",
    "date": "January 1, 2026",
    "order_no": "PRACTICE-0001",
}

ITEMS = [("Practice Desk Lamp, LED, Adjustable", 39.99), ("Notebook Set (3-pack)", 12.50)]
TAX_RATE = 0.07

OUT = "practice_receipt.pdf"


def build(path=OUT, d=DETAILS):
    c = canvas.Canvas(path, pagesize=letter)
    w, h = letter

    # Watermark
    c.saveState()
    c.setFillColor(Color(0.85, 0.1, 0.1, alpha=0.12))
    c.setFont("Helvetica-Bold", 60)
    c.translate(w / 2, h / 2)
    c.rotate(35)
    c.drawCentredString(0, 0, "SAMPLE - NOT A REAL RECEIPT")
    c.restoreState()

    # Header
    c.setFont("Helvetica-Bold", 22)
    c.drawString(60, h - 70, "Example Goods Co. (fictional)")
    c.setFont("Helvetica", 10)
    c.drawString(60, h - 88, f"Order placed {d['date']}    Order # {d['order_no']}")

    # Box
    c.setStrokeColor(HexColor("#cccccc"))
    c.roundRect(55, h - 210, w - 110, 105, 6)

    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, h - 125, "Ship to")
    c.drawString(w - 230, h - 125, "Order Summary")
    c.setFont("Helvetica", 10)
    for i, line in enumerate([d["name"], d["street"], d["city"]]):
        c.drawString(70, h - 142 - i * 14, line)

    subtotal = sum(p for _, p in ITEMS)
    tax = round(subtotal * TAX_RATE, 2)
    rows = [("Subtotal:", subtotal), ("Shipping:", 0.0), ("Tax:", tax), ("Total:", subtotal + tax)]
    for i, (label, val) in enumerate(rows):
        y = h - 142 - i * 14
        c.setFont("Helvetica-Bold" if label == "Total:" else "Helvetica", 10)
        c.drawString(w - 230, y, label)
        c.drawRightString(w - 70, y, f"${val:,.2f}")

    # Items
    y = h - 245
    c.setFont("Helvetica-Bold", 11)
    c.drawString(60, y, "Items")
    c.setFont("Helvetica", 10)
    for name, price in ITEMS:
        y -= 18
        c.drawString(70, y, name)
        c.drawRightString(w - 70, y, f"${price:,.2f}")

    c.setFont("Helvetica-Oblique", 8)
    c.setFillColor(HexColor("#888888"))
    c.drawCentredString(w / 2, 40, "Fictional document generated for PDF-editing practice only.")
    c.save()


if __name__ == "__main__":
    build()
    print(f"Wrote {OUT}")
