#!/usr/bin/env python3
"""Generate App Store iPhone 6.1″/6.3″ marketing screenshots (1206×2622).

ASC “Dynamic Island · medium” / 6.1″–6.3″ slot accepts 1206×2622 (and
1179×2556). 1290×2796 is the old 6.5″/6.7″ size and is rejected there.

Uses clean (no DEV bar) source captures. Marketing frame: dark canvas +
orange glow + caption band + phone bezel. JPEG only (no alpha).
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

OUT = Path(__file__).resolve().parent
SOURCES_EN = OUT / "sources-en"
# Prefer freshly captured clean set when present
SOURCES_EN_CLEAN = SOURCES_EN / "clean"
# Fallback if Maestro sources missing
ASSETS = Path.home() / ".cursor/projects/Users-moyun-code-foolish-you/assets"
QA22 = (
    Path(__file__).resolve().parents[2]
    / "docs/qa/v2.2-gentle-growth/evidence/20260620/screenshots"
)

# App Store Connect: iPhone 6.1″ / 6.3″ (Dynamic Island · medium)
SIZE = (1206, 2622)
SIZE_TAG = f"{SIZE[0]}x{SIZE[1]}"
# Simulator 1206×2622: crop collapsed DEV bar + home indicator
SOURCE_BOTTOM_CROP = 96

ORANGE = (255, 122, 23)
WHITE = (255, 255, 255)
GRAY = (168, 168, 172)
MUTED = (110, 110, 116)
DARK = (8, 8, 10)

FONT_CN = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FONT_EN = "/System/Library/Fonts/SFNS.ttf"
FONT_FALLBACK = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"


def _pick(*candidates: Path | None) -> Path:
    for p in candidates:
        if p is not None and p.exists():
            return p
    raise FileNotFoundError(f"No shot among: {candidates}")


def resolve_shots() -> dict[str, Path]:
    """Prefer Maestro EN captures under sources-en/ (any nested run dir)."""
    found: dict[str, Path] = {}
    roots = [SOURCES_EN_CLEAN, SOURCES_EN] if SOURCES_EN_CLEAN.exists() else [SOURCES_EN]
    for root in roots:
        if not root.exists():
            continue
        for p in root.rglob("*.png"):
            name = p.stem
            for key, needle in (
                ("binary", "01-board-binary"),
                ("sudoku", "03-sudoku"),
                ("nonogram", "04-nonogram"),
                ("win_en", "02-roast"),
                ("calendar_en", "05-calendar"),
                ("bail_en", "06-bail"),
            ):
                if needle in name and key not in found:
                    found[key] = p
        if len(found) >= 6:
            break
    return {
        "binary": _pick(
            found.get("binary"),
            ASSETS
            / "Screenshot_iPhone_17_2026-10-26_at_15.36.08-ef97b37b-76a0-4628-ab36-3c4765cd6c4f.png",
        ),
        "sudoku": _pick(
            found.get("sudoku"),
            ASSETS
            / "Screenshot_iPhone_17_2026-10-26_at_15.24.10-0e8384ff-1b55-41db-a856-66cc385aaf2a.png",
        ),
        "nonogram": _pick(
            found.get("nonogram"),
            ASSETS
            / "Screenshot_iPhone_17_2026-10-26_at_15.22.10-21e06598-6a86-41d8-bdd7-d918b2fa672f.png",
        ),
        "win_en": _pick(
            found.get("win_en"),
            QA22 / "08-i18n-en-result-growth-line.png",
        ),
        "calendar_en": _pick(
            found.get("calendar_en"),
            QA22 / "08-i18n-en-calendar-delta.png",
        ),
        "bail_en": _pick(
            found.get("bail_en"),
            ASSETS
            / "Screenshot_iPhone_17_2026-10-26_at_15.40.12-fa52c277-5a11-4fe6-896b-8d82f0b1d920.png",
        ),
    }


def font(path: str, size: int, index: int = 0) -> ImageFont.ImageFont:
    try:
        return ImageFont.truetype(path, size=size, index=index)
    except OSError:
        try:
            return ImageFont.truetype(FONT_FALLBACK, size=size)
        except OSError:
            return ImageFont.load_default()


def load_rgb(path: Path, *, crop_dev_bar: bool = True) -> Image.Image:
    if not path.exists():
        raise FileNotFoundError(path)
    im = Image.open(path).convert("RGB")
    # Maestro sim shots (tall phone) often include collapsed DEV strip.
    if crop_dev_bar and im.height >= 2000:
        im = im.crop((0, 0, im.width, im.height - SOURCE_BOTTOM_CROP))
    return im


def soft_glow(
    base: Image.Image,
    cx: int,
    cy: int,
    radius: int,
    color: tuple[int, int, int],
    strength: float = 0.22,
) -> Image.Image:
    layer = Image.new("RGB", base.size, (0, 0, 0))
    ImageDraw.Draw(layer).ellipse(
        [cx - radius, cy - radius, cx + radius, cy + radius], fill=color
    )
    layer = layer.filter(ImageFilter.GaussianBlur(max(40, radius // 2)))
    return Image.blend(base, layer, strength)


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle(
        [0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255
    )
    return m


def make_phone(shot: Image.Image, height: int, bezel: int = 12) -> Image.Image:
    """iPhone-like frame: continuous outer round corners (RGBA), thin dark bezel."""
    aspect = shot.width / shot.height
    screen_h = max(1, height - bezel * 2)
    screen_w = max(1, int(screen_h * aspect))
    phone_w = screen_w + bezel * 2
    phone_h = screen_h + bezel * 2
    # Continuous curve: outer radius > screen radius by exactly bezel.
    outer_r = max(52, phone_w * 22 // 100)
    screen_r = max(40, outer_r - bezel)

    phone = Image.new("RGBA", (phone_w, phone_h), (0, 0, 0, 0))
    # Matte black chassis (no gray “ear” fill outside the curve).
    body = Image.new("RGBA", (phone_w, phone_h), (12, 12, 14, 255))
    body.putalpha(rounded_mask((phone_w, phone_h), radius=outer_r))
    phone = Image.alpha_composite(phone, body)

    screen = shot.resize((screen_w, screen_h), Image.Resampling.LANCZOS)
    screen = ImageEnhance.Sharpness(screen).enhance(1.2).convert("RGBA")
    screen.putalpha(rounded_mask((screen_w, screen_h), radius=screen_r))
    phone.alpha_composite(screen, (bezel, bezel))
    return phone


def paste_phone(canvas: Image.Image, phone: Image.Image, xy: tuple[int, int]) -> Image.Image:
    px, py = xy
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sil = Image.new("RGBA", phone.size, (0, 0, 0, 0))
    sil.paste((0, 0, 0, 140), (0, 0), phone.split()[-1])
    shadow.paste(sil, (px + 8, py + 16), sil)
    shadow = shadow.filter(ImageFilter.GaussianBlur(24))
    out = Image.alpha_composite(canvas.convert("RGBA"), shadow)
    out.alpha_composite(phone, (px, py))
    return out.convert("RGB")


def wrap_text(
    draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.ImageFont, max_w: int
) -> list[str]:
    """Greedy wrap; Chinese wraps by char when needed."""
    if draw.textlength(text, font=fnt) <= max_w:
        return [text]
    # Prefer spaces for EN; otherwise char wrap
    if " " in text:
        words = text.split(" ")
        lines: list[str] = []
        cur = ""
        for w in words:
            trial = w if not cur else f"{cur} {w}"
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines
    lines = []
    cur = ""
    for ch in text:
        trial = cur + ch
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def compose(
    shot: Image.Image,
    *,
    headline: str,
    sub: str,
    lang: str,
) -> Image.Image:
    w, h = SIZE
    canvas = Image.new("RGB", (w, h), DARK)
    canvas = soft_glow(canvas, w // 2, int(h * 0.55), 980, ORANGE, 0.20)
    canvas = soft_glow(canvas, int(w * 0.2), int(h * 0.18), 520, ORANGE, 0.10)

    # Caption band (scaled from prior 1290×2796 layout)
    pad_x = 68
    top = 90
    max_text_w = w - pad_x * 2
    if lang == "zh":
        f_h, f_s = font(FONT_CN, 60, 1), font(FONT_CN, 32)
    else:
        f_h, f_s = font(FONT_EN, 54), font(FONT_EN, 28)

    draw = ImageDraw.Draw(canvas)
    h_lines = wrap_text(draw, headline, f_h, max_text_w)
    s_lines = wrap_text(draw, sub, f_s, max_text_w)

    y = top
    # Accent bar
    bar_h = sum(draw.textbbox((0, 0), ln, font=f_h)[3] for ln in h_lines) + 8 * (len(h_lines) - 1)
    draw.rounded_rectangle([pad_x, y + 6, pad_x + 12, y + bar_h - 6], radius=6, fill=ORANGE)

    tx = pad_x + 32
    for ln in h_lines:
        draw.text((tx, y), ln, font=f_h, fill=WHITE)
        y += draw.textbbox((0, 0), ln, font=f_h)[3] + 8
    y += 16
    for ln in s_lines:
        draw.text((tx, y), ln, font=f_s, fill=ORANGE)
        y += draw.textbbox((0, 0), ln, font=f_s)[3] + 6

    caption_bottom = y + 32

    # Phone fills remaining vertical space with margins
    bottom_margin = 64
    phone_max_h = h - caption_bottom - bottom_margin
    phone = make_phone(shot, height=phone_max_h, bezel=16)
    # Cap width so side margins stay ≥ 44
    max_phone_w = w - 88
    if phone.width > max_phone_w:
        scale = max_phone_w / phone.width
        phone = make_phone(shot, height=int(phone_max_h * scale), bezel=16)

    px = (w - phone.width) // 2
    py = caption_bottom + (h - caption_bottom - bottom_margin - phone.height) // 2
    canvas = paste_phone(canvas, phone, (px, py))
    return canvas


def save(img: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(path, "JPEG", quality=92, optimize=True, subsampling=0)
    print(f"wrote {path.relative_to(OUT.parent.parent.parent)} {img.size}")


# Storyboard. No IQ / leaderboard claims.
FRAMES_EN: list[dict] = [
    {
        "id": "01-board",
        "shot": "binary",
        "headline": "One logic puzzle a day",
        "sub": "Open the app. The board is already waiting.",
    },
    {
        "id": "02-roast",
        "shot": "win_en",
        "headline": "Sharp send-off",
        "sub": "Finish or bail — then a roast with personality.",
    },
    {
        "id": "03-four-types",
        "shot": "sudoku",
        "headline": "Four logics. Still one deal.",
        "sub": "Sudoku · Takuzu · Nonogram · Slitherlink",
    },
    {
        "id": "04-carry",
        "shot": "nonogram",
        "headline": "Cross midnight. Same board.",
        "sub": "Unfinished puzzles carry — no silent swap.",
    },
    {
        "id": "05-calendar",
        "shot": "calendar_en",
        "headline": "A gentle month of puzzles",
        "sub": "Streak shields · calendar · gallery. No leaderboards.",
    },
    {
        "id": "06-offline-bail",
        "shot": "bail_en",
        "headline": "Fully offline. Zero ads.",
        "sub": "Progress stays on device. Bail today — it waits.",
    },
]

FRAMES_ZH: list[dict] = [
    {
        "id": "01-board",
        "shot": "binary",
        "headline": "打开就是今天这一局",
        "sub": "系统替你选题 · 不用翻关卡海",
    },
    {
        "id": "02-roast",
        "shot": "win_en",
        "headline": "每天一题，毒舌收尾",
        "sub": "通关或认怂，都有一句带刺的收场",
    },
    {
        "id": "03-four-types",
        "shot": "sudoku",
        "headline": "四种正经谜题，仍是一天一局",
        "sub": "数独 · 二进制 · 数绘 · 数回",
    },
    {
        "id": "04-carry",
        "shot": "nonogram",
        "headline": "未完成？跨天继续",
        "sub": "同一盘、同一进度 · 通关后再迎新题",
    },
    {
        "id": "05-calendar",
        "shot": "calendar_en",
        "headline": "温和的一个月",
        "sub": "连签护盾 · 月历四态 · 生成本月图鉴",
    },
    {
        "id": "06-offline-bail",
        "shot": "bail_en",
        "headline": "全程离线，无广告",
        "sub": "进度本机保存 · 认怂也算认真过今天",
    },
]


def _render_locale(shots: dict[str, Path], frames: list[dict], lang: str) -> Path:
    out_dir = OUT / lang
    # Drop obsolete size filenames so ASC uploads cannot pick the wrong set.
    for stale in out_dir.glob(f"*-{lang}-*.jpg"):
        stale.unlink(missing_ok=True)
    for i, fr in enumerate(frames, 1):
        shot = load_rgb(shots[fr["shot"]])
        img = compose(shot, headline=fr["headline"], sub=fr["sub"], lang=lang)
        slug = fr["id"].split("-", 1)[1]
        name = f"{i:02d}-{slug}-{lang}-{SIZE_TAG}.jpg"
        save(img, out_dir / name)

    tiles = sorted(out_dir.glob(f"*-{lang}-{SIZE_TAG}.jpg"))
    if len(tiles) == 6:
        tw, th = 201, 437
        sheet = Image.new("RGB", (tw * 6 + 40, th + 40), DARK)
        for i, p in enumerate(tiles):
            im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
            sheet.paste(im, (20 + i * tw, 20))
        save(sheet, OUT / f"_contact-{lang}.jpg")
    return out_dir


def main() -> None:
    shots = resolve_shots()
    print("sources:")
    for k, p in shots.items():
        print(f"  {k}: {p} ({'ok' if p.exists() else 'MISSING'})")
    print(f"target ASC size: {SIZE[0]}×{SIZE[1]} (6.1″/6.3″ Dynamic Island)")

    _render_locale(shots, FRAMES_EN, "en")
    _render_locale(shots, FRAMES_ZH, "zh")


if __name__ == "__main__":
    main()
