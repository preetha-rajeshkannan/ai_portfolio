from typing import List, Dict
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
import io


def build_pdf_report(title: str, sections: List[Dict[str, str]]) -> bytes:
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=letter)
    width, height = letter

    y = height - 1.2 * inch
    c.setFont("Helvetica-Bold", 16)
    c.drawString(1 * inch, y, title)
    y -= 0.4 * inch

    c.setFont("Helvetica", 11)
    for sec in sections:
        heading = sec.get("heading", "Section")
        text = sec.get("text", "")

        if y < 1.5 * inch:
            c.showPage()
            y = height - 1.0 * inch
            c.setFont("Helvetica", 11)

        c.setFont("Helvetica-Bold", 13)
        c.drawString(1 * inch, y, heading)
        y -= 0.25 * inch

        c.setFont("Helvetica", 11)
        for line in _wrap_text(text, max_chars=95):
            if y < 1.0 * inch:
                c.showPage()
                y = height - 1.0 * inch
                c.setFont("Helvetica", 11)
            c.drawString(1 * inch, y, line)
            y -= 0.22 * inch

        y -= 0.2 * inch

    c.showPage()
    c.save()
    pdf_bytes = buf.getvalue()
    buf.close()
    return pdf_bytes


def _wrap_text(text: str, max_chars: int):
    words = text.split()
    line = []
    length = 0
    for w in words:
        if length + len(w) + (1 if line else 0) > max_chars:
            yield " ".join(line)
            line = [w]
            length = len(w)
        else:
            line.append(w)
            length += len(w) + (1 if line else 0)
    if line:
        yield " ".join(line)


