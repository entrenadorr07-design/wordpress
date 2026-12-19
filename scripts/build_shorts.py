#!/usr/bin/env python3
"""
Construye los dos YouTube Shorts verticales (1080x1920, 30 fps):
  - placas visuales de assets/ (sin texto)
  - narración de assets/short-0X-narracion.mp3
  - rótulos generados con PIL (auto-ajuste, borde negro, scrim suave)
Salida: videos/short-01-*.mp4 y videos/short-02-*.mp4
"""
import os, subprocess, shutil
from mutagen.mp3 import MP3
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

FF   = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A    = os.path.join(ROOT, "assets")
OUT  = os.path.join(ROOT, "videos")
TMP  = os.path.join(ROOT, ".build")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

W, H, FPS = 1080, 1920, 30
SAFE_W        = 900     # ancho máximo del rótulo
BLOCK_BOTTOM  = 1500    # el bloque de texto termina aquí (zona segura Shorts)

shutil.rmtree(TMP, ignore_errors=True)
os.makedirs(TMP, exist_ok=True)
os.makedirs(OUT, exist_ok=True)


# ------------------------------------------------------------------ rótulos
def wrap(text, font, draw, max_w):
    if "\n" in text:                      # salto manual: respetado tal cual
        out = []
        for chunk in text.split("\n"):
            out.extend(_wrap_line(chunk, font, draw, max_w))
        return out
    return _wrap_line(text, font, draw, max_w)


