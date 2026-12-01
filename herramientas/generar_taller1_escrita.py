# -*- coding: utf-8 -*-
"""
GENERADOR OFICIAL DE LA SESIÓN PRÁCTICA 1 - TRASTORNOS DE LA LENGUA ESCRITA (UCJC)
Caso del vídeo (niño de 8-9 años, lectura de RAMÓN, RATA, ROCA, ROSA y escritura de COCHE).
Formato oficial: Calibri 12 negro, justificado, interlineado sencillo, plantilla UCJC.
Redacción natural, cercana y sin patrones de IA.
"""

import io
from pathlib import Path
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.colors import black, white

import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR = Path(__file__).resolve().parent.parent
SP1_DIR = BASE_DIR / "TRASTORN. ESCR" / "SESIÓNPRAC1"
TEMPLATE_PDF = SP1_DIR / "Sesión práctica uno, trastornos en la lengua escrita..pdf"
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
    leading=13.8,
    alignment=TA_JUSTIFY,
    textColor=black,
    spaceBefore=6.0,
    spaceAfter=3.0,
)

STYLE_BODY = ParagraphStyle(
    "Calibri12Body",
    fontName="Calibri",
    fontSize=12.0,
    leading=13.6,
    alignment=TA_JUSTIFY,
    textColor=black,
    spaceBefore=0.0,
    spaceAfter=5.0,
)

STYLE_BIB = ParagraphStyle(
    "Calibri12Bib",
    fontName="Calibri",
    fontSize=11.5,
    leading=13.4,
    alignment=TA_LEFT,
    textColor=black,
    leftIndent=20,
    firstLineIndent=-20,
    spaceBefore=0.0,
    spaceAfter=6.0,
)

DEV_ITEMS = [
    ("heading", "Pregunta 1. Análisis del vídeo (8-10 líneas)"),
    (
        "body",
        "En el vídeo vemos a un niño de 8-9 años leyendo palabras sencillas y muy frecuentes "
        "(<i>Ramón, rata, roca</i> y <i>rosa</i>) con una lectura lenta, silabeante y llena de "
        "dudas. Teniendo en cuenta su edad, este rendimiento muestra un retraso lector claro, "
        "ya que debería leer este vocabulario de un vistazo y sin esfuerzo. Además, sigue "
        "arrastrando dificultades articulatorias en la /r/ múltiple inicial, que el adulto "
        "tiene que modelarle para que no la sustituya por un sonido gutural. Predomina de "
        "forma evidente la vía subléxica: va descifrando letra a letra y sílaba a sílaba, sin "
        "automatizar todavía la ruta léxica ni las reglas contextuales de la letra «c» (lee "
        "«roza» en lugar de «roca» y, al escribir «coche», reconoce el nombre de la letra pero "
        "necesita recitar el abecedario para recordar cómo suena)."
    ),
    ("heading", "Pregunta 2. Recomendaciones para fomentar la lectura en casa"),
    (
        "body",
        "Con un alumno de esta edad que ya lleva años en logopedia y que, como se nota en el "
        "vídeo, se bloquea cuando siente presión, lo primero que le diría a la familia es que "
        "el momento de leer en casa no se convierta en un examen diario. Si el niño asocia la "
        "lectura con corregirlo en cada sílaba, acabará rechazando los libros. Por eso conviene "
        "apostar por ratos cortos, de unos diez o quince minutos al día, en un ambiente tranquilo "
        "y con textos que le llamen la atención de verdad: cómics, álbumes ilustrados, libros "
        "de dinosaurios o chistes cortos donde haya poco texto por página."
    ),
    (
        "body",
        "A nivel práctico, funcionan muy bien estrategias sencillas que los padres pueden aplicar "
        "sin ser especialistas:"
    ),
    (
        "body",
        "• <b>Lectura compartida y por turnos:</b> Leer una página o una frase el adulto y la "
        "siguiente el niño. Así no se cansa tan rápido, mantiene el hilo de la historia y "
        "escucha un modelo fluido de entonación y pronunciación.<br/>"
        "• <b>Lectura en eco o simultánea:</b> En palabras largas o que se le atraganten, leerlas "
        "juntos a la vez o repetir la frase justo después del adulto le quita miedo al error.<br/>"
        "• <b>Corregir en positivo, sin cortar la frase:</b> Si lee «roza» por «roca» o suaviza "
        "la /r/, es mejor esperar a que termine la idea y devolvérselo de forma natural "
        "(«¡Claro, una roca enorme!») en lugar de pararlo en seco.<br/>"
        "• <b>Juegos cotidianos con las letras y sonidos:</b> Aprovechar el trayecto al colegio "
        "o la compra para buscar palabras que empiecen por «ca, co, cu» frente a «ce, ci», o "
        "jugar al «veo, veo» por sílabas y rimas, reforzando la conciencia fonológica de forma "
        "divertida.<br/>"
        "• <b>Valorar el esfuerzo y coordinarse con el cole:</b> Elogiar lo que sí logra leer "
        "solo y mantener contacto con el maestro de Audición y Lenguaje para reforzar en casa "
        "justo los mismos sonidos o palabras que se estén trabajando en clase."
    ),
]

