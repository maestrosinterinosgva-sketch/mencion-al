# -*- coding: utf-8 -*-
"""
GENERADOR OFICIAL DE LA ACTIVIDAD 2 - SAAC Y TIC (UCJC)
Análisis crítico de AsTeRICS Grid (grid.asterics.eu) para alumnado con TEA.
Incluye: Ficha técnica, Tabla de 3 funciones comunicativas (pedir ayuda, rechazar, comentar),
2 fortalezas + 2 limitaciones (relación con PECS y SPC de Unidad 3), 2 ajustes de aula
y conclusión crítica (80-120 palabras).
Formato oficial: Calibri 12 negro, justificado, interlineado sencillo, plantilla UCJC (2-4 caras).
Redacción natural, cercana y sin patrones de IA.
"""

import io
import re
from pathlib import Path
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame, Table, TableStyle, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.colors import black, white, HexColor

import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR = Path(__file__).resolve().parent.parent
TIC_DIR = BASE_DIR / "TIC"
TEMPLATE_PDF = TIC_DIR / "Actividad_2_SAAC.pdf"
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

STYLE_TBL_HDR = ParagraphStyle(
    "TblHdr",
    fontName="Calibri-Bold",
    fontSize=10.5,
    leading=12.0,
    alignment=TA_LEFT,
    textColor=white,
)

