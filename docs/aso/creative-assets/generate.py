#!/usr/bin/env python3
"""Generate App Store Creative Assets (product page header + search results).

Specs (Apple, iOS 27+):
  Header: 3840×1646 (21:9), safe ≈ 1646×661 centered @ (1097, 493)
  Search: 3840×2560 (3:2), safe ≈ 2168×1030 centered @ (836, 765)
No alpha / transparency. Prefer JPEG or RGB PNG.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

OUT = Path(__file__).resolve().parent
ASSETS = Path.home() / ".cursor/projects/Users-moyun-code-foolish-you/assets"

SHOT = {
    "nonogram_zh": ASSETS
    / "Screenshot_iPhone_17_2026-10-26_at_15.22.10-21e06598-6a86-41d8-bdd7-d918b2fa672f.png",
    "sudoku_zh": ASSETS
    / "Screenshot_iPhone_17_2026-10-26_at_15.24.10-0e8384ff-1b55-41db-a856-66cc385aaf2a.png",
    "win_zh": ASSETS
    / "Screenshot_iPhone_17_2026-10-26_at_15.29.07-3c43e366-29f9-4132-a443-17b5d09029b1.png",
    "win_en": ASSETS
    / "Screenshot_iPhone_17_2026-10-26_at_15.29.20-d9bd1480-ecf8-4b2d-8a02-a7b20e9767de.png",
    "binary_en": ASSETS
    / "Screenshot_iPhone_17_2026-10-26_at_15.36.08-ef97b37b-76a0-4628-ab36-3c4765cd6c4f.png",
}

ORANGE = (255, 122, 23)
WHITE = (255, 255, 255)
GRAY = (160, 160, 165)
DARK = (10, 10, 10)

HEADER = (3840, 1646)
HEADER_SAFE = (1097, 493, 1097 + 1646, 493 + 661)
SEARCH = (3840, 2560)
SEARCH_SAFE = (836, 765, 836 + 2168, 765 + 1030)

FONT_CN = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FONT_EN = "/System/Library/Fonts/SFNS.ttf"
FONT_FALLBACK = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"


def font(path: str, size: int, index: int = 0) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype(path, size=size, index=index)
    except OSError:
        try:
            return ImageFont.truetype(FONT_FALLBACK, size=size)
        except OSError:
            return ImageFont.load_default()


def load_rgb(path: Path) -> Image.Image:
    return Image.open(path).convert("RGB")


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle(
        [0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255
    )
    return m


def make_phone(shot: Image.Image, height: int, bezel: int = 14) -> Image.Image:
    aspect = shot.width / shot.height
    screen_h = height - bezel * 2
    screen_w = max(1, int(screen_h * aspect))
    phone_w = screen_w + bezel * 2
    phone_h = height

    phone = Image.new("RGB", (phone_w, phone_h), (22, 22, 24))
    screen = shot.resize((screen_w, screen_h), Image.Resampling.LANCZOS)
    screen = ImageEnhance.Sharpness(screen).enhance(1.3)
    mask = rounded_mask((screen_w, screen_h), radius=max(20, screen_w // 18))
    phone.paste(screen, (bezel, bezel), mask)

    d = ImageDraw.Draw(phone)
    island_w = max(64, screen_w // 3)
    island_h = max(16, screen_h // 42)
    ix = (phone_w - island_w) // 2
    iy = bezel + max(8, screen_h // 55)
    d.rounded_rectangle(
        [ix, iy, ix + island_w, iy + island_h],
        radius=island_h // 2,
        fill=(8, 8, 8),
    )
    d.rounded_rectangle(
        [1, 1, phone_w - 2, phone_h - 2],
        radius=max(32, phone_w // 8),
        outline=(55, 55, 58),
        width=2,
    )
    return phone


def soft_glow(base: Image.Image, cx: int, cy: int, radius: int, color: tuple[int, int, int], strength: float = 0.28) -> Image.Image:
    """Fast radial glow via ellipse + blur + blend."""
    layer = Image.new("RGB", base.size, (0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=color)
    layer = layer.filter(ImageFilter.GaussianBlur(radius // 2))
    return Image.blend(base, layer, strength)


def subtle_grid(img: Image.Image, step: int = 140, alpha: int = 6) -> Image.Image:
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    w, h = img.size
    for x in range(0, w, step):
        d.line([(x, 0), (x, h)], fill=(255, 255, 255, alpha), width=1)
    for y in range(0, h, step):
        d.line([(0, y), (w, y)], fill=(255, 255, 255, alpha), width=1)
    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")


def paste_phone_with_shadow(canvas: Image.Image, phone: Image.Image, xy: tuple[int, int]) -> Image.Image:
    px, py = xy
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        [px + 10, py + 16, px + phone.width + 10, py + phone.height + 16],
        radius=max(28, phone.width // 8),
        fill=(0, 0, 0, 150),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(24))
    out = Image.alpha_composite(canvas.convert("RGBA"), shadow).convert("RGB")
    out.paste(phone, (px, py))
    return out


def save_jpeg(img: Image.Image, path: Path, quality: int = 92) -> None:
    img.convert("RGB").save(path, "JPEG", quality=quality, optimize=True, subsampling=0)
    print(f"wrote {path.name} {img.size}")


def save_png(img: Image.Image, path: Path) -> None:
    img.convert("RGB").save(path, "PNG", optimize=True)
    print(f"wrote {path.name} {img.size}")


def compose_header(lang: str, debug: bool = False) -> Image.Image:
    w, h = HEADER
    canvas = Image.new("RGB", (w, h), DARK)
    canvas = soft_glow(canvas, w // 2, h // 2, 1100, ORANGE, 0.24)
    canvas = soft_glow(canvas, int(w * 0.72), int(h * 0.5), 720, ORANGE, 0.16)
    canvas = subtle_grid(canvas)

    sl, st, sr, sb = HEADER_SAFE
    safe_h = sb - st

    shot = load_rgb(SHOT["sudoku_zh" if lang == "zh" else "binary_en"])
    phone = make_phone(shot, height=safe_h - 40, bezel=14)
    px = sr - phone.width - 28
    py = st + (safe_h - phone.height) // 2
    canvas = paste_phone_with_shadow(canvas, phone, (px, py))

    draw = ImageDraw.Draw(canvas)
    if lang == "zh":
        brand, slogan, sub = "傻了么", "每天一题，毒舌收尾", "数独 · 二进制 · 数绘 · 数回"
        f_brand, f_slogan, f_sub = font(FONT_CN, 118, 1), font(FONT_CN, 54), font(FONT_CN, 34)
    else:
        brand, slogan, sub = "Brainfool", "One puzzle. Sharp send-off.", "Sudoku · Binary · Nonogram · Slitherlink"
        f_brand, f_slogan, f_sub = font(FONT_EN, 110), font(FONT_EN, 48), font(FONT_EN, 32)

    text_x = sl + 36
    brand_h = draw.textbbox((0, 0), brand, font=f_brand)[3]
    slogan_h = draw.textbbox((0, 0), slogan, font=f_slogan)[3]
    sub_h = draw.textbbox((0, 0), sub, font=f_sub)[3]
    block_h = brand_h + 28 + slogan_h + 22 + sub_h
    text_y = st + (safe_h - block_h) // 2

    # Keep text left edge clear of phone — clamp width by measuring
    max_text_right = px - 48
    draw.rounded_rectangle(
        [text_x, text_y + 8, text_x + 14, text_y + brand_h - 8], radius=6, fill=ORANGE
    )
    draw.text((text_x + 36, text_y), brand, font=f_brand, fill=WHITE)
    draw.text((text_x + 36, text_y + brand_h + 28), slogan, font=f_slogan, fill=ORANGE)
    draw.text(
        (text_x + 36, text_y + brand_h + 28 + slogan_h + 22), sub, font=f_sub, fill=GRAY
    )
    _ = max_text_right  # layout reserved

    if debug:
        draw.rectangle(HEADER_SAFE, outline=(0, 255, 80), width=4)

    return canvas


def compose_search(lang: str, debug: bool = False) -> Image.Image:
    w, h = SEARCH
    canvas = Image.new("RGB", (w, h), DARK)
    canvas = soft_glow(canvas, w // 2, int(h * 0.42), 1400, ORANGE, 0.22)
    canvas = soft_glow(canvas, int(w * 0.68), int(h * 0.55), 900, ORANGE, 0.14)
    canvas = subtle_grid(canvas, step=160, alpha=5)

    sl, st, sr, sb = SEARCH_SAFE
    safe_w, safe_h = sr - sl, sb - st

    if lang == "zh":
        game, result = load_rgb(SHOT["nonogram_zh"]), load_rgb(SHOT["win_zh"])
        brand = "傻了么"
        line1, line2 = "打开就是今天这一局", "玩完或认怂，毒舌收尾"
        tag = "每日逻辑 · 全程离线"
        f_brand, f_line, f_tag = font(FONT_CN, 92, 1), font(FONT_CN, 42), font(FONT_CN, 30)
    else:
        game, result = load_rgb(SHOT["binary_en"]), load_rgb(SHOT["win_en"])
        brand = "Brainfool"
        line1, line2 = "Today’s one logic puzzle", "Finish or bail — sharp roast"
        tag = "Daily · Offline · No ads"
        f_brand, f_line, f_tag = font(FONT_EN, 86), font(FONT_EN, 40), font(FONT_EN, 28)

    phone_h = safe_h - 48
    gap = 36
    phone_game = make_phone(game, height=phone_h, bezel=12)
    phone_result = make_phone(result, height=phone_h, bezel=12)
    phones_w = phone_game.width + gap + phone_result.width
    text_budget = int(safe_w * 0.36)
    phones_budget = safe_w - text_budget - 48
    if phones_w > phones_budget:
        scale = phones_budget / phones_w
        phone_h = max(320, int(phone_h * scale))
        phone_game = make_phone(game, height=phone_h, bezel=12)
        phone_result = make_phone(result, height=phone_h, bezel=12)
        phones_w = phone_game.width + gap + phone_result.width

    phones_x = sr - phones_w - 24
    phones_y = st + (safe_h - phone_game.height) // 2
    canvas = paste_phone_with_shadow(canvas, phone_game, (phones_x, phones_y))
    canvas = paste_phone_with_shadow(
        canvas, phone_result, (phones_x + phone_game.width + gap, phones_y)
    )

    draw = ImageDraw.Draw(canvas)
    text_x = sl + 40
    brand_h = draw.textbbox((0, 0), brand, font=f_brand)[3]
    l1_h = draw.textbbox((0, 0), line1, font=f_line)[3]
    l2_h = draw.textbbox((0, 0), line2, font=f_line)[3]
    tag_h = draw.textbbox((0, 0), tag, font=f_tag)[3]
    block_h = brand_h + 24 + l1_h + 14 + l2_h + 26 + tag_h
    text_y = st + (safe_h - block_h) // 2

    draw.rounded_rectangle(
        [text_x, text_y + 6, text_x + 12, text_y + brand_h - 6], radius=5, fill=ORANGE
    )
    draw.text((text_x + 30, text_y), brand, font=f_brand, fill=WHITE)
    draw.text((text_x + 30, text_y + brand_h + 24), line1, font=f_line, fill=WHITE)
    draw.text(
        (text_x + 30, text_y + brand_h + 24 + l1_h + 14), line2, font=f_line, fill=ORANGE
    )
    draw.text(
        (text_x + 30, text_y + brand_h + 24 + l1_h + 14 + l2_h + 26),
        tag,
        font=f_tag,
        fill=GRAY,
    )

    if debug:
        draw.rectangle(SEARCH_SAFE, outline=(0, 255, 80), width=4)

    return canvas


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ("zh", "en"):
        header = compose_header(lang)
        save_jpeg(header, OUT / f"header-{lang}-3840x1646.jpg")
        save_png(header, OUT / f"header-{lang}-3840x1646.png")
        save_jpeg(compose_header(lang, debug=True), OUT / f"_preview-safe-header-{lang}.jpg", 82)

        search = compose_search(lang)
        save_jpeg(search, OUT / f"search-{lang}-3840x2560.jpg")
        save_png(search, OUT / f"search-{lang}-3840x2560.png")
        save_jpeg(compose_search(lang, debug=True), OUT / f"_preview-safe-search-{lang}.jpg", 82)

    # Sanity: modes
    for p in sorted(OUT.glob("*.png")):
        if p.name.startswith("_"):
            continue
        im = Image.open(p)
        assert im.mode == "RGB", p
        print("ok", p.name, im.mode, im.size)


if __name__ == "__main__":
    main()
