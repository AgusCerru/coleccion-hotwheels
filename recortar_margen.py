from pathlib import Path
from PIL import Image

origen = Path(r"C:\Users\agust\OneDrive\Escritorio\Hotwheels Recortadas\png_listos")
salida = Path(r"C:\Users\agust\OneDrive\Escritorio\Hotwheels Recortadas\png_al_margen")
margen = 8

salida.mkdir(parents=True, exist_ok=True)
ok = 0
sin_alfa = 0

for i, p in enumerate(sorted(origen.glob("*.png")), start=1):
    with Image.open(p) as im:
        im = im.convert("RGBA")
        bbox = im.getchannel("A").getbbox()
        if not bbox:
            sin_alfa += 1
            print(f"SIN ALFA: {p.name}", flush=True)
            continue
        l, t, r, b = bbox
        rec = im.crop((
            max(0, l - margen),
            max(0, t - margen),
            min(im.width, r + margen),
            min(im.height, b + margen),
        ))
        rec.save(salida / p.name, format="PNG", compress_level=6)
        ok += 1
        if i % 10 == 0:
            print(f"Progreso: {i} revisados...", flush=True)

print(f"Listo: {ok} recortados | Sin alfa: {sin_alfa}", flush=True)