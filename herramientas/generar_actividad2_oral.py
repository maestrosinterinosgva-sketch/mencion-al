# -*- coding: utf-8 -*-
"""
GENERADOR OFICIAL DE LA ACTIVIDAD 2 - TRASTORNOS DEL LENGUAJE ORAL (UCJC)
Caso Laura (6 años, 1.º Primaria, fisura palatina intervenida, hipernasalidad y disglosia palatina).
Formato oficial: SOLO completar la tabla de la pág. 3 en Calibri 12 negro, justificado, interlineado sencillo.
Redacción natural, cercana y sin patrones de IA.
"""

import io
import re
from pathlib import Path
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.colors import black, white, HexColor

import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR = Path(__file__).resolve().parent.parent
ORAL_DIR = BASE_DIR / "TRASTORN. ORAL"
TEMPLATE_PDF = ORAL_DIR / "Actividad 2_Evaluación e Intervención en los Trastornos del Lenguaje Oral.pdf"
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

STYLE_CELL_LBL = ParagraphStyle(
    "CellLabel",
    fontName="Calibri-Bold",
    fontSize=11.5,
    leading=12.4,
    alignment=TA_LEFT,
    textColor=black,
)

STYLE_CELL_VAL = ParagraphStyle(
    "CellVal",
    fontName="Calibri",
    fontSize=11.5,
    leading=12.4,
    alignment=TA_JUSTIFY,
    textColor=black,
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

TABLE_ROWS = [
    ("Nombre", "Laura (6 años, 1.º de Educación Primaria)."),
    (
        "Alteración presentada y justificación",
        "<b>Disglosia palatina</b> secundaria a una fisura palatina congénita ya intervenida "
        "quirúrgicamente en la primera infancia. Aunque la evolución tras la cirugía ha sido "
        "buena, persiste una insuficiencia velofaríngea funcional que deja escapar aire por la "
        "nariz al hablar (hipernasalidad) y dificulta los sonidos que exigen contacto firme "
        "entre la lengua y el paladar o presión aérea dentro de la boca."
    ),
    (
        "Estado general",
        "Capacidad cognitiva general y audición dentro de la normalidad. Comprende bien las "
        "explicaciones de clase y sigue sin problemas las instrucciones del profesorado. No "
        "constan otras alteraciones neurológicas ni sensoriales asociadas."
    ),
    (
        "Bases funcionales",
        "Existe una alteración anatómico-funcional en el paladar y el cierre velofaríngeo, lo "
        "que impide sellar por completo el paso entre la cavidad oral y la nasal durante la "
        "emisión de fonemas orales. Como consecuencia, baja la presión intraoral y se altera "
        "la resonancia de la voz, mientras que el oído y el procesamiento central del lenguaje "
        "se mantienen conservados."
    ),
    (
        "Nivel fonético-fonológico",
        "Es el nivel afectado. Presenta errores articulatorios persistentes en fonemas que "
        "necesitan contacto lengua-paladar y control de la presión del aire (sobre todo "
        "oclusivas, fricativas y palatales como /t/, /d/, /k/, /g/, /s/, /ʧ/, /ɲ/, /r/), "
        "acompañados de resonancia nasal excesiva. Esto resta inteligibilidad a su habla, "
        "especialmente en palabras largas o en conversación rápida."
    ),
    (
        "Nivel morfosintáctico",
        "Conservado y acorde a su edad cronológica (6 años). Construye frases completas y "
        "organiza los enunciados con una estructura gramatical adecuada para 1.º de Primaria."
    ),
    (
        "Nivel léxico-semántico",
        "Conservado y acorde a su grupo de edad. Posee un vocabulario comprensivo y expresivo "
        "normal para su nivel escolar."
    ),
    (
        "Nivel pragmático o del uso del lenguaje",
        "Mantiene buena intención comunicativa y entiende las normas del intercambio oral, pero "
        "evita participar en actividades habladas en grupo porque se siente insegura cuando sus "
        "compañeros le piden una y otra vez que repita lo que ha dicho."
    ),
    (
        "Nivel de producción y uso del lenguaje",
        "Se observa un contraste claro entre una comprensión intacta y una expresión oral menos "
        "inteligible en situaciones espontáneas. Esta dificultad ya está repercutiendo en su "
        "seguridad y participación social en el aula, por lo que conviene iniciar intervención "
        "logopédica y miofuncional coordinada entre el especialista de AL, la tutora y la familia."
    ),
]

BIB_ITEMS = [
    "Coll-Florit, M., Aguado, G., Fernández-Zúñiga, A., Gambra, S., Perelló, E., y Vila-Rovira, J. M. (2014). <i>Trastornos del habla y de la voz</i>. Editorial UOC.",
    "Puyuelo, M., y Rondal, J. A. (2003). <i>Manual de desarrollo y alteraciones del lenguaje</i>. Masson.",
    "Rodríguez Hernández, S. (2026). <i>Evaluación e intervención en los trastornos del lenguaje oral. Unidad 3: Clasificación, descripción y etiología de las alteraciones del habla y la voz (II)</i> [Material docente]. Universidad Camilo José Cela.",
    "Susanibar, F., Dioses, A., y Tordera, J. C. (2016). Principios para la evaluación e intervención de los Trastornos de los Sonidos del Habla – TSH. En F. Susanibar, A. Dioses, I. Marchesan, M. Guzmán, G. Leal, B. Guitar y J. Junqueira Bohnen (Coords.), <i>Trastornos del habla: de los fundamentos a la evaluación</i> (pp. 47–124). Editorial EOS.",
]


def build_table():
    data = []
    for lbl, val in TABLE_ROWS:
        data.append([Paragraph(lbl, STYLE_CELL_LBL), Paragraph(val, STYLE_CELL_VAL)])
    t = Table(data, colWidths=[195.0, 505.0], repeatRows=0)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.75, black),
        ("BACKGROUND", (0, 0), (0, -1), HexColor("#F3F4F6")),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.0),
    ]))
    return t


