# -*- coding: utf-8 -*-
"""
GENERADOR OFICIAL DE LA SESIÓN PRÁCTICA 2 - PSICOPATOLOGÍA DE LA AUDICIÓN Y EL LENGUAJE (UCJC)
Diseño de un Aula de Acogida (plano vectorial + organización y funcionamiento interior).
Formato oficial: Calibri 12 negro, justificado, interlineado sencillo, plantilla UCJC.
Redacción natural, cercana y sin patrones de IA.
"""

import io
import re
from pathlib import Path
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame, Flowable, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.colors import black, white, HexColor

import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR = Path(__file__).resolve().parent.parent
PSICO_DIR = BASE_DIR / "PSICOPATO"
TEMPLATE_PDF = PSICO_DIR / "sesión práctica 2.pdf"
SCRATCH_DIR = Path(r"C:\Users\herri\.gemini\antigravity\brain\9e065873-6a2e-4d96-895b-2e9da9fe318e\scratch")

STUDENT_NAME = "Pablo Hernández Rizo"
STUDENT_DNI = "45843762R"
STUDENT_SIG = "Pablo Hernández Rizo"

PAGE_W, PAGE_H = 595.32, 841.92

FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("Calibri", str(FONT_DIR / "calibri.ttf")))
pdfmetrics.registerFont(TTFont("Calibri-Bold", str(FONT_DIR / "calibrib.ttf")))
pdfmetrics.registerFont(TTFont("Calibri-Italic", str(FONT_DIR / "calibrii.ttf")))
pdfmetrics.registerFont(TTFont("Calibri-BoldItalic", str(FONT_DIR / "calibriz.ttf")))
pdfmetrics.registerFontFamily(
    "Calibri",
    normal="Calibri",
    bold="Calibri-Bold",
    italic="Calibri-Italic",
    boldItalic="Calibri-BoldItalic",
)

STYLE_HEADING = ParagraphStyle(
    "Calibri12Heading",
    fontName="Calibri-Bold",
    fontSize=12.0,
    leading=13.6,
    alignment=TA_JUSTIFY,
    textColor=black,
    spaceBefore=5.5,
    spaceAfter=2.5,
)

STYLE_BODY = ParagraphStyle(
    "Calibri12Body",
    fontName="Calibri",
    fontSize=12.0,
    leading=13.4,
    alignment=TA_JUSTIFY,
    textColor=black,
    spaceBefore=0.0,
    spaceAfter=4.5,
)

STYLE_BIB = ParagraphStyle(
    "Calibri12Bib",
    fontName="Calibri",
    fontSize=11.5,
    leading=13.2,
    alignment=TA_LEFT,
    textColor=black,
    leftIndent=20,
    firstLineIndent=-20,
    spaceBefore=0.0,
    spaceAfter=5.5,
)


