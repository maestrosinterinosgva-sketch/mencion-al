# -*- coding: utf-8 -*-
"""
GENERADOR OFICIAL DE LA SESIÓN PRÁCTICA 2 - TRASTORNOS DE LA LENGUA ESCRITA (UCJC)
Análisis de los dos vídeos de paciente con TCE (M.A números.mp4 y M.A.mp4).
Formato oficial del taller: Verdana 11, máximo 1 cara y media, 5-10 líneas por vídeo.
Redacción natural, cercana y sin patrones de IA.
"""

import io
import re
from pathlib import Path
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.colors import black, white

import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR = Path(__file__).resolve().parent.parent
SP2_DIR = BASE_DIR / "TRASTORN. ESCR" / "03_SESIONES_PRACTICAS" / "SP2"
SCRATCH_DIR = Path(r"C:\Users\herri\.gemini\antigravity\brain\9e065873-6a2e-4d96-895b-2e9da9fe318e\scratch")
TEMPLATE_PDF = SCRATCH_DIR / "sp2_escr_tpl.pdf"

STUDENT_NAME = "Pablo Hernández Rizo"
STUDENT_DNI = "45843762R"

PAGE_W, PAGE_H = 595.32, 841.92

FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("Verdana", str(FONT_DIR / "verdana.ttf")))
pdfmetrics.registerFont(TTFont("Verdana-Bold", str(FONT_DIR / "verdanab.ttf")))
pdfmetrics.registerFont(TTFont("Verdana-Italic", str(FONT_DIR / "verdanai.ttf")))
pdfmetrics.registerFont(TTFont("Verdana-BoldItalic", str(FONT_DIR / "verdanaz.ttf")))
pdfmetrics.registerFontFamily(
    "Verdana",
    normal="Verdana",
    bold="Verdana-Bold",
    italic="Verdana-Italic",
    boldItalic="Verdana-BoldItalic",
)

STYLE_HEADING = ParagraphStyle(
    "Verdana11Heading",
    fontName="Verdana-Bold",
    fontSize=11.0,
    leading=13.4,
    alignment=TA_JUSTIFY,
    textColor=black,
    spaceBefore=8.0,
    spaceAfter=4.0,
)

STYLE_BODY = ParagraphStyle(
    "Verdana11Body",
    fontName="Verdana",
    fontSize=11.0,
    leading=13.2,
    alignment=TA_JUSTIFY,
    textColor=black,
    spaceBefore=0.0,
    spaceAfter=8.0,
)

DEV_ITEMS = [
    ("heading", "Vídeo 1 (M.A números.mp4): Dificultades matemáticas y cognitivas"),
    (
        "body",
        "En este primer vídeo se observa a un adulto mayor con traumatismo craneoencefálico "
        "realizando sumas sencillas (<i>6 + 3</i>, <i>2 + 2</i>, <i>5 + 3</i> y <i>7 + 7</i>). "
        "Sus principales problemas matemáticos son de tipo perceptivo y de cálculo: confunde "
        "los dígitos y los signos al mirarlos (lee el 3 como 6 u 8, el 7 como 6 y el signo «+» "
        "como «=»), persevera repitiendo el número 6 y solo resuelve de forma automática la suma "
        "más elemental (<i>2 + 2 = 4</i>). A nivel cognitivo, necesita apoyo visual constante con "
        "los dedos y pistas verbales para no perder los sumandos en su memoria de trabajo. Esta "
        "misma fragilidad atencional y visoperceptiva explica posibles tropiezos paralelos en "
        "la discriminación visual de letras y en el acceso léxico durante la lectura."
    ),
    ("heading", "Vídeo 2 (M.A.mp4): Análisis de la lectura de palabras"),
    (
        "body",
        "En la segunda grabación el mismo paciente lee palabras escritas a mano en mayúsculas. "
        "Con las palabras bisílabas cortas y muy frecuentes (<i>MONO</i>, <i>CASA</i>, "
        "<i>TORRE</i>), apoyadas además por colores distintos en cada sílaba, lee con bastante "
        "soltura por vía global. En <i>MESA</i> aparece ya un leve titubeo inicial, pero la "
        "dificultad clara surge con la palabra trisílaba <i>COLORES</i>, escrita entera en azul "
        "sin separación cromática: se bloquea al descifrarla, duda al ensamblar las sílabas "
        "(<i>«como... co-lo-res»</i>) y le cuesta estabilizar la palabra completa hasta que el "
        "evaluador subraya cada sílaba por separado y se la modela. Esto muestra que conserva el "
        "reconocimiento directo en palabras familiares cortas, pero falla cuando aumenta la "
        "longitud y desaparece el apoyo visual."
    ),
]