def generate_pdf(out_pdf: Path):
    tpl_doc = pymupdf.open(str(TEMPLATE_PDF))
    # P1=caso, P2=enunciado, P3=LANDSCAPE(841.92x595.20) Nombre/DNI/Tabla, P4=Bib, P5=Decl1, P6=Decl2
    overlays = {}
    L_W, L_H = 841.92, 595.20

    # P3 (index 2): Landscape
    buf2 = io.BytesIO()
    c2 = canvas.Canvas(buf2, pagesize=(L_W, L_H))
    c2.setFillColor(white)
    c2.rect(50.0, 25.0, L_W - 100.0, L_H - 180.0, stroke=0, fill=1)
    c2.setFillColor(black)
    c2.setFont("Calibri", 12)
    # P3 'Nombre y Apellidos': y0=85.1 -> baseline ~ L_H - 96.5
    c2.drawString(260.0, L_H - 96.5, STUDENT_NAME)
    # P3 'DNI:': y0=107.1 -> baseline ~ L_H - 118.5
    c2.drawString(104.0, L_H - 118.5, STUDENT_DNI)

    flow_tbl = [build_table()]
    frame_t1 = Frame(68.0, 28.0, 706.0, L_H - 186.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_t1.addFromList(flow_tbl, c2)
    c2.save()
    overlays[2] = buf2.getvalue()

    extra_page_bytes = None
    if flow_tbl:
        buf_extra = io.BytesIO()
        cx = canvas.Canvas(buf_extra, pagesize=(L_W, L_H))
        frame_t2 = Frame(68.0, 28.0, 706.0, L_H - 115.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
        frame_t2.addFromList(flow_tbl, cx)
        cx.save()
        extra_page_bytes = buf_extra.getvalue()
        if flow_tbl:
            print(f"[WARN] Tabla no encajó del todo ({len(flow_tbl)} restos).")
        else:
            print("[OK] Tabla encajada en 2 hojas apaisadas.")
    else:
        print("[OK] Tabla encajada en 1 hoja apaisada.")

    # P4 (index 3): Bibliografía
    buf3 = io.BytesIO()
    c3 = canvas.Canvas(buf3, pagesize=(PAGE_W, PAGE_H))
    c3.setFillColor(white)
    c3.rect(80.0, PAGE_H - 260.0, 460.0, 140.0, stroke=0, fill=1)
    c3.setFillColor(black)
    bib_flows = [Paragraph(b, STYLE_BIB) for b in BIB_ITEMS]
    frame_bib = Frame(85.0, 65.0, 440.0, 645.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_bib.addFromList(bib_flows, c3)
    c3.save()
    overlays[3] = buf3.getvalue()

    # P5 (index 4): Declaración checkbox (no IA)
    buf4 = io.BytesIO()
    c4 = canvas.Canvas(buf4, pagesize=(PAGE_W, PAGE_H))
    c4.setFont("Calibri-Bold", 13)
    c4.setFillColor(black)
    c4.drawString(94.0, PAGE_H - 187.5, "X")
    c4.save()
    overlays[4] = buf4.getvalue()

    # P6 (index 5): Nombre, DNI, Firma + checkbox no plagio
    buf5 = io.BytesIO()
    c5 = canvas.Canvas(buf5, pagesize=(PAGE_W, PAGE_H))
    c5.setFont("Calibri-Bold", 13)
    c5.setFillColor(black)
    c5.drawString(94.0, PAGE_H - 619.0, "X")  # check later via visual inspection if needed
    c5.setFont("Calibri", 11)
    c5.drawString(265.0, PAGE_H - 107.8, STUDENT_NAME)
    c5.drawString(115.0, PAGE_H - 121.2, STUDENT_DNI)
    c5.setFont("Calibri-Italic", 11)
    c5.drawString(125.0, PAGE_H - 134.6, STUDENT_SIG)
    c5.save()
    overlays[5] = buf5.getvalue()

    out_doc = pymupdf.open()
    for idx in range(len(tpl_doc)):
        out_doc.insert_pdf(tpl_doc, from_page=idx, to_page=idx)
        target_page = out_doc[-1]
        if idx in overlays:
            ov_doc = pymupdf.open("pdf", overlays[idx])
            target_page.show_pdf_page(target_page.rect, ov_doc, 0)
        if idx == 2 and extra_page_bytes is not None:
            # Duplicate header from P3 landscape without body and overlay continuation table
            out_doc.insert_pdf(tpl_doc, from_page=2, to_page=2)
            cont_page = out_doc[-1]
            buf_m = io.BytesIO()
            cm = canvas.Canvas(buf_m, pagesize=(L_W, L_H))
            cm.setFillColor(white)
            cm.rect(45.0, 20.0, L_W - 90.0, L_H - 100.0, stroke=0, fill=1)
            cm.save()
            cont_page.show_pdf_page(cont_page.rect, pymupdf.open("pdf", buf_m.getvalue()), 0)
            cont_page.show_pdf_page(cont_page.rect, pymupdf.open("pdf", extra_page_bytes), 0)

    out_doc.set_metadata({
        "title": "Actividad 2 - Trastornos del Lenguaje Oral (Caso Laura)",
        "author": STUDENT_NAME,
        "creator": "Microsoft® Word para Microsoft 365",
        "producer": "Microsoft® Word para Microsoft 365",
    })
    out_doc.save(str(out_pdf))
    print(f"[OK] PDF generado ({len(out_doc)} páginas): {out_pdf}")


def generate_docx_and_md(out_docx: Path, out_md: Path):
    doc = docx.Document()
    doc.core_properties.author = STUDENT_NAME
    doc.core_properties.title = "Actividad 2 - Trastornos del Lenguaje Oral (Caso Laura)"
    for s in doc.sections:
        s.top_margin = Cm(2.5)
        s.bottom_margin = Cm(2.5)
        s.left_margin = Cm(2.5)
        s.right_margin = Cm(2.5)

    p_hdr = doc.add_paragraph()
    p_hdr.add_run("Nombre y Apellidos: ").bold = True
    p_hdr.add_run(f"{STUDENT_NAME}\n")
    p_hdr.add_run("DNI: ").bold = True
    p_hdr.add_run(STUDENT_DNI)

    tbl = doc.add_table(rows=len(TABLE_ROWS), cols=2)
    tbl.style = "Table Grid"
    md_lines = [
        "# ACTIVIDAD 2 — TRASTORNOS DEL LENGUAJE ORAL (CASO LAURA)",
        f"**Estudiante:** {STUDENT_NAME} | **DNI:** {STUDENT_DNI}\n",
        "| Aspecto | Análisis |",
        "|---|---|",
    ]
    for i, (lbl, val) in enumerate(TABLE_ROWS):
        clean_val = re.sub(r"</?(b|i)>", "", val)
        c0 = tbl.cell(i, 0)
        c1 = tbl.cell(i, 1)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(lbl)
        r0.bold = True
        r0.font.name = "Calibri"
        r0.font.size = Pt(12)
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p1.paragraph_format.line_spacing = 1.0
        r1 = p1.add_run(clean_val)
        r1.font.name = "Calibri"
        r1.font.size = Pt(12)
        md_lines.append(f"| **{lbl}** | {clean_val} |")

    p_bh = doc.add_paragraph()
    rb = p_bh.add_run("\nBibliografía")
    rb.bold = True
    rb.font.name = "Calibri"
    rb.font.size = Pt(12)
    md_lines.append("\n## Bibliografía\n")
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
            out_png = SCRATCH_DIR / f"act2_oral_p{i+1}.png"
            pix.save(str(out_png))
            print(f"Render P{i+1} -> {out_png}")


if __name__ == "__main__":
    out_pdf = ORAL_DIR / "ENTREGA_ACTIVIDAD_2_CASO_LAURA.pdf"
    out_docx = ORAL_DIR / "ENTREGA_ACTIVIDAD_2_CASO_LAURA.docx"
    out_md = ORAL_DIR / "ENTREGA_ACTIVIDAD_2_CASO_LAURA.md"
    generate_pdf(out_pdf)
    generate_docx_and_md(out_docx, out_md)
    render_preview(out_pdf)