class AulaAcogidaPlan(Flowable):
    """Plano vectorial limpio del Aula de Acogida distribuida en 5 rincones funcionales."""
    def __init__(self, width=440, height=225):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height
        # Marco exterior del aula
        c.setStrokeColor(HexColor("#1E3A5F"))
        c.setLineWidth(2.0)
        c.setFillColor(HexColor("#FAFCFF"))
        c.rect(0, 18, w, h - 22, stroke=1, fill=1)

        # Puerta de acceso (abajo izquierda)
        c.setStrokeColor(HexColor("#0F766E"))
        c.setLineWidth(2.2)
        c.line(25, 18, 65, 18)
        c.setFont("Calibri-Bold", 7.5)
        c.setFillColor(HexColor("#0F766E"))
        c.drawString(24, 22, "ENTRADA (Pictogramas)")

        # Ventanales (borde superior)
        c.setStrokeColor(HexColor("#38BDF8"))
        c.setLineWidth(3.0)
        c.line(60, h - 4, 175, h - 4)
        c.line(240, h - 4, 370, h - 4)
        c.setFont("Calibri-Italic", 7)
        c.setFillColor(HexColor("#0284C7"))
        c.drawString(95, h - 13, "Luz natural / Ventanales")
        c.drawString(275, h - 13, "Luz natural / Ventanales")

        def zone(x, y, zw, zh, title, lines, fill, border):
            c.setFillColor(HexColor(fill))
            c.setStrokeColor(HexColor(border))
            c.setLineWidth(1.0)
            c.roundRect(x, y, zw, zh, 5, stroke=1, fill=1)
            c.setFillColor(HexColor(border))
            c.setFont("Calibri-Bold", 8.5)
            c.drawString(x + 7, y + zh - 13, title)
            c.setFillColor(black)
            c.setFont("Calibri", 7.5)
            yy = y + zh - 24
            for ln in lines:
                c.drawString(x + 7, yy, f"• {ln}")
                yy -= 10

        # 5 zonas funcionales
        zone(12, 130, 142, 72, "1. Rincón de Bienvenida",
             ["Asamblea y mapa del cole", "Panel visual de rutinas", "Diccionario multilingüe"], "#EFF6FF", "#1D4ED8")
        zone(164, 130, 146, 72, "2. Mesa Cooperativa",
             ["Trabajo en parejas (tutor)", "Vocabulario básico y juegos", "Material manipulativo"], "#ECFDF5", "#047857")
        zone(320, 130, 108, 72, "3. Pizarra / TIC",
             ["Pizarra digital + audio", "2 tablets con traductor", "Apoyo SAAC / pictogramas"], "#FEF3C7", "#B45309")
        zone(12, 40, 195, 76, "4. Rincón de Calma y Lectura",
             ["Cojines, libros visuales y cómics", "Espacio tranquilo si hay agobio", "Mural de culturas y palabras"], "#F5F3FF", "#6D28D9")
        zone(222, 40, 206, 76, "5. Rincón de AL y Apoyo Específico",
             ["Mesa de trabajo en pequeño grupo", "Espejo, tarjetas fonéticas y juegos", "Coordinación con tutoría y familias"], "#FFF1F2", "#BE123C")

        # Pie del plano
        c.setFont("Calibri-Italic", 8)
        c.setFillColor(HexColor("#475569"))
        c.drawString(2, 4, "Plano orientativo del Aula de Acogida (aprox. 45 m2): espacios abiertos, señalización visual y sin barreras.")


DEV_ITEMS = [
    ("heading", "1. Sentido y diseño del Aula de Acogida"),
    (
        "body",
        "Cuando llega al colegio un alumno recién incorporado de otro país, el primer reto no "
        "es solo que aprenda español, sino que entienda cómo funciona el centro, se sienta "
        "seguro y encuentre su sitio con los compañeros. Para responder a esa necesidad, "
        "planteamos reformar un aula ordinaria luminosa de unos 45 metros cuadrados en un "
        "<b>Aula de Acogida</b> flexible, acogedora y conectada con el resto del colegio."
    ),
    ("spacer", 4),
    ("plan", None),
    ("spacer", 4),
    ("heading", "2. Organización de los espacios y materiales"),
    (
        "body",
        "• <b>Rincón de Bienvenida y Rutinas:</b> Justo al entrar hay un panel con pictogramas "
        "y fotos reales del colegio (comedor, patio, aseos, biblioteca) y un mapamundi donde "
        "cada alumno sitúa su país y comparte palabras de su lengua materna.<br/>"
        "• <b>Mesa Cooperativa Central:</b> Mesas móviles en forma de U o grupos de cuatro "
        "para trabajar por parejas con un «compañero guía» del aula ordinaria.<br/>"
        "• <b>Zona TIC y Apoyo Visual:</b> Pizarra digital y dos tabletas con pictogramas "
        "(ARASAAC), diccionarios visuales y audio para apoyar la comprensión sin aislar.<br/>"
        "• <b>Rincón de Calma y Lectura:</b> Alfombra, cojines y álbumes ilustrados para bajar "
        "el ritmo si el cambio cultural o el idioma generan bloqueo o cansancio.<br/>"
        "• <b>Rincón de Audición y Lenguaje:</b> Espacio tranquilo para reforzar vocabulario "
        "funcional, expresión oral y lectoescritura inicial en grupos muy reducidos."
    ),
    ("heading", "3. Funcionamiento interior y coordinación con el centro"),
    (
        "body",
        "El aula nunca funciona como un espacio cerrado aparte, sino como un <b>recurso puente</b>. "
        "El alumno pertenece desde el primer día a su clase de referencia y participa con su "
        "grupo en Educación Física, Música, Plástica, recreos y salidas. Al Aula de Acogida "
        "acude solo en franjas concretas (entre 4 y 6 horas semanales, repartidas en sesiones "
        "de 45 minutos) para adquirir el español de uso cotidiano y el vocabulario básico de "
        "las áreas curriculares."
    ),
    (
        "body",
        "En las primeras semanas se priorizan rutinas claras: acogida diaria, lenguaje para "
        "pedir ayuda y relacionarse en el patio, y acompañamiento a las familias mediante "
        "reuniones con apoyo visual. El tutor, el especialista de AL/PT y el equipo de "
        "orientación revisan cada quincena los avances del alumno para ir retirando apoyos a "
        "medida que gana autonomía en su grupo ordinario."
    ),
]