def _wrap_line(text, font, draw, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        probe = (cur + " " + w).strip()
        if draw.textlength(probe, font=font) <= max_w or not cur:
            cur = probe
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def is_orphan(lines):
    """Evita líneas de 1-3 caracteres tipo «2 ·» colgando solas."""
    return len(lines) > 1 and any(len(l.strip()) <= 3 for l in lines)


def fit(text, max_w, hi, lo, max_lines, draw, prefer_one_line=True):
    if prefer_one_line:
        for size in range(hi, max(lo, 56) - 1, -2):
            f = ImageFont.truetype(FONT, size)
            if len(wrap(text, f, draw, max_w)) == 1:
                return f, size, [text.strip()]
    for size in range(hi, lo - 1, -2):
        f = ImageFont.truetype(FONT, size)
        lines = wrap(text, f, draw, max_w)
        if len(lines) <= max_lines and not is_orphan(lines):
            return f, size, lines
    f = ImageFont.truetype(FONT, lo)
    return f, lo, wrap(text, f, draw, max_w)


def make_caption(big, sub, accent, path, big_hi=116, sub_hi=58, gone=False, sub_lines_max=2):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # scrim: degradado oscuro suave detrás del texto
    scrim = Image.new("L", (1, H), 0)
    for y in range(H):
        if y < 880:
            a = 0
        elif y < 1400:
            a = int(155 * (y - 880) / 520)
        elif y < 1600:
            a = 155
        else:
            a = int(155 * max(0.0, (1800 - y) / 200))
        scrim.putpixel((0, y), a)
    img.paste(Image.new("RGBA", (W, H), (0, 0, 0, 255)), (0, 0), scrim.resize((W, H)))

    d = ImageDraw.Draw(img)

    big_f, big_s, big_lines = fit(big, SAFE_W, big_hi, 54, 2, d)
    if sub:
        sub_f, sub_s, sub_lines = fit(sub, SAFE_W + 40, sub_hi, 38, sub_lines_max, d,
                                       prefer_one_line=(len(sub) <= 32))
    else:
        sub_f, sub_s, sub_lines = None, 0, []

    lead_big = int(big_s * 1.14)
    lead_sub = int(sub_s * 1.26) if sub_f else 0
    gap = 44 if sub_f else 0
    total_h = lead_big * len(big_lines) + gap + lead_sub * len(sub_lines)

    y = BLOCK_BOTTOM - total_h

    fill_big = (235, 240, 246, 255) if not gone else (200, 212, 224, 255)
    for ln in big_lines:
        tw = d.textlength(ln, font=big_f)
        d.text(((W - tw) / 2, y), ln, font=big_f, fill=fill_big,
               stroke_width=max(4, int(big_s * 0.085)), stroke_fill=(0, 0, 0, 255))
        y += lead_big

    if sub_f:
        y += gap
        col = accent if not gone else (150, 165, 185, 255)
        for ln in sub_lines:
            tw = d.textlength(ln, font=sub_f)
            d.text(((W - tw) / 2, y), ln, font=sub_f, fill=col,
                   stroke_width=max(3, int(sub_s * 0.11)), stroke_fill=(0, 0, 0, 255))
            y += lead_sub

    img.save(path)
    return path


# ------------------------------------------------------------------ render
def build_segment(img, cap, dur, zoom_in, path, fade_in=False):
    frames = max(2, int(round(dur * FPS)))
    z = (f"1+0.11*on/{frames}" if zoom_in else f"1.11-0.11*on/{frames}")
    vf = (
        f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,"
        f"crop={W}:{H},scale=2160:3840,"
        f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
        f"d={frames}:s={W}x{H}:fps={FPS}[bg];"
        f"[bg][1:v]overlay=0:0:format=auto"
        + (",fade=t=in:st=0:d=0.15" if fade_in else "")
        + ",format=yuv420p[v]"
    )
    subprocess.run([FF, "-y", "-loglevel", "error",
                    "-i", img, "-loop", "1", "-i", cap,
                    "-filter_complex", vf, "-map", "[v]",
                    "-t", f"{frames/FPS:.3f}", "-r", str(FPS),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-pix_fmt", "yuv420p", path], check=True)
    return frames


SHORTS = [
    {
        "slug": "short-01-50eur-mes",
        "audio": "short-01-narracion.mp3",
        "accent": (53, 240, 138, 255),
        "segments": [  # (placa, seg, big, sub, zoom_in, estilo)
            ("s1-a.jpg", 2.5, "50 € AL MES",   "NO TE HACE RICO EN 1 MES",  True,  {}),
            ("s1-e.jpg", 4.5, "30 AÑOS",       "→ 61.000 €",                True,  {}),
            ("s1-d.jpg", 5.0, "18.000 €",      "APORTADOS ≈ 61.000 €",      False, {}),
            ("s1-b.jpg", 5.0, "PASO 1",        "FONDO INDEXADO GLOBAL (<0,3 %)", True, {}),
            ("s1-c.jpg", 7.0, "PASO 2",        "AUTOMATIZA EL COBRO", False, {}),
            ("s1-a.jpg", 6.0, "PASO 3",        "NO MIRES EL MERCADO", True, {}),
            ("s1-e.jpg", 5.0, "EDUCACIÓN FINANCIERA", "No es asesoramiento. Rentabilidades pasadas no garantizan resultados futuros.",
                                                                         False, {"gone": True, "big_hi": 86, "sub_hi": 46, "sub_lines": 3}),
            ("s1-f.jpg", 5.6, "PARTE 2",       "SÍGUEME →",                 True,  {}),
        ],
    },
    {
        "slug": "short-02-3-negocios-0eur",
        "audio": "short-02-narracion.mp3",
        "accent": (255, 210, 63, 255),
        "segments": [
            ("s2-d.jpg", 2.5, "0 €",           "NI DINERO NI EXPERIENCIA",  True,  {}),
            ("s2-a.jpg", 2.5, "1 · REVENTA",   "WALLAPOP · VINTED",         True,  {}),
            ("s2-c.jpg", 7.0, "MARGEN ×2-3",   "COMPRA LOTE →\nVENDE PIEZA", False, {}),
            ("s2-b.jpg", 5.0, "2 · VÍDEO CORTO", "NEGOCIOS LOCALES",   True,  {}),
            ("s2-c.jpg", 6.0, "450 €/MES",     "3 CLIENTES × 150 €",        False, {}),
            ("s2-b.jpg", 7.0, "3 · AFILIADOS", "HERRAMIENTAS QUE YA USAS",  True,  {}),
            ("s2-d.jpg", 5.0, "ELIGE 1",       "60 MINUTOS HOY",            False, {}),
            ("s2-a.jpg", 5.1, "COMENTA «NEGOCIO»", "TE MANDO LA CHECKLIST",  True,  {}),
        ],
    },
]


def build(short):
    slug, accent = short["slug"], short["accent"]
    audio = os.path.join(A, short["audio"])
    adur = MP3(audio).info.length

    total_w = sum(s[1] for s in short["segments"])
    target = adur + 0.10                      # el vídeo cubre la narración completa
    durations = [s[1] / total_w * target for s in short["segments"]]

    seg_files, frames_total = [], 0
    for i, (img, _d, big, sub, zi, st) in enumerate(short["segments"]):
        cap = make_caption(big, sub, accent, os.path.join(TMP, f"{slug}-cap{i}.png"),
                           big_hi=st.get("big_hi", 116), sub_hi=st.get("sub_hi", 58),
                           gone=st.get("gone", False), sub_lines_max=st.get("sub_lines", 2))
        seg = os.path.join(TMP, f"{slug}-seg{i}.mp4")
        frames_total += build_segment(os.path.join(A, img), cap, durations[i], zi, seg,
                                      fade_in=(i == 0))
        seg_files.append(seg)
        print(f"  · seg {i+1}/{len(short['segments'])}: {durations[i]:.2f}s  ({img})")

    lst = os.path.join(TMP, f"{slug}-list.txt")
    with open(lst, "w") as f:
        for s in seg_files:
            f.write(f"file '{s}'\n")

    silent = os.path.join(TMP, f"{slug}-silent.mp4")
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                    "-i", lst, "-c", "copy", silent], check=True)

    final = os.path.join(OUT, f"{slug}.mp4")
    vdur = frames_total / FPS
    subprocess.run([FF, "-y", "-loglevel", "error",
                    "-i", silent, "-i", audio,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", f"afade=t=in:st=0:d=0.15,afade=t=out:st={max(0, vdur-0.5):.2f}:d=0.5",
                    "-c:a", "aac", "-b:a", "160k", "-shortest",
                    "-movflags", "+faststart", final], check=True)

    print(f"✅ {final}  {vdur:.1f}s  {os.path.getsize(final)/1e6:.1f} MB")


if __name__ == "__main__":
    for s in SHORTS:
        print(f"▶ {s['slug']}")
        build(s)
    shutil.rmtree(TMP, ignore_errors=True)
