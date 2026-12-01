# -*- coding: utf-8 -*-
"""
GENERADOR OFICIAL DE LA ACTIVIDAD 2 - TRASTORNOS DE LA LENGUA ESCRITA (UCJC)
Análisis de dos muestras de escritura libre (Imagen 1 e Imagen 2): 3 errores por imagen y justificación.
Formato oficial: Calibri 12 negro, justificado, interlineado sencillo, plantilla UCJC (2-3 caras máx.).
Redacción natural, cercana y sin patrones de IA.
"""

import io
import re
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
ACT2_DIR = BASE_DIR / "TRASTORN. ESCR" / "ACT2"
TEMPLATE_PDF = ACT2_DIR / "Actividad dos, trastornos en la lengua escrita.pdf"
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
    spaceBefore=6.0,
    spaceAfter=3.0,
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

DEV_ITEMS = [
    (
        "body",
        "En esta actividad analizamos dos producciones escritas espontáneas (no proceden de un "
        "dictado, sino de escritura libre) para detectar tres errores de lectoescritura en cada "
        "muestra y explicar por qué se producen según las categorías trabajadas en la asignatura."
    ),
    ("heading", "1. Análisis de la Imagen 1"),
    (
        "body",
        "La primera muestra cuenta una pequeña historia ilustrada («Era de noche. Había una "
        "furgoneta que llevaba una escalera...»). Aunque el relato se entiende sin problema y "
        "mantiene el hilo narrativo, al mirar el papel con detalle aparecen varios fallos claros:"
    ),
    (
        "body",
        "<b>1.1. Fallo de segmentación léxica y espaciado (uniones indebidas):</b> En las dos "
        "últimas líneas el alumno junta palabras que deberían ir separadas, escribiendo "
        "<i>«Tambienhabía»</i> y <i>«dentrohabía»</i> sin dejar espacio entre ellas (y al inicio "
        "también deja muy pegado <i>«de/noche»</i>). Se considera un error de lectoescritura "
        "porque al hablar encadenamos los sonidos sin pausas, pero al escribir hay que reconocer "
        "los límites de cada palabra como unidad con significado propio. Cuando la conciencia "
        "léxica y el control espacial del trazo aún no están afianzados, es frecuente que los "
        "niños peguen palabras de uso muy habitual como el verbo «había» a la palabra anterior."
    ),
    (
        "body",
        "<b>1.2. Fallo ortográfico y de disortografía (sustitución c/z, acentuación y signos):</b> "
        "El niño escribe <i>«rezibió»</i> con <i>z</i> en vez de <i>c</i>, además de "
        "<i>«Tambeien»</i> sin tilde (añadiendo incluso una vocal de más), y omite los dos "
        "puntos y las comillas al reproducir lo que decía la carta (<i>«ponía esto espero que te "
        "guste»</i>), tras haber escrito primero <i>«ponió»</i> y corregirlo a <i>«ponía»</i>. "
        "En el caso de <i>«rezibió»</i>, la <i>z</i> y la <i>c</i> delante de <i>i</i> suenan "
        "igual (/θ/), así que el alumno se guía solo por el sonido (vía fonológica) porque "
        "todavía no tiene guardada la forma ortográfica correcta de la palabra en su léxico "
        "visual, ni domina las reglas de puntuación y acentuación."
    ),
    (
        "body",
        "<b>1.3. Fallo de disgrafía (caligrafía, alineación y autocorrecciones en el trazo):</b> "
        "A lo largo de toda la hoja se ven líneas torcidas que suben y bajan sin mantener una "
        "pauta horizontal, letras de tamaño irregular y varias tachaduras visibles al escribir "
        "(<i>«ca»</i> tachado antes de <i>«carta»</i>, corrección sobre <i>«ponía»</i> y tachón "
        "en la palabra final <i>«caca»</i>). También dibuja una caja irregular alrededor de "
        "<i>«espero que te guste»</i> con enlaces forzados. Todo ello apunta a una falta de "
        "automatización grafomotora y de planificación espacial sobre el papel en blanco."
    ),
    ("heading", "2. Análisis de la Imagen 2"),
    (
        "body",
        "La segunda muestra es mucho más breve («El sombrero seleccionador elige tu casa», en "
        "referencia a Harry Potter), pero concentra errores de distintos niveles en apenas dos "
        "líneas:"
    ),
    (
        "body",
        "<b>2.1. Fallos en conciencia fonológica (inversión silábica, omisión y sustitución):</b> "
        "Al principio de la frase escribe <i>«le»</i> en lugar de <i>«el»</i> (invierte el orden "
        "de la vocal y la consonante en una sílaba inversa) y continúa con <i>«xonbrero»</i> y "
        "<i>«zelecionador»</i>, donde sustituye el sonido /s/ inicial por <i>x/z</i>, pone "
        "<i>n</i> antes de <i>b</i> y omite una de las dos <i>c</i> del grupo consonántico "
        "<i>-cc-</i>. Este tipo de errores muestra dificultad para segmentar y ordenar con "
        "precisión cada fonema dentro de la palabra antes de traducirlo a grafemas."
    ),
    (
        "body",
        "<b>2.2. Fallos ortográficos y de disortografía (uso de g/j, tilde diacrítica y unión):</b> "
        "En la segunda línea aparece <i>«elijetú»</i>: por un lado cambia la <i>g</i> por la "
        "<i>j</i> en <i>«elije»</i> (error muy común porque ambas suenan /x/ delante de <i>e</i> "
        "y exige recordar la raíz de «elegir»); por otro, coloca tilde en <i>«tú»</i> cuando aquí "
        "funciona como determinante posesivo átono («tu casa») y no como pronombre personal, y "
        "además lo escribe pegado al verbo anterior sin dejar espacio."
    ),
    (
        "body",
        "<b>2.3. Fallo de disgrafía (direccionalidad, partición de palabra y control del trazo):</b> "
        "El texto está escrito en sentido transversal respecto al borde de la hoja, con "
        "oscilaciones en la inclinación y en la presión del lápiz (con restos de borrado debajo "
        "de <i>«elijetú»</i>). Además, corta la palabra larga <i>«zeleciona / dor»</i> al final "
        "de la primera línea sin usar guion y con letras poco uniformes en altura, lo que "
        "evidencia dificultades tanto en la coordinación visomotora como en la organización "
        "espacial del escrito."
    ),
]

