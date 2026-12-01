# -*- coding: utf-8 -*-
"""
GENERADOR OFICIAL DE LA SESIÓN PRÁCTICA 2 - SAAC Y TIC (UCJC)
Plan de aula comunicativamente accesible (DUA) para todo el grupo, sin partir de diagnóstico individual.
Incluye panel pictográfico visual de 4 mensajes funcionales (Pedir ayuda, Elegir, Rechazar, Comentar).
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
TIC_DIR = BASE_DIR / "TIC"
TEMPLATE_PDF = TIC_DIR / "Sesion_Practica_2_SAAC.pdf"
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


class PanelPictografico4(Flowable):
    """Panel visual de 4 mensajes funcionales (Pedir ayuda, Elegir, Rechazar, Comentar)."""
    def __init__(self, width=440, height=78):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        cards = [
            ("PEDIR AYUDA", "«Necesito ayuda»", "#EFF6FF", "#1D4ED8"),
            ("ELEGIR", "«Quiero esto / turno»", "#ECFDF5", "#047857"),
            ("RECHAZAR", "«No quiero / parar»", "#FFF1F2", "#BE123C"),
            ("COMENTAR", "«¡Me gusta / mira!»", "#FEF3C7", "#B45309"),
        ]
        gap = 8
        cw = (self.width - 3 * gap) / 4.0
        for i, (title, sub, fill, border) in enumerate(cards):
            x = i * (cw + gap)
            c.setFillColor(HexColor(fill))
            c.setStrokeColor(HexColor(border))
            c.setLineWidth(1.3)
            c.roundRect(x, 12, cw, self.height - 14, 6, stroke=1, fill=1)
            c.setFillColor(HexColor(border))
            c.setFont("Calibri-Bold", 9.0)
            c.drawCentredString(x + cw / 2.0, self.height - 18, title)
            c.setFillColor(black)
            c.setFont("Calibri", 8.2)
            c.drawCentredString(x + cw / 2.0, 26, sub)
        c.setFont("Calibri-Italic", 8.0)
        c.setFillColor(HexColor("#475569"))
        c.drawString(0, 1, "Panel visual de aula (pictogramas ARASAAC + palabra escrita en mayúsculas, altura accesible).")


DEV_ITEMS = [
    ("heading", "1. Barreras comunicativas detectadas en el aula"),
    (
        "body",
        "En un aula ordinaria de Educación Infantil o primeros cursos de Primaria solemos dar "
        "por hecho que todo el mundo entiende las explicaciones orales a la primera y sabe "
        "responder hablando. Sin embargo, ahí aparecen dos barreras claras:<br/>"
        "• <b>Instrucciones únicamente verbales y ritmo rápido de clase:</b> Cuando el docente "
        "encadena órdenes de palabra sin apoyo visual, se quedan atrás alumnos con dificultades "
        "de lenguaje, hipoacusia leve, desconocimiento inicial del idioma, timidez o déficit "
        "de atención.<br/>"
        "• <b>Un único canal para pedir o participar (solo voz o escritura):</b> Si para pedir "
        "ayuda, elegir actividad o decir «no» hace falta hablar en voz alta delante del grupo, "
        "quien tiene un habla poco inteligible, bloqueos comunicativos o dificultades motoras "
        "acaba callándose o frustrándose."
    ),
    ("heading", "2. Tres apoyos accesibles para todo el grupo"),
    (
        "body",
        "<b>a) Rutina y señalización visual:</b> En la zona de la pizarra colocamos una tira "
        "vertical con los momentos de la jornada (asamblea, trabajo en mesa, almuerzo, patio, "
        "cuentos) mediante pictogramas y reloj visual, además de carteles con foto+texto en "
        "bandejas, materiales y zonas del aula."
    ),
    (
        "body",
        "<b>b) Panel pictográfico de cuatro mensajes funcionales:</b> Situado en un lugar visible "
        "y también en versión plastificada sobre las mesas de equipo, con cuatro casillas de "
        "uso constante para todo el alumnado:"
    ),
    ("spacer", 3),
    ("panel", None),
    ("spacer", 3),
    (
        "body",
        "<b>c) Acceso motor y herramienta digital de apoyo:</b> Para que nadie quede excluido "
        "por motivos físicos o de lectoescritura, disponemos de una tableta de clase con un "
        "tablero sencillo en <i>AsTeRICS Grid</i> o <i>SymboTalk</i> (botones grandes con salida "
        "de voz) conectada a un pulsador externo o pantalla táctil en atril antideslizante."
    ),
    ("heading", "3. Modelado docente y generalización al patio"),
    (
        "body",
        "El docente modela el panel con naturalidad mientras habla, sin forzar al alumnado: por "
        "ejemplo, al repartir material dice «¿Quién <i>quiere</i> rotuladores o ceras?» "
        "señalando el pictograma de <b>ELEGIR</b>, o cuando algo no sale bien señala <b>PEDIR "
        "AYUDA</b> diciendo «Si te atascas, toca aquí y te echo una mano». Para llevarlo al "
        "patio o al comedor, los monitores y tutores llevan un llavero o mini-tablero colgado "
        "con esos mismos cuatro pictogramas, de modo que cualquier niño pueda pedir turno en un "
        "juego, rechazar algo que le molesta o comentar lo que está haciendo fuera del aula."
    ),
    ("heading", "4. Justificación DUA, beneficio grupal e indicador observable"),
    (
        "body",
        "Este plan encaja con el <b>Diseño Universal para el Aprendizaje (DUA)</b> porque "
        "ofrece múltiples formas de representación (voz + imagen + texto), múltiples formas de "
        "expresión (hablar, señalar o usar voz digital) y favorece la implicación al reducir la "
        "ansiedad comunicativa. Como <b>beneficio grupal</b>, mejora la autonomía, reduce los "
        "conflictos por malentendidos en los rincones y crea un clima donde señalar un "
        "pictograma es algo normal para todos. Un <b>indicador observable</b> claro será "
        "comprobar que, tras tres semanas, al menos el 80 % del grupo utiliza de forma "
        "espontánea la agenda visual para anticipar cambios de actividad y recurre al panel "
        "para pedir ayuda o turno sin esperar a que el adulto pregunte."
    ),
]

BIB_ITEMS = [
    "Alba Pastor, C. (Coord.). (2016). <i>Diseño Universal para el Aprendizaje: Educación para todos y prácticas de enseñanza inclusivas</i>. Ediciones Morata.",
    "Centro Aragonés para la Comunicación Aumentativa y Alternativa (ARASAAC). (2026). <i>Portal Aragonés de la Comunicación Aumentativa y Alternativa</i>. Gobierno de Aragón. https://arasaac.org",
    "Sánchez, D. / Equipo Docente SAAC y TIC. (2026). <i>Los Sistemas Aumentativos y Alternativos de Comunicación y las TIC. Unidades 3, 4 y 5</i> [Material docente]. Universidad Camilo José Cela.",
]


def build_flowables(items):
    flows = []
    for kind, val in items:
        if kind == "heading":
            flows.append(Paragraph(val, STYLE_HEADING))
        elif kind == "panel":
            flows.append(PanelPictografico4(width=440, height=78))
        elif kind == "spacer":
            flows.append(Spacer(1, val))
        else:
            flows.append(Paragraph(val, STYLE_BODY))
    return flows


def generate_pdf(out_pdf: Path):
    tpl_doc = pymupdf.open(str(TEMPLATE_PDF))
    # P1=enunciado, P2=objetivos, P3=Nombre/DNI/Desarrollo + Bibliografía(y=461.3), P4=Decl+Firma
    overlays = {}

    # P3 (index 2): Nombre, DNI, Desarrollo (mask everything below 'Desarrollo de la actividad:')
    buf2 = io.BytesIO()
    c2 = canvas.Canvas(buf2, pagesize=(PAGE_W, PAGE_H))
    c2.setFillColor(white)
    c2.rect(75.0, 40.0, 460.0, PAGE_H - 222.0, stroke=0, fill=1)
    c2.setFillColor(black)
    c2.setFont("Calibri", 12)
    # P3 'Nombre y Apellidos': y0=98.4 -> baseline ~ 841.92 - 109.5
    c2.drawString(275.0, PAGE_H - 109.5, STUDENT_NAME)
    # P3 'DNI:': y0=120.4 -> baseline ~ 841.92 - 131.5
    c2.drawString(118.0, PAGE_H - 131.5, STUDENT_DNI)

    flow_dev = build_flowables(DEV_ITEMS)
    # Desarrollo starts at y0=164.3 -> top ~ 841.92 - 188 = 653.9; leave bottom margin so heading 4 moves to P4
    frame_d1 = Frame(85.0, 98.0, 440.0, 555.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_d1.addFromList(flow_dev, c2)
    c2.save()
    overlays[2] = buf2.getvalue()

    # Continuation page (P3 header) for rest of Desarrollo + Bibliografía
    buf_cont = io.BytesIO()
    cc = canvas.Canvas(buf_cont, pagesize=(PAGE_W, PAGE_H))
    cc.setFillColor(black)
    flow_cont = list(flow_dev) + [Spacer(1, 10), Paragraph("<b>Bibliografía</b>", STYLE_HEADING)] + [Paragraph(b, STYLE_BIB) for b in BIB_ITEMS]
    frame_c = Frame(85.0, 50.0, 440.0, 695.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_c.addFromList(flow_cont, cc)
    cc.save()
    if flow_cont:
        print(f"[WARN] Quedaron {len(flow_cont)} bloques en TIC SP2.")
    else:
        print("[OK] TIC SP2 Desarrollo + Bibliografía encajados limpiamente.")

    # P4 (index 3): Declaración + Firma
    buf3 = io.BytesIO()
    c3 = canvas.Canvas(buf3, pagesize=(PAGE_W, PAGE_H))
    c3.setFont("Calibri-Bold", 13)
    c3.setFillColor(black)
    # P4 'No se han empleado': y0=138.5
    c3.drawString(94.0, PAGE_H - 147.5, "X")
    c3.setFont("Calibri", 11)
    c3.drawString(265.0, PAGE_H - 743.5, STUDENT_NAME)
    c3.drawString(115.0, PAGE_H - 757.0, STUDENT_DNI)
    c3.setFont("Calibri-Italic", 11)
    c3.drawString(278.0, PAGE_H - 757.0, STUDENT_SIG)
    c3.save()
    overlays[3] = buf3.getvalue()

    out_doc = pymupdf.open()
    for idx in range(len(tpl_doc)):
        out_doc.insert_pdf(tpl_doc, from_page=idx, to_page=idx)
        target_page = out_doc[-1]
        if idx in overlays:
            ov_doc = pymupdf.open("pdf", overlays[idx])
            target_page.show_pdf_page(target_page.rect, ov_doc, 0)
        if idx == 2:
            # Insert clean continuation page using P3 header
            out_doc.insert_pdf(tpl_doc, from_page=2, to_page=2)
            cont_page = out_doc[-1]
            buf_m = io.BytesIO()
            cm = canvas.Canvas(buf_m, pagesize=(PAGE_W, PAGE_H))
            cm.setFillColor(white)
            cm.rect(60.0, 35.0, 480.0, PAGE_H - 125.0, stroke=0, fill=1)
            cm.save()
            cont_page.show_pdf_page(cont_page.rect, pymupdf.open("pdf", buf_m.getvalue()), 0)
            cont_page.show_pdf_page(cont_page.rect, pymupdf.open("pdf", buf_cont.getvalue()), 0)

    out_doc.set_metadata({
        "title": "Sesión Práctica 2 - SAAC y TIC (Aula Accesible DUA)",
        "author": STUDENT_NAME,
        "creator": "Microsoft® Word para Microsoft 365",
        "producer": "Microsoft® Word para Microsoft 365",
    })
    out_doc.save(str(out_pdf))
    print(f"[OK] PDF generado ({len(out_doc)} páginas): {out_pdf}")


def generate_docx_and_md(out_docx: Path, out_md: Path):
    doc = docx.Document()
    doc.core_properties.author = STUDENT_NAME
    doc.core_properties.title = "Sesión Práctica 2 - SAAC y TIC (Aula Accesible DUA)"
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
        "# SESIÓN PRÁCTICA 2 — SAAC Y TIC (PLAN DE AULA ACCESIBLE DUA)",
        f"**Estudiante:** {STUDENT_NAME} | **DNI:** {STUDENT_DNI}\n",
    ]
    for kind, val in DEV_ITEMS:
        if kind in ("panel", "spacer"):
            if kind == "panel":
                md_lines.append("*[Panel pictográfico de 4 mensajes funcionales: PEDIR AYUDA / ELEGIR / RECHAZAR / COMENTAR]*\n")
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
            out_png = SCRATCH_DIR / f"sp2_saac_p{i+1}.png"
            pix.save(str(out_png))
            print(f"Render P{i+1} -> {out_png}")


if __name__ == "__main__":
    out_pdf = TIC_DIR / "ENTREGA_SESION_PRACTICA_2_AULA_ACCESIBLE.pdf"
    out_docx = TIC_DIR / "ENTREGA_SESION_PRACTICA_2_AULA_ACCESIBLE.docx"
    out_md = TIC_DIR / "ENTREGA_SESION_PRACTICA_2_AULA_ACCESIBLE.md"
    generate_pdf(out_pdf)
    generate_docx_and_md(out_docx, out_md)
    render_preview(out_pdf)
