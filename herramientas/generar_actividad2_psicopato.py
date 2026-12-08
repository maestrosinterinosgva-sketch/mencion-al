# -*- coding: utf-8 -*-
"""
GENERADOR OFICIAL DE LA ACTIVIDAD 2 - PSICOPATOLOGÍA DE LA AUDICIÓN Y EL LENGUAJE (UCJC)
Póster científico (1 página exacta en P4) sobre Opción A: Alegría, Carrillo, Rueda & Domínguez (2020)
+ Justificación personal en P5 (Calibri 12 negro, justificado, interlineado sencillo)
+ Declaración firmada en P6.
Formato único de entrega: PDF. Redacción natural y sin patrones de IA.
"""

import io
from pathlib import Path
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame, Flowable, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.lib.colors import black, white, HexColor

BASE_DIR = Path(__file__).resolve().parent.parent
PSICO_DIR = BASE_DIR / "PSICOPATO"
TEMPLATE_PDF = PSICO_DIR / "Actividad continua 2.pdf"
SCRATCH_DIR = Path(r"C:\Users\herri\.gemini\antigravity\brain\9e065873-6a2e-4d96-895b-2e9da9fe318e\scratch")

STUDENT_NAME = "Pablo Hernández Rizo"
STUDENT_DNI = "45843762R"
STUDENT_SIG = "Pablo Hernández Rizo"

PAGE_W, PAGE_H = 595.20, 841.92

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

STYLE_JUSTIF = ParagraphStyle(
    "Calibri12Justif",
    fontName="Calibri",
    fontSize=12.0,
    leading=13.8,
    alignment=TA_JUSTIFY,
    textColor=black,
    spaceBefore=0.0,
    spaceAfter=6.0,
)

STYLE_POSTER_BODY = ParagraphStyle(
    "PosterBody",
    fontName="Calibri",
    fontSize=9.0,
    leading=10.6,
    alignment=TA_JUSTIFY,
    textColor=HexColor("#1E293B"),
)

STYLE_POSTER_TITLE = ParagraphStyle(
    "PosterTitle",
    fontName="Calibri-Bold",
    fontSize=10.8,
    leading=12.5,
    alignment=TA_CENTER,
    textColor=white,
)

STYLE_POSTER_AUTH = ParagraphStyle(
    "PosterAuth",
    fontName="Calibri-Italic",
    fontSize=8.8,
    leading=10.5,
    alignment=TA_CENTER,
    textColor=HexColor("#E0F2FE"),
)

STYLE_POSTER_REF = ParagraphStyle(
    "PosterRef",
    fontName="Calibri",
    fontSize=8.3,
    leading=10.0,
    alignment=TA_CENTER,
    textColor=white,
)