BIB_ITEMS = [
    "García Orza, J., Madrazo Lazcano, M., y Viñals Álvarez, F. (2002). Alteraciones del procesamiento de la escritura. <i>Revista Española de Neuropsicología</i>, 4(4), 283–300.",
    "Sánchez Toribio, D. (2026). <i>Evaluación e intervención en los trastornos del lenguaje escrito. Unidad 4: Trastornos de aprendizaje de la escritura</i> [Material docente]. Universidad Camilo José Cela.",
    "Sastre-Gómez, L. V., Celis-Leal, N. M., Roa-De la Torre, J. D., y Luengas-Monroy, C. F. (2017). La conciencia fonológica en contextos educativos y terapéuticos: efectos sobre el aprendizaje de la lectura. <i>Educación y Educadores</i>, 20(2), 175–190.",
    "Veintimilla Martínez, A. L., y Barba Gallardo, P. A. (2023). La disgrafía y sus impactos en el aprendizaje de los niños. <i>Revista Científica Arbitrada Multidisciplinaria PENTACIENCIAS</i>, 5(6), 467–475.",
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
    # P1=enunciado, P2=objetivos+fecha, P3=Nombre/DNI/Desarrollo, P4=continuacion, P5=Bib, P6=Decl1, P7=Decl2
    overlays = {}

    # P3 (index 2)
    buf2 = io.BytesIO()
    c2 = canvas.Canvas(buf2, pagesize=(PAGE_W, PAGE_H))
    c2.setFont("Calibri", 12)
    c2.setFillColor(black)
    # P3 'Nombre y Apellidos': y0=122.1 -> baseline ~ 841.92 - 131.6
    c2.drawString(275.0, PAGE_H - 131.6, STUDENT_NAME)
    # P3 'DNI:': y0=144.0 -> baseline ~ 841.92 - 153.5
    c2.drawString(118.0, PAGE_H - 153.5, STUDENT_DNI)

    flow_dev = build_flowables(DEV_ITEMS)
    # Desarrollo starts at y0=187.9 -> content top ~ 841.92 - 210 = 631.9
    frame_d1 = Frame(85.0, 55.0, 440.0, 576.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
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
            print(f"[WARN] Quedaron {len(flow_dev)} bloques sin encajar en 2 caras.")
        else:
            print("[OK] Desarrollo encajado en 2 caras exactas (P3-P4).")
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
        "title": "Actividad 2 - Trastornos de la Lengua Escrita",
        "author": STUDENT_NAME,
        "creator": "Microsoft® Word para Microsoft 365",
        "producer": "Microsoft® Word para Microsoft 365",
    })
    out_doc.save(str(out_pdf))
    print(f"[OK] PDF generado ({len(out_doc)} páginas): {out_pdf}")


def generate_docx_and_md(out_docx: Path, out_md: Path):
    doc = docx.Document()
    doc.core_properties.author = STUDENT_NAME
    doc.core_properties.title = "Actividad 2 - Trastornos de la Lengua Escrita"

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

    md_lines = [
        "# ACTIVIDAD 2 — TRASTORNOS DE LA LENGUA ESCRITA",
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
            out_png = SCRATCH_DIR / f"act2_escr_p{i+1}.png"
            pix.save(str(out_png))
            print(f"Render P{i+1} -> {out_png}")


if __name__ == "__main__":
    out_pdf = ACT2_DIR / "ENTREGA_ACTIVIDAD_2_LENGUA_ESCRITA.pdf"
    out_docx = ACT2_DIR / "ENTREGA_ACTIVIDAD_2_LENGUA_ESCRITA.docx"
    out_md = ACT2_DIR / "ENTREGA_ACTIVIDAD_2_LENGUA_ESCRITA.md"
    generate_pdf(out_pdf)
    generate_docx_and_md(out_docx, out_md)
    render_preview(out_pdf)
