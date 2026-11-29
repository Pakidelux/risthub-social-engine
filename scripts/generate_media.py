#!/usr/bin/env python3
"""
RistHub Social Engine — Generatore Automatico di Grafiche (Post, Caroselli, Storie) e Video Reel (.mp4).
Legge un file calendario JSON (es. calendar/week_01.json) e produce tutti gli asset pronti per Meta Graph API.
"""

import argparse
import json
import math
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent
FONT_SANS = BASE_DIR / "assets" / "fonts" / "PlusJakartaSans.ttf"
FONT_SERIF = BASE_DIR / "assets" / "fonts" / "PlayfairDisplay.ttf"
LOGOS_DIR = BASE_DIR / "assets" / "logos"


def sanitize_text(s: str) -> str:
    """Rimuove emoji non supportate dal font grafico per evitare glifi mancanti."""
    if not s:
        return ""
    for k, v in {"1️⃣": "1.", "2️⃣": "2.", "3️⃣": "3.", "4️⃣": "4.", "✓": "•", "✔": "•"}.items():
        s = s.replace(k, v)
    s = re.sub(r"[\U00010000-\U0010ffff\u2600-\u27bf\ufe0f]", "", s)
    return "\n".join(re.sub(r" {2,}", " ", ln).strip() for ln in s.split("\n"))


def hex_to_rgb(h: str, alpha: int = None):
    h = h.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return (r, g, b) if alpha is None else (r, g, b, alpha)


def load_font(size: int, weight: int = 700, serif: bool = False) -> ImageFont.FreeTypeFont:
    font_path = FONT_SERIF if (serif and FONT_SERIF.exists()) else FONT_SANS
    if font_path.exists():
        f = ImageFont.truetype(str(font_path), size)
        try:
            axes = f.get_variation_axes()
            if axes:
                lo, hi = axes[0]["minimum"], axes[0]["maximum"]
                f.set_variation_by_axes([max(lo, min(hi, weight))])
        except Exception:
            pass
        return f
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    text = sanitize_text(text)
    lines = []
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            lines.append("")
            continue
        words = paragraph.split(" ")
        current = ""
        for w in words:
            test = f"{current} {w}".strip()
            bbox = draw.textbbox((0, 0), test, font=font)
            if (bbox[2] - bbox[0]) <= max_width or not current:
                current = test
            else:
                lines.append(current)
                current = w
        if current:
            lines.append(current)
    return lines