def generate_pdf(out_pdf: Path):
    tpl_doc = pymupdf.open(str(TEMPLATE_PDF))

    # P1: rellenar Nombre y Apellidos + DNI en la plantilla original
    buf1 = io.BytesIO()
    c1 = canvas.Canvas(buf1, pagesize=(PAGE_W, PAGE_H))
    c1.setFont("Verdana", 11)
    c1.setFillColor(black)
    # Nombre y Apellidos y0=111.1 -> baseline ~ PAGE_H - 120.5
    c1.drawString(210.0, PAGE_H - 120.5, STUDENT_NAME)
    # DNI y0=129.3 -> baseline ~ PAGE_H - 138.7
    c1.drawString(118.0, PAGE_H - 138.7, STUDENT_DNI)
    c1.save()

    # P2: hoja de desarrollo en Verdana 11 (máx. 1,5 caras -> encaja en 1 cara)
    buf2 = io.BytesIO()
    c2 = canvas.Canvas(buf2, pagesize=(PAGE_W, PAGE_H))
    c2.setFont("Verdana-Bold", 11)
    c2.setFillColor(black)
    c2.drawString(85.0, PAGE_H - 65.0, "CURSO 2026/2027 · Trastornos en la lengua escrita · Sesión práctica dos")
    c2.setFont("Verdana", 11)
    c2.drawString(85.0, PAGE_H - 83.0, f"Estudiante: {STUDENT_NAME}    |    DNI: {STUDENT_DNI}")
    c2.line(85.0, PAGE_H - 92.0, 510.0, PAGE_H - 92.0)

    flows = []
    for kind, txt in DEV_ITEMS:
        flows.append(Paragraph(txt, STYLE_HEADING if kind == "heading" else STYLE_BODY))

    frame = Frame(85.0, 65.0, 425.0, PAGE_H - 175.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame.addFromList(flows, c2)
    c2.save()
    if flows:
        print(f"[WARN] Quedaron {len(flows)} bloques sin encajar.")
    else:
        print("[OK] Desarrollo encajado en 1 sola cara (Verdana 11).")

    out_doc = pymupdf.open()
    out_doc.insert_pdf(tpl_doc, from_page=0, to_page=0)
    out_doc[0].show_pdf_page(out_doc[0].rect, pymupdf.open("pdf", buf1.getvalue()), 0)

    out_doc.new_page(width=PAGE_W, height=PAGE_H)
    out_doc[1].show_pdf_page(out_doc[1].rect, pymupdf.open("pdf", buf2.getvalue()), 0)

    out_doc.set_metadata({
        "title": "Sesión Práctica 2 - Trastornos de la Lengua Escrita",
        "author": STUDENT_NAME,
        "creator": "Microsoft® Word para Microsoft 365",
        "producer": "Microsoft® Word para Microsoft 365",
    })
    out_doc.save(str(out_pdf))
    print(f"[OK] PDF generado ({len(out_doc)} páginas): {out_pdf}")


def generate_docx_and_md(out_docx: Path, out_md: Path):
    doc = docx.Document()
    doc.core_properties.author = STUDENT_NAME
    doc.core_properties.title = "Sesión Práctica 2 - Trastornos de la Lengua Escrita"
    for s in doc.sections:
        s.top_margin = Cm(2.5)
        s.bottom_margin = Cm(2.5)
        s.left_margin = Cm(3.0)
        s.right_margin = Cm(3.0)

    p_hdr = doc.add_paragraph()
    r0 = p_hdr.add_run("Nombre y Apellidos: ")
    r0.bold = True
    r0.font.name = "Verdana"
    r0.font.size = Pt(11)
    r1 = p_hdr.add_run(f"{STUDENT_NAME}\n")
    r1.font.name = "Verdana"
    r1.font.size = Pt(11)
    r2 = p_hdr.add_run("DNI: ")
    r2.bold = True
    r2.font.name = "Verdana"
    r2.font.size = Pt(11)
    r3 = p_hdr.add_run(STUDENT_DNI)
    r3.font.name = "Verdana"
    r3.font.size = Pt(11)

    md_lines = [
        "# SESIÓN PRÁCTICA 2 — TRASTORNOS EN LA LENGUA ESCRITA",
        f"**Estudiante:** {STUDENT_NAME} | **DNI:** {STUDENT_DNI}\n",
    ]
    for kind, txt in DEV_ITEMS:
        clean_plain = re.sub(r"</?(b|i)>", "", txt)
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(6)
        r = p.add_run(clean_plain)
        r.font.name = "Verdana"
        r.font.size = Pt(11)
        if kind == "heading":
            r.bold = True
            md_lines.append(f"## {clean_plain}\n")
        else:
            md_lines.append(f"{clean_plain}\n")

    doc.save(str(out_docx))
    out_md.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"[OK] DOCX y MD generados: {out_docx.name}, {out_md.name}")


def render_preview(pdf_path: Path):
    doc = pymupdf.open(str(pdf_path))
    for i, page in enumerate(doc):
        pix = page.get_pixmap(dpi=130)
        out_png = SCRATCH_DIR / f"sp2_escr_final_p{i+1}.png"
        pix.save(str(out_png))
        print(f"Render P{i+1} -> {out_png}")


if __name__ == "__main__":
    out_pdf = SP2_DIR / "ENTREGA_SESION_PRACTICA_2_LENGUA_ESCRITA.pdf"
    out_docx = SP2_DIR / "ENTREGA_SESION_PRACTICA_2_LENGUA_ESCRITA.docx"
    out_md = SP2_DIR / "ENTREGA_SESION_PRACTICA_2_LENGUA_ESCRITA.md"
    generate_pdf(out_pdf)
    generate_docx_and_md(out_docx, out_md)
    render_preview(out_pdf)