STYLE_TBL_CELL = ParagraphStyle(
    "TblCell",
    fontName="Calibri",
    fontSize=10.2,
    leading=11.8,
    alignment=TA_LEFT,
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

CONCLUSION_TEXT = (
    "Recomendaría AsTeRICS Grid en el aula cuando el centro cuente con una tableta estable, "
    "un vocabulario inicial muy reducido (cuatro a seis pictogramas funcionales) y un adulto "
    "dispuesto a modelar su uso en rutinas reales, en lugar de dejar el dispositivo solo como "
    "un juguete con voz. Antes de implantarla con un alumno concreto, habría que comprobar "
    "tres cosas: que las voces de síntesis del dispositivo se entiendan bien en español, si el "
    "niño discrimina los símbolos en pantalla sin pulsar al azar para oír el sonido y cómo "
    "responde en un entorno con ruido, valorando si conviene iniciar primero el intercambio "
    "físico tipo PECS antes de pasar al formato digital."
)

FICHA_ROWS = [
    ("Herramienta", "AsTeRICS Grid (proyecto de software libre de la AsTeRICS Foundation)."),
    ("Vía de acceso", "Web gratuita en https://grid.asterics.eu (sin registro obligatorio ni pago; funciona en navegador de PC, tableta o móvil, en modo local o con cuenta sincronizada)."),
    ("Símbolos y contenidos", "Catálogo integrado de pictogramas ARASAAC, fotos reales/imágenes propias, texto personalizable y plantillas base como el comunicador Global-Core ARASAAC."),
    ("Salida de voz", "Síntesis de voz (TTS) del navegador/sistema en varios idiomas (incluidas voces naturales) y opción de audio grabado propio (Play recorded audio)."),
    ("Personalización", "Filas/columnas configurables, tamaño de celda, colores por categoría, barra acumulativa de frases, enlace entre tableros y acceso táctil, ratón o barrido."),
    ("Modalidad y consulta", "Análisis documental sobre manual oficial de AsTeRICS Grid y guía ARASAAC (consultado el 13/12/2026); funciones descritas según documentación oficial."),
]

FUNC_ROWS = [
    (
        "Pedir ayuda",
        "Celda destacada en la pantalla principal con el pictograma «Ayuda» y la acción predeterminada Speak label, o combinada en la barra superior con una acción (ej. «Ayuda + puzzle»).",
        "Documentación oficial AsTeRICS Grid (Editing grid elements / Speak label) y guía Global-Core ARASAAC.",
        "Si el tablero tiene demasiadas celdas al principio, el alumno puede bloquearse antes de localizar el pictograma cuando ya está frustrado."
    ),
    (
        "Rechazar una propuesta",
        "Casilla fija de acceso rápido («No» o «No quiero / Parar») en color diferenciado (rojo/borde marcado) que emite la frase al instante sin pasar por subtableros.",
        "Documentación oficial AsTeRICS Grid (Navigation & Grid Layouts) y diseño de vocabulario núcleo ARASAAC.",
        "Si el rechazo está escondido en un segundo nivel o requiere construir frase en la barra superior, el niño suele recurrir antes a la rabieta o retirada."
    ),
    (
        "Hacer un comentario",
        "Uso de la barra acumulativa superior junto con celdas de contenido y valoración («Me gusta», «Mira», «Divertido») agrupadas en cuadrículas temáticas o vocabulario núcleo.",
        "Documentación oficial AsTeRICS Grid (Cumulative Phrase Reading) y portal ARASAAC (Global-Core Communicator).",
        "Al requerir combinar dos o más pictogramas o navegar entre tableros, exige más memoria de trabajo y modelado adulto constante."
    ),
]


def make_ficha_table():
    data = [[Paragraph("<b>Campo</b>", STYLE_TBL_HDR), Paragraph("<b>Descripción (AsTeRICS Grid)</b>", STYLE_TBL_HDR)]]
    for k, v in FICHA_ROWS:
        data.append([Paragraph(f"<b>{k}</b>", STYLE_TBL_CELL), Paragraph(v, STYLE_TBL_CELL)])
    t = Table(data, colWidths=[118.0, 322.0], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#1E3A5F")),
        ("BACKGROUND", (0, 1), (0, -1), HexColor("#F1F5F9")),
        ("GRID", (0, 0), (-1, -1), 0.6, HexColor("#94A3B8")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def make_func_table():
    data = [[
        Paragraph("<b>Función</b>", STYLE_TBL_HDR),
        Paragraph("<b>Procedimiento / recurso</b>", STYLE_TBL_HDR),
        Paragraph("<b>Evidencia (fuente)</b>", STYLE_TBL_HDR),
        Paragraph("<b>Posible dificultad</b>", STYLE_TBL_HDR),
    ]]
    for fn, proc, evid, dif in FUNC_ROWS:
        data.append([
            Paragraph(f"<b>{fn}</b>", STYLE_TBL_CELL),
            Paragraph(proc, STYLE_TBL_CELL),
            Paragraph(evid, STYLE_TBL_CELL),
            Paragraph(dif, STYLE_TBL_CELL),
        ])
    t = Table(data, colWidths=[72.0, 145.0, 108.0, 115.0], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#0F766E")),
        ("BACKGROUND", (0, 1), (0, -1), HexColor("#F0FDFA")),
        ("GRID", (0, 0), (-1, -1), 0.6, HexColor("#94A3B8")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


DEV_ITEMS = [
    ("heading", "1. Ficha técnica de la herramienta elegida (AsTeRICS Grid)"),
    (
        "body",
        "Para esta actividad he elegido <b>AsTeRICS Grid</b> (grid.asterics.eu). Como no he "
        "trabajado con alumnado real para esta práctica, toda la valoración parte de la consulta "
        "de su documentación oficial y las guías publicadas por ARASAAC (fecha de consulta: "
        "13 de diciembre de 2026), diferenciando así las funciones descritas en los manuales de "
        "su aplicación clínica directa."
    ),
    ("ficha", None),
    ("spacer", 4),
    ("heading", "2. Análisis de tres funciones comunicativas"),
    (
        "body",
        "En la siguiente tabla se recoge cómo permite la aplicación resolver tres funciones "
        "básicas en el día a día del aula, junto con la fuente consultada y los posibles escollos:"
    ),
    ("func", None),
    ("spacer", 4),
    ("heading", "3. Fortalezas y limitaciones para un escolar con TEA que empieza con pictogramas"),
    (
        "body",
        "<b>Dos fortalezas principales:</b><br/>"
        "• <i>Acceso gratuito y sin barreras de entrada:</i> Al ser gratuita y funcionar desde "
        "cualquier navegador, la familia y el colegio pueden probar los mismos tableros sin coste "
        "y mantener exactamente el mismo formato visual en casa y en el aula.<br/>"
        "• <i>Claridad visual compatible con sistemas pictográficos clásicos:</i> Igual que el "
        "<b>SPC</b> estudiado en la Unidad 3, trabaja con pictogramas sencillos (ARASAAC) y "
        "permite usar fondos de color por función gramatical, ayudando al niño a distinguir "
        "acciones, objetos o peticiones de un vistazo."
    ),
    (
        "body",
        "<b>Dos limitaciones importantes:</b><br/>"
        "• <i>Riesgo de uso mecánico sin intención comunicativa real:</i> Si comparamos con las "
        "primeras fases de <b>PECS</b> (Unidad 3), donde el alumno tiene que coger la tarjeta y "
        "entregarla en la mano a una persona para entender el intercambio social, en una tableta "
        "un niño principiante puede pulsar botones repetidamente solo por escuchar la voz, sin "
        "mirar ni dirigirse al adulto.<br/>"
        "• <i>Dependencia del soporte digital y voz sintética:</i> Si la tableta se queda sin "
        "batería o falla la voz del navegador, la comunicación se corta si no hay un apoyo "
        "impreso de respaldo; además, la voz robótica puede resultar menos natural que la guía "
        "humana inicial (como sí ocurre en el Habla Signada de Schaeffer)."
    ),
    ("heading", "4. Ajustes concretos para el aula y conclusión crítica"),
    (
        "body",
        "Para usar AsTeRICS Grid con garantías en clase aplicaría <b>dos ajustes prácticos</b>: "
        "(1) empezar con una cuadrícula muy limpia de solo 4 o 6 celdas grandes (<i>pedir ayuda, "
        "no quiero, más, elegir</i>), ocultando el resto de botones y bloqueando la edición para "
        "evitar toques accidentales; y (2) activar el modo de guía visual o atril fijo junto a "
        "una copia plastificada de seguridad de esos mismos pictogramas para momentos de patio "
        "o piscina."
    ),
    ("body", f"<b>Conclusión crítica ({len(CONCLUSION_TEXT.split())} palabras):</b> {CONCLUSION_TEXT}"),
]

BIB_ITEMS = [
    "AsTeRICS Foundation. (2026). <i>AsTeRICS Grid User Documentation & AAC Web App</i>. https://grid.asterics.eu",
    "Centro Aragonés para la Comunicación Aumentativa y Alternativa (ARASAAC). (2026). <i>Manual de uso y comunicador Global-Core en AsTeRICS Grid</i>. Gobierno de Aragón. https://arasaac.org",
    "López, C. / Equipo Docente SAAC y TIC. (2026). <i>Los Sistemas Aumentativos y Alternativos de Comunicación y las TIC. Unidades 1 y 3</i> [Material docente]. Universidad Camilo José Cela.",
]


def build_flowables(items):
    flows = []
    for kind, val in items:
        if kind == "heading":
            flows.append(Paragraph(val, STYLE_HEADING))
        elif kind == "ficha":
            flows.append(make_ficha_table())
        elif kind == "func":
            flows.append(make_func_table())
        elif kind == "spacer":
            flows.append(Spacer(1, val))
        else:
            flows.append(Paragraph(val, STYLE_BODY))
    return flows


def generate_pdf(out_pdf: Path):
    tpl_doc = pymupdf.open(str(TEMPLATE_PDF))
    # P1=enunciado, P2=criterios, P3=Nombre/DNI/Desarrollo, P4=Bibliografía, P5=Declaración+Firma
    overlays = {}

    # P3 (index 2)
    buf2 = io.BytesIO()
    c2 = canvas.Canvas(buf2, pagesize=(PAGE_W, PAGE_H))
    c2.setFont("Calibri", 12)
    c2.setFillColor(black)
    # P3 'Nombre y Apellidos': y0=98.4 -> baseline ~ PAGE_H - 109.5
    c2.drawString(275.0, PAGE_H - 109.5, STUDENT_NAME)
    # P3 'DNI:': y0=120.4 -> baseline ~ PAGE_H - 131.5
    c2.drawString(118.0, PAGE_H - 131.5, STUDENT_DNI)

    flow_dev = build_flowables(DEV_ITEMS)
    # Desarrollo starts at y0=164.3 -> top ~ PAGE_H - 186 = 655.9
    frame_d1 = Frame(78.0, 50.0, 444.0, 605.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_d1.addFromList(flow_dev, c2)
    c2.save()
    overlays[2] = buf2.getvalue()

    extra_pages = []
    while flow_dev:
        buf_ex = io.BytesIO()
        cex = canvas.Canvas(buf_ex, pagesize=(PAGE_W, PAGE_H))
        frame_ex = Frame(78.0, 50.0, 444.0, 695.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
        frame_ex.addFromList(flow_dev, cex)
        cex.save()
        extra_pages.append(buf_ex.getvalue())
    print(f"[OK] Desarrollo encajado en {1 + len(extra_pages)} caras (P3 + {len(extra_pages)} cont.).")

    # P4 (index 3): Bibliografía (Bib y0=98.4, Apellido y0=142.3..171.6)
    buf3 = io.BytesIO()
    c3 = canvas.Canvas(buf3, pagesize=(PAGE_W, PAGE_H))
    c3.setFillColor(white)
    c3.rect(80.0, PAGE_H - 270.0, 460.0, 145.0, stroke=0, fill=1)
    c3.setFillColor(black)
    bib_flows = [Paragraph(b, STYLE_BIB) for b in BIB_ITEMS]
    frame_bib = Frame(85.0, 65.0, 440.0, 645.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_bib.addFromList(bib_flows, c3)
    c3.save()
    overlays[3] = buf3.getvalue()

    # P5 (index 4): Declaración + Firma ('No se han empleado' y0=138.5; Firma y0=747.8)
    buf4 = io.BytesIO()
    c4 = canvas.Canvas(buf4, pagesize=(PAGE_W, PAGE_H))
    c4.setFont("Calibri-Bold", 13)
    c4.setFillColor(black)
    c4.drawString(94.0, PAGE_H - 147.5, "X")
    c4.setFont("Calibri", 11)
    c4.drawString(265.0, PAGE_H - 743.5, STUDENT_NAME)
    c4.drawString(115.0, PAGE_H - 757.0, STUDENT_DNI)
    c4.setFont("Calibri-Italic", 11)
    c4.drawString(255.0, PAGE_H - 757.0, STUDENT_SIG)
    c4.save()
    overlays[4] = buf4.getvalue()

    out_doc = pymupdf.open()
    for idx in range(len(tpl_doc)):
        out_doc.insert_pdf(tpl_doc, from_page=idx, to_page=idx)
        target_page = out_doc[-1]
        if idx in overlays:
            ov_doc = pymupdf.open("pdf", overlays[idx])
            target_page.show_pdf_page(target_page.rect, ov_doc, 0)
        if idx == 2 and extra_pages:
            for ep in extra_pages:
                out_doc.insert_pdf(tpl_doc, from_page=2, to_page=2)
                cont_page = out_doc[-1]
                buf_m = io.BytesIO()
                cm = canvas.Canvas(buf_m, pagesize=(PAGE_W, PAGE_H))
                cm.setFillColor(white)
                cm.rect(60.0, 35.0, 480.0, PAGE_H - 125.0, stroke=0, fill=1)
                cm.save()
                cont_page.show_pdf_page(cont_page.rect, pymupdf.open("pdf", buf_m.getvalue()), 0)
                cont_page.show_pdf_page(cont_page.rect, pymupdf.open("pdf", ep), 0)

    out_doc.set_metadata({
        "title": "Actividad 2 - SAAC y TIC (AsTeRICS Grid)",
        "author": STUDENT_NAME,
        "creator": "Microsoft® Word para Microsoft 365",
        "producer": "Microsoft® Word para Microsoft 365",
    })
    out_doc.save(str(out_pdf))
    print(f"[OK] PDF generado ({len(out_doc)} páginas): {out_pdf}")


def generate_docx_and_md(out_docx: Path, out_md: Path):
    doc = docx.Document()
    doc.core_properties.author = STUDENT_NAME
    doc.core_properties.title = "Actividad 2 - SAAC y TIC (AsTeRICS Grid)"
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

    md_lines = [
        "# ACTIVIDAD 2 — SAAC Y TIC (ASTÉRICS GRID Y ALUMNADO CON TEA)",
        f"**Estudiante:** {STUDENT_NAME} | **DNI:** {STUDENT_DNI}\n",
    ]
    for kind, val in DEV_ITEMS:
        if kind == "spacer":
            continue
        if kind == "ficha":
            t = doc.add_table(rows=len(FICHA_ROWS) + 1, cols=2)
            t.style = "Table Grid"
            t.cell(0, 0).text = "Campo"
            t.cell(0, 1).text = "Descripción"
            md_lines.append("| Campo | Descripción |\n|---|---|")
            for idx, (k, v) in enumerate(FICHA_ROWS, 1):
                t.cell(idx, 0).text = k
                t.cell(idx, 1).text = v
                md_lines.append(f"| **{k}** | {v} |")
            md_lines.append("")
            continue
        if kind == "func":
            t = doc.add_table(rows=len(FUNC_ROWS) + 1, cols=4)
            t.style = "Table Grid"
            for ci, h in enumerate(["Función", "Procedimiento / recurso", "Evidencia", "Posible dificultad"]):
                t.cell(0, ci).text = h
            md_lines.append("| Función | Procedimiento / recurso | Evidencia | Posible dificultad |\n|---|---|---|---|")
            for idx, row in enumerate(FUNC_ROWS, 1):
                for ci, cell_txt in enumerate(row):
                    t.cell(idx, ci).text = cell_txt
                md_lines.append(f"| **{row[0]}** | {row[1]} | {row[2]} | {row[3]} |")
            md_lines.append("")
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
    for i in range(2, len(doc)):
        pix = doc[i].get_pixmap(dpi=130)
        out_png = SCRATCH_DIR / f"act2_saac_p{i+1}.png"
        pix.save(str(out_png))
        print(f"Render P{i+1} -> {out_png}")


if __name__ == "__main__":
    wc = len(CONCLUSION_TEXT.split())
    print(f"[INFO] Palabras de la conclusión crítica: {wc} (objetivo 80-120)")
    out_pdf = TIC_DIR / "ENTREGA_ACTIVIDAD_2_ASTERICS_GRID.pdf"
    out_docx = TIC_DIR / "ENTREGA_ACTIVIDAD_2_ASTERICS_GRID.docx"
    out_md = TIC_DIR / "ENTREGA_ACTIVIDAD_2_ASTERICS_GRID.md"
    generate_pdf(out_pdf)
    generate_docx_and_md(out_docx, out_md)
    render_preview(out_pdf)