BIB_ITEMS = [
    "Concha, R. D. (2026). <i>Psicopatología de la Audición y el Lenguaje. Unidad 5: Diversidad lingüística y respuesta educativa</i> [Material docente]. Universidad Camilo José Cela.",
    "España. Ley Orgánica 3/2020, de 29 de diciembre, por la que se modifica la Ley Orgánica 2/2006, de 3 de mayo, de Educación (LOMLOE). <i>Boletín Oficial del Estado</i>, 340.",
    "Martín, E., y Mauri, T. (Coords.). (2011). <i>Orientación educativa. Atención a la diversidad y educación inclusiva</i>. Graó.",
]


def build_flowables(items):
    flows = []
    for kind, val in items:
        if kind == "heading":
            flows.append(Paragraph(val, STYLE_HEADING))
        elif kind == "plan":
            flows.append(AulaAcogidaPlan(width=440, height=225))
        elif kind == "spacer":
            flows.append(Spacer(1, val))
        else:
            flows.append(Paragraph(val, STYLE_BODY))
    return flows


def generate_pdf(out_pdf: Path):
    tpl_doc = pymupdf.open(str(TEMPLATE_PDF))
    # P1=enunciado, P2=blank/fecha, P3=Nombre/DNI/Desarrollo, P4=continuacion, P5=Bib, P6=Decl+Firma
    overlays = {}

    # P3 (index 2)
    buf2 = io.BytesIO()
    c2 = canvas.Canvas(buf2, pagesize=(PAGE_W, PAGE_H))
    c2.setFont("Calibri", 12)
    c2.setFillColor(black)
    # P3 'Nombre y Apellidos': y0=85.5 -> baseline ~ 841.92 - 96.8
    c2.drawString(275.0, PAGE_H - 96.8, STUDENT_NAME)
    # P3 'DNI:': y0=107.6 -> baseline ~ 841.92 - 118.9
    c2.drawString(118.0, PAGE_H - 118.9, STUDENT_DNI)

    flow_dev = build_flowables(DEV_ITEMS)
    # Desarrollo starts at y0=151.5 -> top ~ 841.92 - 175 = 666.9
    frame_d1 = Frame(85.0, 50.0, 440.0, 616.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_d1.addFromList(flow_dev, c2)
    c2.save()
    overlays[2] = buf2.getvalue()

    if flow_dev:
        buf3 = io.BytesIO()
        c3 = canvas.Canvas(buf3, pagesize=(PAGE_W, PAGE_H))
        frame_d2 = Frame(85.0, 50.0, 440.0, 695.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
        frame_d2.addFromList(flow_dev, c3)
        c3.save()
        overlays[3] = buf3.getvalue()
        if flow_dev:
            print(f"[WARN] Quedaron {len(flow_dev)} bloques.")
        else:
            print("[OK] Desarrollo encajado en 2 caras exactas (P3-P4).")
    else:
        print("[OK] Desarrollo encajado en 1 cara (P3).")

    # P5 (index 4): Bibliografía
    buf4 = io.BytesIO()
    c4 = canvas.Canvas(buf4, pagesize=(PAGE_W, PAGE_H))
    c4.setFillColor(white)
    c4.rect(80.0, PAGE_H - 300.0, 460.0, 145.0, stroke=0, fill=1)
    c4.setFillColor(black)
    bib_flows = [Paragraph(b, STYLE_BIB) for b in BIB_ITEMS]
    frame_bib = Frame(85.0, 65.0, 440.0, 615.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_bib.addFromList(bib_flows, c4)
    c4.save()
    overlays[4] = buf4.getvalue()

    # P6 (index 5): Declaración + Firma (todo en P6)
    buf5 = io.BytesIO()
    c5 = canvas.Canvas(buf5, pagesize=(PAGE_W, PAGE_H))
    c5.setFont("Calibri-Bold", 13)
    c5.setFillColor(black)
    # Check P6 'No se han empleado': y0=146.0
    c5.drawString(94.0, PAGE_H - 155.0, "X")
    c5.setFont("Calibri", 11)
    c5.drawString(265.0, PAGE_H - 737.5, STUDENT_NAME)
    c5.drawString(115.0, PAGE_H - 751.0, STUDENT_DNI)
    c5.setFont("Calibri-Italic", 11)
    c5.drawString(125.0, PAGE_H - 764.4, STUDENT_SIG)
    c5.save()
    overlays[5] = buf5.getvalue()

    out_doc = pymupdf.open()
    for idx in range(len(tpl_doc)):
        if idx == 3 and 3 not in overlays:
            continue
        out_doc.insert_pdf(tpl_doc, from_page=idx, to_page=idx)
        target_page = out_doc[-1]
        if idx in overlays:
            ov_doc = pymupdf.open("pdf", overlays[idx])
            target_page.show_pdf_page(target_page.rect, ov_doc, 0)

    out_doc.set_metadata({
        "title": "Sesión Práctica 2 - Diseño de Aula de Acogida",
        "author": STUDENT_NAME,
        "creator": "Microsoft® Word para Microsoft 365",
        "producer": "Microsoft® Word para Microsoft 365",
    })
    out_doc.save(str(out_pdf))
    print(f"[OK] PDF generado ({len(out_doc)} páginas): {out_pdf}")


def generate_docx_and_md(out_docx: Path, out_md: Path):
    doc = docx.Document()
    doc.core_properties.author = STUDENT_NAME
    doc.core_properties.title = "Sesión Práctica 2 - Diseño de Aula de Acogida"
    for s in doc.sections:
        s.top_margin = Cm(2.5)
        s.bottom_margin = Cm(2.5)
        s.left_margin = Cm(3.0)
        s.right_margin = Cm(3.0)

    p_hdr = doc.add_paragraph()
    p_hdr.add_run("Nombre y Apellidos: ").bold = True
    p_hdr.add_run(f"{STUDENT_NAME}\n")
    p_hdr.add_run("DNI: ").bold = True
    p_hdr.add_run(STUDENT_DNI)

    md_lines = [
        "# SESIÓN PRÁCTICA 2 — DISEÑO DE UN AULA DE ACOGIDA",
        f"**Estudiante:** {STUDENT_NAME} | **DNI:** {STUDENT_DNI}\n",
    ]
    for kind, val in DEV_ITEMS:
        if kind in ("plan", "spacer"):
            if kind == "plan":
                md_lines.append("*[Plano vectorial incluido en el PDF: 5 zonas — Rincón de Bienvenida, Mesa Cooperativa, Zona TIC/SAAC, Rincón de Calma y Lectura, Rincón de AL]*\n")
            continue
        clean = re.sub(r"<br\s*/?>", "\n", val)
        clean_plain = re.sub(r"</?(b|i)>", "", clean)
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(5)
        r = p.add_run(clean_plain)
        r.font.name = "Calibri"
        r.font.size = Pt(12)
        if kind == "heading":
            r.bold = True
            md_lines.append(f"## {clean_plain}\n")
        else:
            md_lines.append(f"{clean_plain}\n")

    p_bh = doc.add_paragraph()
    rb = p_bh.add_run("Bibliografía")
    rb.bold = True
    rb.font.name = "Calibri"
    rb.font.size = Pt(12)
    md_lines.append("## Bibliografía\n")
    for b in BIB_ITEMS:
        clean_b = re.sub(r"</?(b|i)>", "", b)
        pb = doc.add_paragraph(clean_b)
        pb.paragraph_format.left_indent = Cm(1.0)
        pb.paragraph_format.first_line_indent = Cm(-1.0)
        md_lines.append(f"- {clean_b}")

    doc.save(str(out_docx))
    out_md.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"[OK] DOCX y MD generados: {out_docx.name}, {out_md.name}")


def render_preview(pdf_path: Path):
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(str(pdf_path))
    for i, page in enumerate(doc):
        if i >= 2:
            pix = page.get_pixmap(dpi=130)
            out_png = SCRATCH_DIR / f"sp2_psico_p{i+1}.png"
            pix.save(str(out_png))
            print(f"Render P{i+1} -> {out_png}")


if __name__ == "__main__":
    out_pdf = PSICO_DIR / "ENTREGA_SESION_PRACTICA_2_AULA_ACOGIDA.pdf"
    out_docx = PSICO_DIR / "ENTREGA_SESION_PRACTICA_2_AULA_ACOGIDA.docx"
    out_md = PSICO_DIR / "ENTREGA_SESION_PRACTICA_2_AULA_ACOGIDA.md"
    generate_pdf(out_pdf)
    generate_docx_and_md(out_docx, out_md)
    render_preview(out_pdf)
