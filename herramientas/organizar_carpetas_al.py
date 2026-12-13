# -*- coding: utf-8 -*-
"""
ORGANIZADOR DE CARPETAS DE MENCIÓN AL (UCJC)
Agrupa todos los archivos de las 5 asignaturas en subcarpetas homogéneas:
  - 00_PLANIFICACION_Y_CLASES/
  - 01_TEMAS/
  - 02_ACTIVIDADES/ACT1/
  - 02_ACTIVIDADES/ACT2/
  - 03_SESIONES_PRACTICAS/SP1/
  - 03_SESIONES_PRACTICAS/SP2/
  - 04_PORTFOLIO/
Actualiza automáticamente las rutas en data.js, multimedia_catalog.json y multimedia_catalog.js
para no romper ningún enlace de la aplicación web.
"""

import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SUBJECTS = ["anatomia", "PSICOPATO", "TIC", "TRASTORN. ESCR", "TRASTORN. ORAL"]


def classify_rel_path(sub: str, rel: Path) -> str:
    """Devuelve la subcarpeta destino dentro de la asignatura para un archivo dado."""
    s = rel.as_posix().lower()
    name = rel.name.lower()

    # Planificaciones y grabaciones de clase
    if "planificaci" in name or name == "1.mp4" or "recording" in name:
        return "00_PLANIFICACION_Y_CLASES"

    # Temas / Unidades
    if "unidad " in name or "unidad_" in name:
        return "01_TEMAS"

    # Portfolio
    if "portfolio" in name:
        return "04_PORTFOLIO"

    # Sesiones Prácticas 1 y 2
    if (
        "sesión práctica 1" in name
        or "sesion práctica 1" in name
        or "sesion_practica_1" in name
        or "sesión práctica uno" in name
        or "sesion_practica_1" in s
        or "sesionpract/" in s
        or "sesiónprac1/" in s
        or "estimulación multisensorial" in name
        or "vídeo actividad uno" in name
    ):
        return "03_SESIONES_PRACTICAS/SP1"

    if (
        "sesión práctica 2" in name
        or "sesion práctica 2" in name
        or "sesion_practica_2" in name
        or "sesión práctica dos" in name
        or "sesionpract2/" in s
        or "m.a números" in name
        or name == "m.a.mp4"
    ):
        return "03_SESIONES_PRACTICAS/SP2"

    # Actividades 1 y 2
    if (
        "actividad 1" in name
        or "actividad_1" in name
        or "actividad1" in name
        or "actividad continua 1" in name
        or "rub.act1" in name
        or "act1/" in s
        or "guion_video_60s" in name
        or "lamina" in name
        or "subtitulos_video_tdl" in name
    ):
        return "02_ACTIVIDADES/ACT1"

    if (
        "actividad 2" in name
        or "actividad_2" in name
        or "actividad continua 2" in name
        or "rub.act2" in name
        or "act2/" in s
    ):
        return "02_ACTIVIDADES/ACT2"

    return "00_PLANIFICACION_Y_CLASES"


def main():
    moves = []  # (old_rel_posix, new_rel_posix)

    for sub in SUBJECTS:
        sub_dir = BASE_DIR / sub
        if not sub_dir.exists():
            continue

        # Crear estructura estándar
        for d in [
            "00_PLANIFICACION_Y_CLASES",
            "01_TEMAS",
            "02_ACTIVIDADES/ACT1",
            "02_ACTIVIDADES/ACT2",
            "03_SESIONES_PRACTICAS/SP1",
            "03_SESIONES_PRACTICAS/SP2",
            "04_PORTFOLIO",
        ]:
            (sub_dir / d).mkdir(parents=True, exist_ok=True)

        # Recoger archivos existentes (evitando los ya clasificados en 00_..04_)
        files = [
            p for p in sub_dir.rglob("*")
            if p.is_file() and not p.relative_to(sub_dir).parts[0].startswith(("00_", "01_", "02_", "03_", "04_"))
        ]

        for f in sorted(files):
            rel = f.relative_to(sub_dir)
            target_sub = classify_rel_path(sub, rel)
            dst = sub_dir / target_sub / f.name
            if dst.exists() and dst != f:
                print(f"[SKIP] Ya existe destino: {dst}")
                continue
            old_rel = f"{sub}/{rel.as_posix()}"
            new_rel = f"{sub}/{target_sub}/{f.name}"
            shutil.move(str(f), str(dst))
            moves.append((old_rel, new_rel))
            print(f"[MOVE] {old_rel}  ->  {new_rel}")

        # Limpiar carpetas antiguas vacías
        for old_folder in ["ACT1", "ACT2", "SESIÓNPRAC1", "SESIONPRACT2", "SESIONPRACT"]:
            of = sub_dir / old_folder
            if of.exists() and of.is_dir() and not any(of.rglob("*")):
                of.rmdir()
                print(f"[RMDIR] {sub}/{old_folder}")

    # Actualizar referencias en data.js, multimedia_catalog.json y multimedia_catalog.js
    # Ordenar de más largo a más corto para evitar sustituciones parciales
    moves_sorted = sorted(moves, key=lambda x: len(x[0]), reverse=True)
    for fname in ["data.js", "multimedia_catalog.json", "multimedia_catalog.js"]:
        fpath = BASE_DIR / fname
        if not fpath.exists():
            continue
        text = fpath.read_text(encoding="utf-8")
        replaced = 0
        for old_rel, new_rel in moves_sorted:
            if old_rel in text:
                text = text.replace(old_rel, new_rel)
                replaced += 1
        if replaced:
            fpath.write_text(text, encoding="utf-8")
            print(f"[UPDATE] {fname}: {replaced} rutas actualizadas.")

    print(f"\n[OK] Organización completada: {len(moves)} archivos reubicados.")


if __name__ == "__main__":
    main()