def draw_Brand_Badge(canvas: Image.Image, brand_key: str, brand_cfg: dict, x: int, y: int, light_mode: bool = False):
    """Disegna l'intestazione brand coerente per tutti i 4 progetti RistHub."""
    draw = ImageDraw.Draw(canvas, "RGBA")
    primary = hex_to_rgb(brand_cfg["primary_color"])
    accent = hex_to_rgb(brand_cfg["accent_color"])
    text_col = (255, 255, 255) if light_mode else primary
    sub_col = (225, 225, 225) if light_mode else (100, 110, 120)

    badge_size = 76
    logo_map = {
        "academy": LOGOS_DIR / "academy_logo.png",
        "ristoinfluencer": LOGOS_DIR / "ristoinfluencer_logo.png",
    }

    if brand_key in logo_map and logo_map[brand_key].exists():
        logo_img = Image.open(logo_map[brand_key]).convert("RGBA")
        logo_img = ImageOps.fit(logo_img, (badge_size, badge_size), method=Image.Resampling.LANCZOS)
        mask = Image.new("L", (badge_size, badge_size), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, badge_size, badge_size), fill=255)
        # Bordo sottile attorno al logo
        draw.ellipse((x - 3, y - 3, x + badge_size + 3, y + badge_size + 3), fill=accent)
        canvas.paste(logo_img, (x, y), mask)
    else:
        # Monogramma vettoriale pulito (RH per RistHub, RT per RistoTurni)
        bg_fill = accent if brand_key == "ristoturni" else primary
        fg_fill = (15, 23, 42) if brand_key == "ristoturni" else (255, 250, 242)
        draw.rounded_rectangle((x, y, x + badge_size, y + badge_size), radius=20, fill=bg_fill)
        mono_text = "RT" if brand_key == "ristoturni" else "RH"
        f_mono = load_font(32, weight=800)
        bb = draw.textbbox((0, 0), mono_text, font=f_mono)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        draw.text((x + (badge_size - tw) // 2, y + (badge_size - th) // 2 - 4), mono_text, font=f_mono, fill=fg_fill)

    f_name = load_font(30, weight=800)
    f_url = load_font(21, weight=500)
    draw.text((x + badge_size + 20, y + 6), brand_cfg["name"], font=f_name, fill=text_col)
    clean_url = brand_cfg["url"].replace("https://", "")
    draw.text((x + badge_size + 20, y + 43), clean_url, font=f_url, fill=sub_col)


def load_cropped_photo(photo_name: str, target_w: int, target_h: int) -> Image.Image:
    p = LOGOS_DIR / photo_name
    if p.exists():
        img = Image.open(p).convert("RGB")
        return ImageOps.fit(img, (target_w, target_h), method=Image.Resampling.LANCZOS)
    fallback = Image.new("RGB", (target_w, target_h), (40, 35, 32))
    return fallback


def render_feed_slide(
    brand_key: str,
    brand_cfg: dict,
    slide: dict,
    photo_asset: str,
    slide_idx: int,
    total_slides: int,
    out_path: Path,
):
    """Genera un post o slide di carosello formato verticale 4:5 (1080x1350) ad alto impatto."""
    W, H = 1080, 1350
    bg_rgb = hex_to_rgb(brand_cfg["bg_color"])
    primary_rgb = hex_to_rgb(brand_cfg["primary_color"])
    accent_rgb = hex_to_rgb(brand_cfg["accent_color"])
    dark_text = hex_to_rgb(brand_cfg["text_dark"])

    canvas = Image.new("RGB", (W, H), bg_rgb)
    draw = ImageDraw.Draw(canvas, "RGBA")

    # Decorazione geometrica morbida di sfondo
    draw.ellipse((W - 360, -180, W + 240, 420), fill=hex_to_rgb(brand_cfg["accent_color"], 22))
    draw.ellipse((-240, H - 420, 340, H + 160), fill=hex_to_rgb(brand_cfg["primary_color"], 16))

    # Top bar accent
    draw.rectangle((0, 0, W, 14), fill=accent_rgb)

    # Header brand
    pad_x = 76
    draw_Brand_Badge(canvas, brand_key, brand_cfg, pad_x, 54, light_mode=False)

    # Indicatore Carosello in alto a destra
    if total_slides > 1:
        pill_txt = f"{slide_idx + 1} / {total_slides}"
        f_pill = load_font(23, weight=700)
        bb = draw.textbbox((0, 0), pill_txt, font=f_pill)
        pw = (bb[2] - bb[0]) + 40
        draw.rounded_rectangle((W - pad_x - pw, 68, W - pad_x, 116), radius=24, fill=primary_rgb)
        draw.text((W - pad_x - pw + 20, 77), pill_txt, font=f_pill, fill=(255, 255, 255))

    # Immagine fotografica editoriale sul primo post o con layout card pulito sulle slide interne
    y_cursor = 168
    if slide_idx == 0:
        img_w, img_h = W - 2 * pad_x, 420
        photo = load_cropped_photo(photo_asset, img_w, img_h)
        mask = Image.new("L", (img_w, img_h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, img_w, img_h), radius=32, fill=255)
        # Ombra leggera
        shadow = Image.new("RGBA", (img_w + 16, img_h + 16), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle((8, 10, img_w + 8, img_h + 10), radius=32, fill=(0, 0, 0, 38))
        shadow = shadow.filter(ImageFilter.GaussianBlur(8))
        canvas.paste(shadow, (pad_x - 8, y_cursor - 4), shadow)
        canvas.paste(photo, (pad_x, y_cursor), mask)
        y_cursor += img_h + 44
    else:
        # Card editoriale per le slide interne del carosello (massima leggibilità)
        draw.rounded_rectangle(
            (pad_x, y_cursor, W - pad_x, H - 230),
            radius=36,
            fill=(255, 255, 255, 235),
            outline=hex_to_rgb(brand_cfg["accent_color"], 75),
            width=3,
        )
        # Striscia laterale d'accento
        draw.rounded_rectangle((pad_x, y_cursor + 48, pad_x + 12, y_cursor + 210), radius=6, fill=accent_rgb)
        y_cursor += 64

    inner_x = pad_x + (46 if slide_idx > 0 else 0)
    max_text_w = W - 2 * inner_x

    # Badge categoria
    badge_txt = sanitize_text(slide.get("badge", "")).upper()
    if badge_txt:
        f_badge = load_font(22, weight=800)
        bb = draw.textbbox((0, 0), badge_txt, font=f_badge)
        bw = (bb[2] - bb[0]) + 36
        badge_bg = accent_rgb if brand_key != "ristoturni" else primary_rgb
        badge_fg = (255, 255, 255) if brand_key != "ristoturni" else accent_rgb
        draw.rounded_rectangle((inner_x, y_cursor, inner_x + bw, y_cursor + 46), radius=12, fill=badge_bg)
        draw.text((inner_x + 18, y_cursor + 9), badge_txt, font=f_badge, fill=badge_fg)
        y_cursor += 68

    # Headline principale (adatta dimensione se molto lunga)
    headline = slide.get("headline", "")
    h_size = 54 if slide_idx == 0 else 58
    if len(headline) > 72:
        h_size = 46
    f_head = load_font(h_size, weight=800)
    h_lines = wrap_text(draw, headline, f_head, max_text_w)
    for line in h_lines:
        draw.text((inner_x, y_cursor), line, font=f_head, fill=dark_text)
        y_cursor += int(h_size * 1.24)

    y_cursor += 22

    # Subheadline
    sub = slide.get("subheadline", "")
    s_size = 31 if slide_idx == 0 else 34
    f_sub = load_font(s_size, weight=500)
    sub_col = (65, 72, 82)
    s_lines = wrap_text(draw, sub, f_sub, max_text_w)
    for line in s_lines:
        if not line:
            y_cursor += 16
            continue
        draw.text((inner_x, y_cursor), line, font=f_sub, fill=sub_col)
        y_cursor += int(s_size * 1.38)

    # Footer / CTA Pill in basso fisso
    cta_txt = slide.get("cta", "")
    if cta_txt:
        cta_y = H - 148
        f_cta = load_font(27, weight=800)
        cta_bg = primary_rgb
        cta_fg = accent_rgb if brand_key == "ristoturni" else (255, 255, 255)
        draw.rounded_rectangle((pad_x, cta_y, W - pad_x, cta_y + 84), radius=24, fill=cta_bg)
        bb = draw.textbbox((0, 0), cta_txt, font=f_cta)
        tw = bb[2] - bb[0]
        draw.text(((W - tw) // 2, cta_y + 24), cta_txt, font=f_cta, fill=cta_fg)

    # Pallini di scorrimento carosello
    if total_slides > 1:
        dot_y = H - 38
        total_dots_w = total_slides * 16 + (total_slides - 1) * 12
        start_dx = (W - total_dots_w) // 2
        for i in range(total_slides):
            col = accent_rgb if i == slide_idx else (195, 190, 182)
            r = 8 if i == slide_idx else 6
            draw.ellipse((start_dx - r, dot_y - r, start_dx + r, dot_y + r), fill=col)
            start_dx += 28

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="PNG", optimize=True)


def render_story(brand_key: str, brand_cfg: dict, slide: dict, photo_asset: str, out_path: Path):
    """Genera una Storia 9:16 (1080x1920) rispettando le Safe Zone superiori (250px) e inferiori (280px)."""
    W, H = 1080, 1920
    primary_rgb = hex_to_rgb(brand_cfg["primary_color"])
    accent_rgb = hex_to_rgb(brand_cfg["accent_color"])

    # Sfondo fotografico oscurato e sfocato con card centrale nitida
    bg_photo = load_cropped_photo(photo_asset, W, H).filter(ImageFilter.GaussianBlur(14))
    overlay = Image.new("RGBA", (W, H), hex_to_rgb(brand_cfg["primary_color"], 212))
    canvas = Image.alpha_composite(bg_photo.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(canvas, "RGBA")

    pad_x = 76
    # Safe zone top: partiamo a y=240
    draw_Brand_Badge(canvas, brand_key, brand_cfg, pad_x, 240, light_mode=True)

    # Mini foto nitida nel riquadro superiore
    hero_y = 356
    hero_w, hero_h = W - 2 * pad_x, 420
    sharp_photo = load_cropped_photo(photo_asset, hero_w, hero_h)
    mask = Image.new("L", (hero_w, hero_h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, hero_w, hero_h), radius=34, fill=255)
    canvas.paste(sharp_photo, (pad_x, hero_y), mask)

    # Card chiara centrale ad altissima leggibilità
    card_top = hero_y + hero_h - 36
    card_bottom = H - 300
    draw.rounded_rectangle(
        (pad_x, card_top, W - pad_x, card_bottom),
        radius=38,
        fill=hex_to_rgb(brand_cfg["bg_color"], 252),
    )

    inner_x = pad_x + 52
    max_w = W - 2 * inner_x
    yc = card_top + 54

    badge_txt = sanitize_text(slide.get("badge", "")).upper()
    if badge_txt:
        f_b = load_font(23, weight=800)
        bb = draw.textbbox((0, 0), badge_txt, font=f_b)
        bw = (bb[2] - bb[0]) + 36
        draw.rounded_rectangle((inner_x, yc, inner_x + bw, yc + 48), radius=12, fill=accent_rgb)
        fg_b = (15, 23, 42) if brand_key == "ristoturni" else (255, 255, 255)
        draw.text((inner_x + 18, yc + 10), badge_txt, font=f_b, fill=fg_b)
        yc += 72

    headline = slide.get("headline", "")
    f_h = load_font(52 if len(headline) < 65 else 45, weight=800)
    for line in wrap_text(draw, headline, f_h, max_w):
        draw.text((inner_x, yc), line, font=f_h, fill=hex_to_rgb(brand_cfg["text_dark"]))
        yc += int(f_h.size * 1.23)

    yc += 24
    sub = slide.get("subheadline", "")
    f_s = load_font(32, weight=500)
    for line in wrap_text(draw, sub, f_s, max_w):
        if not line:
            yc += 14
            continue
        draw.text((inner_x, yc), line, font=f_s, fill=(65, 72, 82))
        yc += int(32 * 1.38)

    # Pulsante CTA dentro la safe zone inferiore
    cta_txt = slide.get("cta", "")
    if cta_txt:
        cta_y = card_bottom - 122
        draw.rounded_rectangle((inner_x, cta_y, W - inner_x, cta_y + 84), radius=24, fill=accent_rgb)
        f_cta = load_font(26, weight=800)
        fg_cta = (15, 23, 42) if brand_key == "ristoturni" else (255, 255, 255)
        bb = draw.textbbox((0, 0), cta_txt, font=f_cta)
        tw = bb[2] - bb[0]
        draw.text(((W - tw) // 2, cta_y + 24), cta_txt, font=f_cta, fill=fg_cta)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="PNG", optimize=True)


def render_reel_scene_frame(
    brand_key: str,
    brand_cfg: dict,
    scene: dict,
    photo_asset: str,
    scene_idx: int,
    total_scenes: int,
    progress_ratio: float,
    zoom_ratio: float,
) -> Image.Image:
    """Genera un singolo fotogramma 1080x1920 del Reel con layout editoriale pulito, Ken Burns e barra progresso."""
    W, H = 1080, 1920
    primary_rgb = hex_to_rgb(brand_cfg["primary_color"])
    accent_rgb = hex_to_rgb(brand_cfg["accent_color"])

    canvas = Image.new("RGB", (W, H), primary_rgb)
    draw = ImageDraw.Draw(canvas, "RGBA")
    pad_x = 76

    # Decorazione morbida di sfondo
    draw.ellipse((W - 340, -120, W + 220, 440), fill=hex_to_rgb(brand_cfg["accent_color"], 30))

    # Header brand + progress bar in alto (nessuna sovrapposizione sui volti!)
    draw_Brand_Badge(canvas, brand_key, brand_cfg, pad_x, 140, light_mode=True)

    bar_y = 242
    seg_gap = 14
    seg_w = (W - 2 * pad_x - seg_gap * (total_scenes - 1)) // total_scenes
    for s_i in range(total_scenes):
        sx = pad_x + s_i * (seg_w + seg_gap)
        draw.rounded_rectangle((sx, bar_y, sx + seg_w, bar_y + 10), radius=5, fill=(255, 255, 255, 55))
        if s_i < scene_idx:
            draw.rounded_rectangle((sx, bar_y, sx + seg_w, bar_y + 10), radius=5, fill=accent_rgb)
        elif s_i == scene_idx:
            fill_w = max(10, int(seg_w * progress_ratio))
            draw.rounded_rectangle((sx, bar_y, sx + fill_w, bar_y + 10), radius=5, fill=accent_rgb)

    # Finestra fotografica animata (Ken Burns) in riquadro stondato 928x580
    vp_w, vp_h = W - 2 * pad_x, 580
    vp_y = 286
    zw, zh = int(vp_w * zoom_ratio), int(vp_h * zoom_ratio)
    raw_photo = load_cropped_photo(photo_asset, zw, zh)
    left = (zw - vp_w) // 2
    top = (zh - vp_h) // 2
    cropped_vp = raw_photo.crop((left, top, left + vp_w, top + vp_h))

    mask = Image.new("L", (vp_w, vp_h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, vp_w, vp_h), radius=34, fill=255)
    draw.rounded_rectangle((pad_x - 3, vp_y - 3, pad_x + vp_w + 3, vp_y + vp_h + 3), radius=36, fill=hex_to_rgb(brand_cfg["accent_color"], 110))
    canvas.paste(cropped_vp, (pad_x, vp_y), mask)

    # Area testo inferiore (y = 918 .. 1620, dentro safe zone Reel!)
    yc = 924
    badge_txt = sanitize_text(scene.get("badge", "")).upper()
    if badge_txt:
        f_b = load_font(24, weight=800)
        bb = draw.textbbox((0, 0), badge_txt, font=f_b)
        bw = (bb[2] - bb[0]) + 40
        draw.rounded_rectangle((pad_x, yc, pad_x + bw, yc + 52), radius=14, fill=accent_rgb)
        fg_b = (15, 23, 42) if brand_key == "ristoturni" else (255, 255, 255)
        draw.text((pad_x + 20, yc + 11), badge_txt, font=f_b, fill=fg_b)
        yc += 82

    f_h = load_font(58, weight=800)
    for line in wrap_text(draw, scene.get("headline", ""), f_h, W - 2 * pad_x):
        draw.text((pad_x, yc), line, font=f_h, fill=(255, 255, 255))
        yc += 74

    yc += 26
    f_sub = load_font(34, weight=500)
    for line in wrap_text(draw, scene.get("subtext", ""), f_sub, W - 2 * pad_x):
        draw.text((pad_x, yc), line, font=f_sub, fill=(226, 232, 240))
        yc += 48

    # Pill finale sulla scena conclusiva
    if scene_idx == total_scenes - 1:
        cta_y = 1500
        draw.rounded_rectangle((pad_x, cta_y, W - pad_x, cta_y + 90), radius=26, fill=accent_rgb)
        f_cta = load_font(29, weight=800)
        cta_label = f"SCOPRI DI PIÙ → {brand_cfg['url'].replace('https://', '')}"
        fg_c = (15, 23, 42) if brand_key == "ristoturni" else (255, 255, 255)
        bb = draw.textbbox((0, 0), cta_label, font=f_cta)
        draw.text(((W - (bb[2] - bb[0])) // 2, cta_y + 26), cta_label, font=f_cta, fill=fg_c)

    return canvas


def get_ffmpeg_bin() -> str:
    sys_ff = shutil.which("ffmpeg")
    if sys_ff:
        return sys_ff
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def render_reel_mp4(brand_key: str, brand_cfg: dict, item: dict, out_path: Path):
    """Genera un Reel .mp4 1080x1920 H.264 + AAC da 14.4 secondi (4 scene x 3.6s @ 15fps -> 30fps) compatibile con Meta Graph API."""
    ffmpeg_bin = get_ffmpeg_bin()
    scenes = item.get("scenes", [])
    photo_asset = item.get("photo_asset", "photo_network.webp")
    fps_render = 15
    sec_per_scene = 3.6
    frames_per_scene = int(fps_render * sec_per_scene)
    total_duration = sec_per_scene * len(scenes)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        frame_idx = 0
        # Alterniamo foto coerenti per dare movimento tra le scene
        alt_photos = {
            "risthub": ["photo_network.webp", "photo_turni.webp", "photo_academy.webp", "risthub_hero.png"],
            "academy": ["photo_academy.webp", "risthub_hero.png", "ristoturni_cucina.webp", "photo_academy.webp"],
            "ristoturni": ["photo_bar.webp", "ristoturni_sala.webp", "ristoturni_cucina.webp", "photo_pizzeria.webp"],
            "ristoinfluencer": ["photo_creator.webp", "photo_pizzeria.webp", "ristoturni_sala.webp", "photo_creator.webp"],
        }.get(brand_key, [photo_asset] * len(scenes))

        for s_idx, scene in enumerate(scenes):
            scene_photo = alt_photos[s_idx % len(alt_photos)]
            for f in range(frames_per_scene):
                prog = f / max(1, frames_per_scene - 1)
                zoom = 1.02 + 0.08 * math.sin(prog * math.pi / 2)
                img = render_reel_scene_frame(
                    brand_key=brand_key,
                    brand_cfg=brand_cfg,
                    scene=scene,
                    photo_asset=scene_photo,
                    scene_idx=s_idx,
                    total_scenes=len(scenes),
                    progress_ratio=prog,
                    zoom_ratio=zoom,
                )
                img.save(tmp / f"frame_{frame_idx:04d}.jpg", quality=92)
                if s_idx == 0 and f == 10:
                    # Salva anche la cover PNG del Reel per anteprime rapide
                    cover_path = out_path.with_suffix(".cover.png")
                    img.save(cover_path, format="PNG")
                frame_idx += 1

        # Codifica MP4 H.264 (yuv420p) + traccia audio armonica soft AAC richiesta da Instagram Reels
        cmd = [
            ffmpeg_bin,
            "-y",
            "-framerate", str(fps_render),
            "-i", str(tmp / "frame_%04d.jpg"),
            "-f", "lavfi",
            "-i", f"sine=frequency=220:duration={total_duration},volume=0.015,afade=t=in:st=0:d=1,afade=t=out:st={total_duration-1.2}:d=1.2",
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "22",
            "-r", "30",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "128k",
            "-shortest",
            "-movflags", "+faststart",
            str(out_path),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def generate_all(calendar_path: Path):
    data = json.loads(calendar_path.read_text(encoding="utf-8"))
    brands = data["brands"]
    items = data["items"]
    print(f"Generazione asset per '{data['calendar_name']}' ({len(items)} elementi)...")

    for item in items:
        b_key = item["brand"]
        b_cfg = brands[b_key]
        fmt = item["format"]
        files = item["media_files"]
        photo = item.get("photo_asset", "photo_network.webp")

        if fmt in ("post", "carousel"):
            slides = item["slides"]
            for idx, (slide, rel_file) in enumerate(zip(slides, files)):
                render_feed_slide(b_key, b_cfg, slide, photo, idx, len(slides), BASE_DIR / rel_file)
            print(f"  [OK] {fmt.upper():8s} -> {item['id']} ({len(slides)} slide)")
        elif fmt == "story":
            render_story(b_key, b_cfg, item["slides"][0], photo, BASE_DIR / files[0])
            print(f"  [OK] STORY    -> {item['id']}")
        elif fmt == "reel":
            render_reel_mp4(b_key, b_cfg, item, BASE_DIR / files[0])
            print(f"  [OK] REEL MP4 -> {item['id']} ({files[0]})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Genera grafiche e video Reel dal calendario JSON.")
    parser.add_argument("--calendar", default=str(BASE_DIR / "calendar" / "week_01.json"), help="Percorso al file JSON del calendario")
    args = parser.parse_args()
    generate_all(Path(args.calendar))
