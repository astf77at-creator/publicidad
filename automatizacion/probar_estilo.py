"""Prueba de estilo: genera N poses de un producto SIN subirlas a Odoo.

Sirve para revisar un nuevo estilo/modelo antes de usarlo en producción.

Uso (desde /root/publicidad/automatizacion, con el venv):
  .venv/bin/python probar_estilo.py \
      --frente /ruta/frente.jpg --trasero /ruta/trasero.jpg \
      --tipo inferior --descripcion "PANTALON DORIS denim" --codigo DORIS

Guarda las imágenes y un index.html (galería) en --out. Por defecto usa una
carpeta web-visible bajo /var/www/imagenes/pruebas/..., para abrirla en el
navegador. NO toca Odoo. No imprime ni usa la llave de OpenAI en claro.
"""
from __future__ import annotations

import argparse
import os
import secrets
import sys

from backend.config import settings
from backend.imaging import to_webp
from backend.openai_images import generate_pose
from backend.prompts import REFUERZO_SEGURO, TIPOS, build_prompt, poses_for


def _gen(refs, tipo, descripcion, pose, con_ancla):
    """Genera una pose; reintenta recatada si hay moderación; None si se omite."""
    prompt = build_prompt(tipo, descripcion, pose, anchor=con_ancla)
    try:
        return generate_pose(refs, prompt)
    except Exception as e:  # noqa: BLE001
        m = str(e).lower()
        if "moderation" not in m and "safety" not in m:
            raise
        safe = (build_prompt(tipo, descripcion,
                             "de pie, frontal, postura neutra y recatada",
                             anchor=con_ancla) + " " + REFUERZO_SEGURO)
        try:
            return generate_pose(refs, safe)
        except Exception as e2:  # noqa: BLE001
            if "moderation" in str(e2).lower() or "safety" in str(e2).lower():
                return None
            raise


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--frente", required=True)
    ap.add_argument("--trasero", required=True)
    ap.add_argument("--tipo", default="inferior")
    ap.add_argument("--descripcion", default="")
    ap.add_argument("--codigo", default="")
    ap.add_argument("--poses", type=int, default=settings.poses_por_producto)
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    if a.tipo not in TIPOS:
        sys.exit(f"tipo inválido: {a.tipo}. Opciones: {', '.join(TIPOS)}")
    for p in (a.frente, a.trasero):
        if not os.path.isfile(p):
            sys.exit(f"no existe el archivo: {p}")

    with open(a.frente, "rb") as f:
        frente = f.read()
    with open(a.trasero, "rb") as f:
        trasero = f.read()
    refs0 = [frente, trasero]

    out = a.out or f"/var/www/imagenes/pruebas/{a.codigo or 'test'}-{secrets.token_hex(3)}"
    os.makedirs(out, exist_ok=True)

    poses = poses_for(a.tipo, a.poses)
    print(f"Modelo: {settings.openai_image_model} · calidad: {settings.openai_image_quality} "
          f"· poses: {len(poses)} · salida: {out}")

    anchor = None
    hechas: list[str] = []
    for i, pose in enumerate(poses, 1):
        these = refs0 if anchor is None else refs0 + [anchor]
        print(f"  pose {i}/{len(poses)}: {pose[:45]}…", flush=True)
        png = _gen(these, a.tipo, a.descripcion, pose, anchor is not None)
        if png is None:
            print(f"    omitida (moderación)")
            continue
        if anchor is None:
            anchor = png
        fn = f"pose-{i}.webp"
        with open(os.path.join(out, fn), "wb") as f:
            f.write(to_webp(png, code=a.codigo))
        hechas.append(fn)

    cards = "".join(
        f'<figure><img src="{fn}"><figcaption>{fn}</figcaption></figure>'
        for fn in hechas
    )
    html = (
        "<!doctype html><meta charset=utf-8><title>Prueba estilo</title>"
        "<style>body{font-family:system-ui;background:#eee;margin:0;padding:16px}"
        ".g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}"
        "img{width:100%;border-radius:8px;background:#fff}"
        "figcaption{text-align:center;color:#555;font-size:13px}</style>"
        f"<h2>Prueba · {a.codigo} · modelo {settings.openai_image_model}</h2>"
        f"<div class=g>{cards}</div>"
    )
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\n✅ {len(hechas)} imágenes en {out}")
    if out.startswith("/var/www/imagenes/"):
        url = out.replace("/var/www/imagenes", "https://captura.yoohoo.mx/imagenes")
        print(f"   Ábrela en el navegador: {url}/index.html")
    print("   (No se subió nada a Odoo.)")


if __name__ == "__main__":
    main()