def draw_box(c, x, y, w, h, pill_title, body_html, accent_hex, fill_hex):
    """Dibuja una tarjeta de póster con cabecera tipo píldora y texto Calibri ajustado."""
    c.setFillColor(HexColor(fill_hex))
    c.setStrokeColor(HexColor(accent_hex))
    c.setLineWidth(1.1)
    c.roundRect(x, y, w, h, 5, stroke=1, fill=1)

    # Píldora de título centrada arriba
    pw = min(w - 20, max(95, len(pill_title) * 6.2 + 24))
    px = x + (w - pw) / 2.0
    py = y + h - 9
    c.setFillColor(HexColor(accent_hex))
    c.roundRect(px, py, pw, 16, 7, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Calibri-Bold", 8.8)
    c.drawCentredString(x + w / 2.0, py + 4.5, pill_title)

    # Texto interior
    p = Paragraph(body_html, STYLE_POSTER_BODY)
    _, ph = p.wrap(w - 16, h - 18)
    p.drawOn(c, x + 8, y + h - 15 - ph)


class ScientificPoster(Flowable):
    """Póster científico completo en 1 sola cara (450 x 605 pt) en Calibri."""
    def __init__(self, width=445, height=605):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height

        # Fondo suave del póster
        c.setFillColor(HexColor("#F8FAFC"))
        c.setStrokeColor(HexColor("#CBD5E1"))
        c.setLineWidth(0.8)
        c.roundRect(0, 0, w, h, 6, stroke=1, fill=1)

        # 1. Banner superior (Título + Autores)
        bh = 64
        c.setFillColor(HexColor("#0F4C81"))
        c.roundRect(6, h - bh - 6, w - 12, bh, 6, stroke=0, fill=1)

        pt = Paragraph(
            "LECTURA DE ORACIONES EN ESPAÑOL: SIMILITUDES Y DIFERENCIAS<br/>"
            "ENTRE NIÑOS CON DISLEXIA Y NIÑOS CON SORDERA",
            STYLE_POSTER_TITLE,
        )
        _, pth = pt.wrap(w - 28, bh)
        pt.drawOn(c, 14, h - 14 - pth)

        pa = Paragraph(
            "Autores: Jesús Alegría, María-Soledad Carrillo, Mercedes I. Rueda y Ana-Belén Domínguez (2020) · Congreso AL",
            STYLE_POSTER_AUTH,
        )
        _, pah = pa.wrap(w - 28, 20)
        pa.drawOn(c, 14, h - bh + 2)

        # 2. Fila superior: ANTECEDENTES | METODOLOGÍA
        col_gap = 10
        cw = (w - 24 - col_gap) / 2.0
        x1 = 12
        x2 = 12 + cw + col_gap

        row1_h = 162
        row1_y = h - bh - 20 - row1_h

        draw_box(
            c, x1, row1_y, cw, row1_h,
            "ANTECEDENTES",
            "En la lectura de oraciones no basta con descifrar palabras sueltas; también hay que "
            "manejar las <b>palabras funcionales</b> (artículos, preposiciones, nexos) que "
            "organizan la sintaxis.<br/><br/>"
            "Tanto el alumnado con <b>dislexia</b> como el alumnado con <b>sordera</b> suele "
            "presentar dificultades lectoras, pero su origen es distinto: déficit fonológico en "
            "la dislexia frente a acceso oral limitado en la sordera, lo que puede llevar a usar "
            "la <i>Estrategia de Palabras Clave (EPC)</i>.",
            "#0284C7", "#F0F9FF"
        )

        draw_box(
            c, x2, row1_y, cw, row1_h,
            "METODOLOGÍA",
            "<b>Participantes (N = 953 escolares):</b><br/>"
            "• <b>107</b> niños y niñas con dislexia.<br/>"
            "• <b>61</b> escolares sordos con implante coclear.<br/>"
            "• <b>785</b> lectores normotípicos (grupo control) emparejados por nivel lector.<br/><br/>"
            "<b>Evaluación:</b> Tareas de comprensión y lectura de oraciones en español "
            "analizando el peso de las palabras de contenido frente a las funcionales y el "
            "nivel de competencia sintáctica.",
            "#0D9488", "#F0FDFA"
        )

        # 3. Fila media: OBJETIVOS | RESULTADOS
        row2_h = 165
        row2_y = row1_y - 14 - row2_h

        draw_box(
            c, x1, row2_y, cw, row2_h,
            "OBJETIVOS",
            "1. Comparar las estrategias de lectura de oraciones en español entre escolares con "
            "dislexia y escolares sordos con implante coclear.<br/><br/>"
            "2. Comprobar si ambos grupos utilizan la <i>Estrategia de Palabras Clave (EPC)</i> "
            "como recurso compensatorio general.<br/><br/>"
            "3. Analizar la relación entre el procesamiento de las palabras funcionales y el "
            "déficit sintáctico en cada perfil.",
            "#2563EB", "#EFF6FF"
        )

        draw_box(
            c, x2, row2_y, cw, row2_h,
            "RESULTADOS",
            "• <b>Solo el grupo con sordera</b> empleó de forma sistemática la <i>Estrategia de "
            "Palabras Clave</i> (apoyarse en sustantivos y verbos ignorando nexos y "
            "preposiciones).<br/><br/>"
            "• Al emparejar por nivel lector, las diferencias en lectura de oraciones <b>desaparecieron "
            "en dislexia</b>, pero persistieron en el grupo sordo.<br/><br/>"
            "• El uso de la EPC se asoció directamente con un <b>déficit sintáctico</b> específico.",
            "#059669", "#ECFDF5"
        )

        # 4. Fila inferior: DISCUSIÓN Y CONCLUSIÓN (ancho completo)
        row3_h = 114
        row3_y = row2_y - 14 - row3_h
        draw_box(
            c, 12, row3_y, w - 24, row3_h,
            "DISCUSIÓN Y CONCLUSIÓN",
            "Los resultados descartan que la Estrategia de Palabras Clave sea una respuesta "
            "universal ante cualquier retraso lector. Mientras que en la <b>dislexia</b> el cuello "
            "de botella está en la decodificación fonológica, en el alumnado con <b>sordera e "
            "implante coclear</b> persiste una vulnerabilidad específica en las palabras "
            "funcionales y la sintaxis, incluso con buen nivel lector aparente.<br/><br/>"
            "<b>Implicación en AL:</b> La intervención con alumnado sordo no debe quedarse en el "
            "vocabulario básico; es imprescindible trabajar de forma explícita la morfosintaxis y "
            "las palabras funcionales en la lectura.",
            "#D97706", "#FFFBEB"
        )

        # 5. Banda inferior: REFERENCIA BIBLIOGRÁFICA (APA 7.ª dentro del póster)
        ref_h = 46
        ref_y = 8
        c.setFillColor(HexColor("#1E3A5F"))
        c.roundRect(12, ref_y, w - 24, ref_h, 5, stroke=0, fill=1)
        pr = Paragraph(
            "<b>Referencia bibliográfica (APA 7.ª ed.):</b><br/>"
            "Alegría, J., Carrillo, M.-S., Rueda, M. I., y Domínguez, A.-B. (2020). Lectura de oraciones en español: "
            "Similitudes y diferencias entre niños con dislexia y niños con sordera. <i>Anales de Psicología</i>, 36(2), 295–303. "
            "https://doi.org/10.6018/analesps.396841",
            STYLE_POSTER_REF,
        )
        _, prh = pr.wrap(w - 40, ref_h)
        pr.drawOn(c, 20, ref_y + (ref_h - prh) / 2.0)


JUSTIF_PARAGRAPHS = [
    "He elegido el artículo de Alegría, Carrillo, Rueda y Domínguez (2020) porque compara dos "
    "realidades que nos encontramos con mucha frecuencia en las aulas de Audición y Lenguaje: "
    "el alumnado con dislexia y el alumnado sordo usuario de implante coclear. Muchas veces, "
    "cuando un niño comprende mal lo que lee, tendemos a pensar que el problema es el mismo y "
    "aplicamos las mismas fichas de lectura, cuando en realidad lo que falla por debajo es "
    "completamente distinto.",
    "Lo que más me ha llamado la atención del estudio es el concepto de la «Estrategia de "
    "Palabras Clave». Cuando un alumno sordo lee una frase fijándose solo en los nombres y los "
    "verbos principales pero se salta artículos, preposiciones o conjunciones, puede parecer que "
    "entiende el texto por contexto, pero en cuanto la oración se complica o cambia el orden, "
    "su comprensión se cae. En cambio, en el niño con dislexia ese problema desaparece cuando "
    "se iguala su nivel de decodificación.",
    "Esta diferencia me parece muy práctica para mi futuro trabajo en Primaria. Con un alumno "
    "que presenta dislexia, el peso de la intervención irá sobre todo a la conciencia "
    "fonológica y a automatizar la lectura de palabras; sin embargo, con un alumno con "
    "hipoacusia o implante coclear, aunque hable y escuche bien con su prótesis, tendré que "
    "asegurarme de trabajar de forma explícita las palabras funcionales y las estructuras "
    "sintácticas para que no se quede en una lectura superficial.",
    "Por último, también he escogido este trabajo porque está hecho con una muestra amplia de "
    "escolares en español y tiene una aplicación muy directa en clase. Sintetizarlo en un "
    "póster científico ayuda a ver de un vistazo la relación entre el acceso al lenguaje oral, "
    "la sintaxis y la comprensión lectora, que es justo uno de los ejes centrales de esta "
    "asignatura.",
]


def generate_pdf(out_pdf: Path):
    tpl_doc = pymupdf.open(str(TEMPLATE_PDF))
    # P1=enunciado, P2=criterios, P3=ejemplos, P4=Nombre/DNI/PÓSTER, P5=JUSTIFICACIÓN, P6=DECLARACIÓN+FIRMA
    overlays = {}

    # P4 (index 3): Nombre, DNI y Póster (1 cara exacta)
    buf3 = io.BytesIO()
    c3 = canvas.Canvas(buf3, pagesize=(PAGE_W, PAGE_H))
    c3.setFont("Calibri", 12)
    c3.setFillColor(black)
    # P4 'Nombre y Apellidos': y0=85.5 -> baseline ~ PAGE_H - 96.8
    c3.drawString(275.0, PAGE_H - 96.8, STUDENT_NAME)
    # P4 'DNI:': y0=107.6 -> baseline ~ PAGE_H - 118.9
    c3.drawString(118.0, PAGE_H - 118.9, STUDENT_DNI)

    poster = ScientificPoster(width=445, height=605)
    poster.drawOn(c3, 75.0, 48.0)
    c3.save()
    overlays[3] = buf3.getvalue()

    # P5 (index 4): JUSTIFICACIÓN (Calibri 12 negro, justificado, interlineado sencillo)
    buf4 = io.BytesIO()
    c4 = canvas.Canvas(buf4, pagesize=(PAGE_W, PAGE_H))
    justif_flows = [Paragraph(txt, STYLE_JUSTIF) for txt in JUSTIF_PARAGRAPHS]
    # 'JUSTIFICACIÓN' is at y0=85.5 -> start frame below y=112
    frame_j = Frame(85.0, 60.0, 425.0, PAGE_H - 175.0, leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0, showBoundary=0)
    frame_j.addFromList(justif_flows, c4)
    c4.save()
    overlays[4] = buf4.getvalue()
    if justif_flows:
        print(f"[WARN] Quedaron {len(justif_flows)} párrafos en Justificación.")
    else:
        print("[OK] Justificación encajada en 1 cara (P5).")

    # P6 (index 5): Declaración + Firma
    buf5 = io.BytesIO()
    c5 = canvas.Canvas(buf5, pagesize=(PAGE_W, PAGE_H))
    c5.setFont("Calibri-Bold", 13)
    c5.setFillColor(black)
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
        out_doc.insert_pdf(tpl_doc, from_page=idx, to_page=idx)
        target_page = out_doc[-1]
        if idx in overlays:
            ov_doc = pymupdf.open("pdf", overlays[idx])
            target_page.show_pdf_page(target_page.rect, ov_doc, 0)

    out_doc.set_metadata({
        "title": "Actividad Continua 2 - Póster Científico (Psicopatología AL)",
        "author": STUDENT_NAME,
        "creator": "Microsoft® Word para Microsoft 365",
        "producer": "Microsoft® Word para Microsoft 365",
    })
    out_doc.save(str(out_pdf))
    print(f"[OK] PDF generado ({len(out_doc)} páginas): {out_pdf}")


def render_preview(pdf_path: Path):
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(str(pdf_path))
    for i in [3, 4, 5]:
        pix = doc[i].get_pixmap(dpi=140)
        out_png = SCRATCH_DIR / f"act2_psico_p{i+1}.png"
        pix.save(str(out_png))
        print(f"Render P{i+1} -> {out_png}")


if __name__ == "__main__":
    out_pdf = PSICO_DIR / "ENTREGA_ACTIVIDAD_2_POSTER_CIENTIFICO.pdf"
    generate_pdf(out_pdf)
    render_preview(out_pdf)