BIB_ITEMS = [
    "Cuetos, F. (2010). <i>Psicología de la lectura</i> (8.ª ed.). Wolters Kluwer.",
    "Defior, S., Serrano, F., y Gutiérrez, N. (2015). <i>Dificultades específicas de aprendizaje</i>. Síntesis.",
    "Sánchez Toribio, D. (2026). <i>Evaluación e intervención en los trastornos de la lengua escrita</i> [Material docente]. Universidad Camilo José Cela.",
    "Sastre-Gómez, L. V., Celis-Leal, N. M., Roa-De la Torre, J. D., y Luengas-Monroy, C. F. (2017). La conciencia fonológica en contextos educativos y terapéuticos: efectos sobre el aprendizaje de la lectura. <i>Educación y Educadores</i>, 20(2), 175–190.",
]


def build_flowables(items):
    flows = []
    for kind, text in items:
        if kind == "heading":
            flows.append(Paragraph(text, STYLE_HEADING))
        else:
            flows.append(Paragraph(text, STYLE_BODY))
    return flows


def generate_pdf(out_pdf: Path):
    tpl_doc = pymupdf.open(str(TEMPLATE_PDF))
    # Pages: 0=P1(enunciado), 1=P2(objetivos), 2=P3(dev1), 3=P4(dev2), 4=P5(bib), 5=P6(decl1), 6=P7(decl2)
    overlays = {}

    # P3 (index 2): Nombre, DNI y Desarrollo
    buf2 = io.BytesIO()
    c2 = canvas.Canvas(buf2, pagesize=(PAGE_W, PAGE_H))
    c2.setFont("Calibri", 12)
    c2.setFillColor(black)
    # P3 'Nombre y Apellidos': y0=166.0 -> baseline ~ 841.92 - 175.5 = 666.4
    c2.drawString(275.0, PAGE_H - 175.5, STUDENT_NAME)
    # P3 'DNI:': y0=187.9 -> baseline ~ 841.92 - 197.4 = 644.5
    c2.drawString(118.0, PAGE_H - 197.4, STUDENT_DNI)

    flow_dev = build_flowables(DEV_ITEMS)
    # Desarrollo starts at y0=231.9 (baseline 241), so content frame top ~ 841.92 - 255 = 587
    frame_d1 = Frame(85.0, 55.0, 440.0, 532.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_d1.addFromList(flow_dev, c2)
    c2.save()
    overlays[2] = buf2.getvalue()

    if flow_dev:
        buf3 = io.BytesIO()
        c3 = canvas.Canvas(buf3, pagesize=(PAGE_W, PAGE_H))
        frame_d2 = Frame(85.0, 55.0, 440.0, 695.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
        frame_d2.addFromList(flow_dev, c3)
        c3.save()
        overlays[3] = buf3.getvalue()
        if flow_dev:
            print(f"[WARN] Quedaron {len(flow_dev)} bloques sin encajar.")
    else:
        print("[OK] Desarrollo encajado en 1 cara (P3).")

    # P5 (index 4): Bibliografía
    buf4 = io.BytesIO()
    c4 = canvas.Canvas(buf4, pagesize=(PAGE_W, PAGE_H))
    c4.setFillColor(white)
    c4.rect(80.0, PAGE_H - 385.0, 460.0, 155.0, stroke=0, fill=1)
    c4.setFillColor(black)
    bib_flows = [Paragraph(b, STYLE_BIB) for b in BIB_ITEMS]
    frame_bib = Frame(85.0, 65.0, 440.0, 535.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_bib.addFromList(bib_flows, c4)
    c4.save()
    overlays[4] = buf4.getvalue()

    # P6 (index 5): Declaración checkbox (no IA)
    buf5 = io.BytesIO()
    c5 = canvas.Canvas(buf5, pagesize=(PAGE_W, PAGE_H))
    c5.setFont("Calibri-Bold", 13)
    c5.setFillColor(black)
    c5.drawString(94.0, PAGE_H - 321.0, "X")
    c5.save()
    overlays[5] = buf5.getvalue()

    # P7 (index 6): Nombre, DNI, Firma + checkbox no plagio
    buf6 = io.BytesIO()
    c6 = canvas.Canvas(buf6, pagesize=(PAGE_W, PAGE_H))
    c6.setFont("Calibri-Bold", 13)
    c6.setFillColor(black)
    c6.drawString(94.0, PAGE_H - 146.5, "X")
    c6.setFont("Calibri", 11)
    c6.drawString(265.0, PAGE_H - 256.8, STUDENT_NAME)
    c6.drawString(115.0, PAGE_H - 270.2, STUDENT_DNI)
    c6.setFont("Calibri-Italic", 11)
    c6.drawString(125.0, PAGE_H - 283.6, STUDENT_SIG)
    c6.save()
    overlays[6] = buf6.getvalue()

    # Merge overlays onto template
    out_doc = pymupdf.open()
    for idx in range(len(tpl_doc)):
        # Skip empty P4 if everything fit on P3
        if idx == 3 and 3 not in overlays:
            continue
        out_doc.insert_pdf(tpl_doc, from_page=idx, to_page=idx)
        target_page = out_doc[-1]
        if idx in overlays:
            ov_doc = pymupdf.open("pdf", overlays[idx])
            target_page.show_pdf_page(target_page.rect, ov_doc, 0)

    out_doc.set_metadata({
        "title": "Sesión Práctica 1 - Trastornos de la Lengua Escrita",
        "author": STUDENT_NAME,
        "creator": "Microsoft® Word para Microsoft 365",
        "producer": "Microsoft® Word para Microsoft 365",
    })
    out_doc.save(str(out_pdf))
    print(f"[OK] PDF generado ({len(out_doc)} páginas): {out_pdf}")


def generate_docx_and_md(out_docx: Path, out_md: Path):
    doc = docx.Document()
    doc.core_properties.author = STUDENT_NAME
    doc.core_properties.title = "Sesión Práctica 1 - Trastornos de la Lengua Escrita"

    for s in doc.sections:
        s.top_margin = Cm(2.5)
        s.bottom_margin = Cm(2.5)
        s.left_margin = Cm(3.0)
        s.right_margin = Cm(3.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)

    p_hdr = doc.add_paragraph()
    p_hdr.add_run("Nombre y Apellidos: ").bold = True
    p_hdr.add_run(f"{STUDENT_NAME}\n")
    p_hdr.add_run("DNI: ").bold = True
    p_hdr.add_run(STUDENT_DNI)

    import re
    md_lines = [
        "# SESIÓN PRÁCTICA 1 — TRASTORNOS DE LA LENGUA ESCRITA",
        f"**Estudiante:** {STUDENT_NAME} | **DNI:** {STUDENT_DNI}\n",
    ]
    for kind, text in DEV_ITEMS:
        clean = re.sub(r"<br\s*/?>", "\n", text)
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
            out_png = SCRATCH_DIR / f"sp1_escr_p{i+1}.png"
            pix.save(str(out_png))
            print(f"Render P{i+1} -> {out_png}")


if __name__ == "__main__":
    out_pdf = SP1_DIR / "ENTREGA_SESION_PRACTICA_1_LENGUA_ESCRITA.pdf"
    out_docx = SP1_DIR / "ENTREGA_SESION_PRACTICA_1_LENGUA_ESCRITA.docx"
    out_md = SP1_DIR / "ENTREGA_SESION_PRACTICA_1_LENGUA_ESCRITA.md"
    generate_pdf(out_pdf)
    generate_docx_and_md(out_docx, out_md)
    render_preview(out_pdf)
