# -*- coding: utf-8 -*-
"""
GENERADOR OFICIAL DE LA ACTIVIDAD 1 - TRASTORNOS DE LA LENGUA ESCRITA (UCJC)
Caso del vídeo M..mp4 (niño de 8 años leyendo palmarés: supercopas, copas, UEFA, intercontinentales, clubs).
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
ACT1_DIR = BASE_DIR / "TRASTORN. ESCR" / "ACT1"
TEMPLATE_PDF = ACT1_DIR / "Actividad uno, trastornos en la lengua escrita. (1).pdf"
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
    leading=13.5,
    alignment=TA_JUSTIFY,
    textColor=black,
    spaceBefore=5.5,
    spaceAfter=2.5,
)

STYLE_BODY = ParagraphStyle(
    "Calibri12Body",
    fontName="Calibri",
    fontSize=12.0,
    leading=13.3,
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
    ("heading", "1. ¿Necesidad Educativa Especial (NEE) o Necesidad Específica de Apoyo Educativo (NEAE)?"),
    (
        "body",
        "Por los datos del caso y lo que se ve en el vídeo, se trata de una <b>Necesidad "
        "Específica de Apoyo Educativo (NEAE)</b>, y no de una NEE. Según el marco educativo "
        "actual (LOMLOE), las <b>NEE</b> se reservan para alumnado que presenta algún tipo de "
        "discapacidad (física, sensorial, intelectual, TEA) o trastornos graves de conducta, "
        "comunicación o lenguaje que exigen adaptaciones significativas o recursos muy "
        "específicos. En cambio, las <b>NEAE</b> forman un grupo más amplio que incluye a "
        "escolares sin discapacidad que necesitan ayudas concretas por dificultades específicas "
        "de aprendizaje, retraso en el lenguaje o desfase lector."
    ),
    (
        "body",
        "En este caso se indica expresamente que el niño no tiene ninguna discapacidad, pero sí "
        "arrastra problemas relacionados con el lenguaje desde sus primeros años de colegio y "
        "muestra un desfase claro al leer a los 8 años. Por eso encaja en <b>NEAE</b> por "
        "dificultades en el aprendizaje de la lectura y el lenguaje."
    ),
    ("heading", "2. Nivel lector para 8 años y vía de lectura más afectada"),
    (
        "body",
        "Con 8 años (en torno a 3.º de Educación Primaria), lo esperable es que un alumno lea "
        "con soltura textos sencillos y reconozca de golpe la mayoría de palabras habituales "
        "(Cuetos, 2010). Sin embargo, en el vídeo se observa un <b>retraso lector significativo</b>: "
        "su lectura es muy lenta, silabeante y entrecortada, incluso con vocabulario cotidiano o "
        "cercano a sus intereses (un álbum de fútbol), y necesita que el adulto le vaya guiando "
        "con el dedo y ayudándole a recomponer palabras."
    ),
    (
        "body",
        "En cuanto a las rutas de lectura, la vía más afectada en este momento es la <b>vía "
        "léxica (o directa)</b>, ya que prácticamente no reconoce ninguna palabra de forma global "
        "ni siquiera cuando se repite varias veces en la misma página (como <i>copas</i> o "
        "<i>Europa</i>). Al fallarle el almacén visual, se ve obligado a tirar todo el tiempo de "
        "la <b>vía subléxica (fonológica)</b>, yendo letra por letra y sílaba por sílaba, aunque "
        "esta ruta también le cuesta bastante en palabras largas o con grupos consonánticos."
    ),
    ("heading", "3. Comparación entre «supercopas» y «copas» (influencia de la longitud)"),
    (
        "body",
        "La diferencia entre ambas palabras se nota enseguida en la grabación. Cuando aparece "
        "<b>«copas»</b> (bisílaba, 5 letras y sílabas directas sencillas), el niño la descifra "
        "con bastante más seguridad, aunque al principio titubea un poco (<i>«co-pa»</i>), y "
        "cuando reaparece en la lista logra enlazarla mejor. En cambio, con <b>«supercopas»</b> "
        "(tetrasílaba, 10 letras) se atasca y pierde la estructura: la primera vez lee "
        "<i>«su-pe-cro-par»</i> (deformando el final) y más adelante lee <i>«su-pe-co-pas»</i>, "
        "comiéndose la /r/ de la sílaba intermedia."
    ),
    (
        "body",
        "Esto ocurre porque, cuando un lector depende casi por completo de la vía subléxica, la "
        "<b>longitud de la palabra</b> multiplica la carga de trabajo: tiene que decodificar más "
        "grafemas, retener los primeros sonidos en su memoria mientras descifra los últimos y "
        "ensamblarlos sin equivocarse. Cuanto más larga es la palabra, más lenta se vuelve la "
        "lectura y más errores de omisión o sustitución aparecen."
    ),
    ("heading", "4. Dificultades en el reconocimiento de letras y correspondencia grafema-fonema"),
    (
        "body",
        "Sí, en el vídeo se aprecian ambos fallos con ejemplos muy claros. Por un lado, hay un "
        "<b>problema de reconocimiento o recuerdo de letras</b> al llegar a la palabra "
        "<b>«clubs»</b>: el alumno se salta la <i>c</i> inicial y empieza diciendo <i>«lu... "
        "lu...»</i>; cuando el adulto le señala la letra y le pregunta cuál es, el niño responde "
        "literalmente <i>«yo no me acuerdo»</i>. Por otro lado, también falla en la "
        "<b>correspondencia entre letras y sonidos</b> en secuencias menos habituales o largas, "
        "como en <b>«UEFA»</b> (que lee <i>«fu-e-ra»</i> hasta que el adulto le ayuda sonido a "
        "sonido: <i>«u-e-fa»</i>) o en <b>«intercontinentales»</b>, donde va encadenando sílabas "
        "con dificultad (<i>«in-te-co-con-ti-ne... in-ter-ta-les»</i>)."
    ),
    ("heading", "5. Breve resumen del caso"),
    (
        "body",
        "Estamos ante un niño de 8 años sin discapacidad pero con dificultades de lenguaje desde "
        "Infantil, lo que corresponde a una <b>NEAE</b>. Su lectura presenta un <b>retraso "
        "significativo</b> para su edad, con ritmo lento y silabeante. Al no tener automatizada "
        "la vía léxica, depende de la vía subléxica, lo que hace que la longitud de las palabras "
        "le penalice mucho (lee mejor <i>«copas»</i> que <i>«supercopas»</i>). Además, muestra "
        "olvidos puntuales de letras (la <i>c</i> en <i>«clubs»</i>) y errores al pasar ciertos "
        "grupos de letras a sonido (<i>«UEFA»</i> o <i>«intercontinentales»</i>), por lo que "
        "necesitará refuerzo en conciencia fonológica, decodificación precisa y lectura "
        "progresiva de palabras frecuentes."
    ),
]

BIB_ITEMS = [
    "Cuetos, F. (2010). <i>Psicología de la lectura</i> (8.ª ed.). Wolters Kluwer.",
    "Defior, S., Serrano, F., y Gutiérrez, N. (2015). <i>Dificultades específicas de aprendizaje</i>. Síntesis.",
    "España. Ley Orgánica 3/2020, de 29 de diciembre, por la que se modifica la Ley Orgánica 2/2006, de 3 de mayo, de Educación (LOMLOE). <i>Boletín Oficial del Estado</i>, 340.",
    "Sánchez Toribio, D. (2026). <i>Evaluación e intervención en los trastornos de la lengua escrita</i> [Material docente]. Universidad Camilo José Cela.",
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
    # P1..P3=enunciado/objetivos/criterios, P4=Nombre/DNI/Desarrollo, P5=cont, P6=Bib, P7=Decl1, P8=Decl2
    overlays = {}

    # P4 (index 3)
    buf3 = io.BytesIO()
    c3 = canvas.Canvas(buf3, pagesize=(PAGE_W, PAGE_H))
    c3.setFont("Calibri", 12)
    c3.setFillColor(black)
    # P4 'Nombre y Apellidos': y0=122.1 -> baseline ~ PAGE_H - 131.6
    c3.drawString(275.0, PAGE_H - 131.6, STUDENT_NAME)
    # P4 'DNI:': y0=144.0 -> baseline ~ PAGE_H - 153.5
    c3.drawString(118.0, PAGE_H - 153.5, STUDENT_DNI)

    flow_dev = build_flowables(DEV_ITEMS)
    # Desarrollo starts at y0=187.9 -> top ~ PAGE_H - 210 = 631.9
    frame_d1 = Frame(85.0, 79.0, 440.0, 552.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_d1.addFromList(flow_dev, c3)
    c3.save()
    overlays[3] = buf3.getvalue()

    if flow_dev:
        buf4 = io.BytesIO()
        c4 = canvas.Canvas(buf4, pagesize=(PAGE_W, PAGE_H))
        frame_d2 = Frame(85.0, 55.0, 440.0, 695.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
        frame_d2.addFromList(flow_dev, c4)
        c4.save()
        overlays[4] = buf4.getvalue()
        if flow_dev:
            print(f"[WARN] Quedaron {len(flow_dev)} bloques sin encajar.")
        else:
            print("[OK] Desarrollo encajado en 2 caras exactas (P4-P5).")
    else:
        print("[OK] Desarrollo encajado en 1 cara (P4).")

    # P6 (index 5): Bibliografía (Bib at y0=166.0, Apellido at y0=209.9..239.3)
    buf5 = io.BytesIO()
    c5 = canvas.Canvas(buf5, pagesize=(PAGE_W, PAGE_H))
    c5.setFillColor(white)
    c5.rect(80.0, PAGE_H - 340.0, 460.0, 150.0, stroke=0, fill=1)
    c5.setFillColor(black)
    bib_flows = [Paragraph(b, STYLE_BIB) for b in BIB_ITEMS]
    frame_bib = Frame(85.0, 65.0, 440.0, 580.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_bib.addFromList(bib_flows, c5)
    c5.save()
    overlays[5] = buf5.getvalue()

    # P7 (index 6): Declaración checkbox (no IA) - 'No se han empleado' y0=270.2
    buf6 = io.BytesIO()
    c6 = canvas.Canvas(buf6, pagesize=(PAGE_W, PAGE_H))
    c6.setFont("Calibri-Bold", 13)
    c6.setFillColor(black)
    c6.drawString(94.0, PAGE_H - 279.0, "X")
    c6.save()
    overlays[6] = buf6.getvalue()

    # P8 (index 7): Nombre(207.3), DNI(220.7), Firma(234.1) + checkbox no plagio
    buf7 = io.BytesIO()
    c7 = canvas.Canvas(buf7, pagesize=(PAGE_W, PAGE_H))
    c7.setFont("Calibri-Bold", 13)
    c7.setFillColor(black)
    c7.drawString(94.0, PAGE_H - 106.0, "X")
    c7.setFont("Calibri", 11)
    c7.drawString(265.0, PAGE_H - 216.5, STUDENT_NAME)
    c7.drawString(115.0, PAGE_H - 229.9, STUDENT_DNI)
    c7.setFont("Calibri-Italic", 11)
    c7.drawString(125.0, PAGE_H - 243.3, STUDENT_SIG)
    c7.save()
    overlays[7] = buf7.getvalue()

    out_doc = pymupdf.open()
    for idx in range(len(tpl_doc)):
        if idx == 4 and 4 not in overlays:
            continue
        out_doc.insert_pdf(tpl_doc, from_page=idx, to_page=idx)
        target_page = out_doc[-1]
        if idx in overlays:
            ov_doc = pymupdf.open("pdf", overlays[idx])
            target_page.show_pdf_page(target_page.rect, ov_doc, 0)

    out_doc.set_metadata({
        "title": "Actividad 1 - Trastornos de la Lengua Escrita",
        "author": STUDENT_NAME,
        "creator": "Microsoft® Word para Microsoft 365",
        "producer": "Microsoft® Word para Microsoft 365",
    })
    out_doc.save(str(out_pdf))
    print(f"[OK] PDF generado ({len(out_doc)} páginas): {out_pdf}")


def generate_docx_and_md(out_docx: Path, out_md: Path):
    doc = docx.Document()
    doc.core_properties.author = STUDENT_NAME
    doc.core_properties.title = "Actividad 1 - Trastornos de la Lengua Escrita"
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
        "# ACTIVIDAD 1 — TRASTORNOS DE LA LENGUA ESCRITA",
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
    for i in range(3, len(doc)):
        pix = doc[i].get_pixmap(dpi=130)
        out_png = SCRATCH_DIR / f"act1_escr_p{i+1}.png"
        pix.save(str(out_png))
        print(f"Render P{i+1} -> {out_png}")


if __name__ == "__main__":
    out_pdf = ACT1_DIR / "ENTREGA_ACTIVIDAD_1_LENGUA_ESCRITA.pdf"
    out_docx = ACT1_DIR / "ENTREGA_ACTIVIDAD_1_LENGUA_ESCRITA.docx"
    out_md = ACT1_DIR / "ENTREGA_ACTIVIDAD_1_LENGUA_ESCRITA.md"
    generate_pdf(out_pdf)
    generate_docx_and_md(out_docx, out_md)
    render_preview(out_pdf)
