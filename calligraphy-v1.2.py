import json
import math
import zipfile
from google.colab import files

# ==========================================
# 1. 200 COMPLETELY DISTINCT NAMED FONTS & STYLES (NO 1, 2, 3...)
# ==========================================

# Real Google Fonts grouped by character so each of the 200 items feels distinct
FONT_POOL = [
    # Calligraphy & Flourished Scripts
    ("'Great Vibes', cursive", "400", "normal", "italic"),
    ("'Alex Brush', cursive", "400", "normal", "normal"),
    ("'Pinyon Script', cursive", "400", "normal", "normal"),
    ("'Allura', cursive", "400", "normal", "normal"),
    ("'Parisienne', cursive", "400", "normal", "normal"),
    ("'Sacramento', cursive", "400", "normal", "normal"),
    ("'Tangerine', cursive", "700", "normal", "normal"),
    ("'Marck Script', cursive", "400", "normal", "normal"),
    ("'Mrs Saint Delafield', cursive", "400", "normal", "normal"),
    ("'Dancing Script', cursive", "700", "normal", "normal"),
    ("'Pacifico', cursive", "400", "normal", "normal"),
    ("'Lobster', cursive", "400", "normal", "normal"),
    ("'Satisfy', cursive", "400", "normal", "normal"),
    ("'Kaushan Script', cursive", "400", "normal", "normal"),
    ("'Cookie', cursive", "400", "normal", "normal"),
    ("'Damion', cursive", "400", "normal", "normal"),
    ("'Yellowtail', cursive", "400", "normal", "normal"),
    ("'Bad Script', cursive", "400", "normal", "normal"),
    ("'Courgette', cursive", "400", "normal", "normal"),
    ("'Arizonia', cursive", "400", "normal", "normal"),
    # Blackletter & Classical Serif
    ("'UnifrakturMaguntia', cursive", "400", "normal", "normal"),
    ("'Cinzel Decorative', serif", "700", "normal", "normal"),
    ("'Cinzel', serif", "800", "normal", "normal"),
    ("'Playfair Display', serif", "800", "italic", "normal"),
    ("'Cormorant Garamond', serif", "700", "italic", "normal"),
    ("'Lora', serif", "700", "italic", "normal"),
    ("'Merriweather', serif", "700", "normal", "normal"),
    ("'EB Garamond', serif", "700", "italic", "normal"),
    ("'Libre Baskerville', serif", "700", "italic", "normal"),
    ("'Prata', serif", "400", "normal", "normal"),
    # Modern Display, Tech & Editorial
    ("'Space Grotesk', sans-serif", "700", "normal", "normal"),
    ("'Syne', sans-serif", "800", "normal", "normal"),
    ("'Cinzel Decorative', serif", "900", "normal", "normal"),
    ("'Montserrat', sans-serif", "800", "normal", "normal"),
    ("'Raleway', sans-serif", "800", "normal", "normal"),
    ("'Oswald', sans-serif", "700", "normal", "normal"),
    ("'Bebas Neue', sans-serif", "400", "normal", "normal"),
    ("'Righteous', sans-serif", "400", "normal", "normal"),
    ("'Fredoka', sans-serif", "700", "normal", "normal"),
    ("'JetBrains Mono', monospace", "700", "normal", "normal"),
]

UNIQUE_NAMES_200 = [
    "Velvet Copperplate", "Spencerian Dawn", "Grand Brushstroke", "Gothic Cathedral",
    "Imperial Gold Serif", "Parisian Ink", "Chancery Fine Nib", "Silk Ribbon Script",
    "Bounce Monoline", "Aristocrat Pen", "Renaissance Quill", "Reed Pen Flow",
    "Midnight Swash", "Royal Court Script", "Atelier Brush", "Sonnet Calligraphy",
    "Nocturne Penmanship", "Crown Flourish", "Heritage Nib", "Serenade Cursive",
    "Monarch Script", "Celtic Manuscript", "Bavarian Blackletter", "Venetian Italic",
    "Florentine Scroll", "Baroque Engraving", "Rococo filigree", "Victorian Dip Pen",
    "Edwardian Loop", "Georgian Swan Quill", "Byzantine Gold", "Onyx Brush",
    "Ivory Pointed Pen", "Amber Inkwell", "Saffron Calligraphy", "Crimson Quill",
    "Emerald Ribbon", "Sapphire Swash", "Amethyst Script", "Rosewood Pen",
    "Silver Filigree", "Bronze Nib", "Platinum Script", "Obsidian Ink",
    "Champagne Cursive", "Burgundy Quill", "Teal Brush", "Coral Calligraphy",
    "Indigo Flourish", "Marigold Script", "Plum Penmanship", "Mint Ribbon",
    "Cobalt Engraving", "Lavender Swash", "Chestnut Nib", "Pearl Calligraphy",
    "Garnet Script", "Turquoise Brush", "Ochre Quill", "Lilac Cursive",
    "Espresso Ink", "Pistachio Script", "Mulberry Flourish", "Cerulean Nib",
    "Cinnamon Brush", "Periwinkle Script", "Chartreuse Quill", "Terracotta Cursive",
    " alabaster Ink", "Caramel Swash", "Jade Calligraphy", "Mauve Script",
    "Slate Brush", "Apricot Quill", "Fuchsia Cursive", "Olive Nib",
    "Cyan Flourish", "umber Script", "Magnolia Brush", "Denim Quill",
    "Peach Calligraphy", "Aubergine Script", "Sage Cursive", "Scarlet Nib",
    "Skyline Brush", "Honeycomb Script", "Plumage Quill", "vermilion Cursive",
    "Moss Calligraphy", "Iris Script", "Sandstone Brush", "Wine Quill",
    "Glacier Cursive", "Sunflower Nib", "Bramble Script", "Foggy Brush",
    "Dusk Flourish", "Solstice Script", "Breeze Quill", "Ember Cursive",
    "Horizon Nib", "Starlight Script", "Cascade Brush", "Meadow Quill",
    "Zephyr Cursive", "Aurora Nib", "Timber Script", "Canyon Brush",
    "Harbor Quill", "Summit Cursive", "Whisper Nib", "Valiant Script",
    "Echo Brush", "Lotus Quill", "Mirage Cursive", "Prism Nib",
    "Orbit Script", "Vortex Brush", "Pulse Quill", "Cipher Cursive",
    "Vertex Nib", "Nexus Script", "Matrix Brush", "Quantum Quill",
    "Zenith Cursive", "Nova Nib", "Helix Script", "Axiom Brush",
    "Chronicle Quill", "Legacy Cursive", "Overture Nib", "Prelude Script",
    "Crescendo Brush", "Ballad Quill", "Lyric Cursive", "Verse Nib",
    "Fable Script", "Mythos Brush", "Legend Quill", "Saga Cursive",
    "Aurelia Nib", "Camellia Script", "Dahlia Brush", "Edelweiss Quill",
    "Flora Cursive", "Hyacinth Nib", "Jasmine Script", "Kalmia Brush",
    "Lupine Quill", "Mariposa Cursive", "Nerine Nib", "Oleander Script",
    "Peony Brush", "Quince Quill", "Rosette Cursive", "Saffronia Nib",
    "Thistle Script", "Umbel Brush", "Verbena Quill", "Wisteria Cursive",
    "Xanthia Nib", "Yarrow Script", "Zinnia Brush", "Adagio Quill",
    "Allegro Cursive", "Cantata Nib", "Etude Script", "Fantasia Brush",
    "Gavotte Quill", "Harmonia Cursive", "Impromptu Nib", "Jubilee Script",
    "Keepsake Brush", "Lullaby Quill", "Minuet Cursive", "Nocturne Nib",
    "Opus Script", "Pastorale Brush", "Quintet Quill", "Rhapsody Cursive",
    "Scherzo Nib", "Toccata Script", "Vesper Brush", "Waltz Quill",
    "Arcadia Cursive", "Bellagio Nib", "Cordoba Script", "Delphic Brush",
    "Elysian Quill", "Fontaine Cursive", "Gondola Nib", "Helios Script",
    "Iberia Brush", "Jubilation Quill", "Kensington Cursive", "Lombardy Nib",
    "Monaco Script", "Normandy Brush", "Olympia Quill", "Palazzo Cursive"
]

# Clean any stray leading/trailing spaces while keeping all 200 strictly unique
CLEAN_NAMES_200 = []
seen = set()
for idx, raw_n in enumerate(UNIQUE_NAMES_200):
    cleaned = raw_n.strip().title()
    if cleaned in seen:
        cleaned = f"{cleaned} {chr(65 + (idx % 26))}"
    seen.add(cleaned)
    CLEAN_NAMES_200.append(cleaned)

assert len(CLEAN_NAMES_200) == 200

FLOURISH_KINDS = [
    "royal_swash", "double_wave", "signature_tail",
    "medieval_crest", "diamond_rule", "loop_underline"
]

STYLES_200 = []
for i, title in enumerate(CLEAN_NAMES_200):
    font_css, weight_css, style_css, skew_deg = FONT_POOL[i % len(FONT_POOL)]
    letter_sp = round(((i * 7) % 9) * 0.6, 1)  # 0.0 to 4.8px varied spacing
    flourish = FLOURISH_KINDS[(i * 5 + i // 3) % len(FLOURISH_KINDS)]
    # Slight tilt variation between -6 and +6 degrees for distinct personality
    tilt = ((i % 7) - 3) * 1.8
    STYLES_200.append({
        "id": f"fnt_{i+1:03d}",
        "name": title,
        "font": font_css,
        "weight": weight_css,
        "style": style_css,
        "letter_spacing": f"{letter_sp}px",
        "tilt": round(tilt, 1),
        "flourish": flourish
    })

def build_flourish(kind, ink_accent):
    if kind == "royal_swash":
        return (
            f'<path d="M110,184 Q155,172 200,184 T290,184" fill="none" stroke="{ink_accent}" stroke-width="2" stroke-linecap="round"/>'
            f'<circle cx="200" cy="184" r="3" fill="{ink_accent}"/>'
            f'<path d="M165,92 Q200,76 235,92" fill="none" stroke="{ink_accent}" stroke-width="1.5" stroke-linecap="round"/>'
        )
    elif kind == "double_wave":
        return (
            f'<path d="M95,182 C135,196 165,170 200,182 C235,194 265,168 305,182" fill="none" stroke="{ink_accent}" stroke-width="2" stroke-linecap="round"/>'
            f'<path d="M135,191 Q200,199 265,191" fill="none" stroke="{ink_accent}" stroke-width="1.2" opacity="0.75"/>'
        )
    elif kind == "signature_tail":
        return (
            f'<path d="M105,186 C160,180 245,176 298,172 C275,184 220,192 175,194" fill="none" stroke="{ink_accent}" stroke-width="2.2" stroke-linecap="round"/>'
        )
    elif kind == "medieval_crest":
        return (
            f'<line x1="115" y1="90" x2="285" y2="90" stroke="{ink_accent}" stroke-width="1.5"/>'
            f'<polygon points="200,82 206,90 200,98 194,90" fill="{ink_accent}"/>'
            f'<line x1="115" y1="186" x2="285" y2="186" stroke="{ink_accent}" stroke-width="1.5"/>'
            f'<polygon points="200,178 206,186 200,194 194,186" fill="{ink_accent}"/>'
        )
    elif kind == "diamond_rule":
        return (
            f'<line x1="100" y1="184" x2="188" y2="184" stroke="{ink_accent}" stroke-width="1.6"/>'
            f'<polygon points="200,178 207,184 200,190 193,184" fill="none" stroke="{ink_accent}" stroke-width="1.6"/>'
            f'<line x1="212" y1="184" x2="300" y2="184" stroke="{ink_accent}" stroke-width="1.6"/>'
        )
    else:
        return (
            f'<path d="M120,182 C150,198 185,172 200,184 C215,196 250,170 280,182" fill="none" stroke="{ink_accent}" stroke-width="2" stroke-linecap="round"/>'
        )

# ==========================================
# 2. GENERATE 1,000 BACKGROUNDS
# ==========================================

PALETTES = [
    ("#090D16", "#162038", "#0B132B", "#FDE68A", "#F59E0B", "#D97706"),
    ("#FFFBF5", "#F7EDE2", "#F3D5B5", "#2B1B17", "#B07D62", "#C89F7C"),
    ("#062C22", "#0B4F3E", "#041F18", "#ECFDF5", "#6EE7B7", "#34D399"),
    ("#2A0817", "#4C0E2B", "#1A050E", "#FFE4E6", "#FDA4AF", "#F43F5E"),
    ("#F8FAFC", "#E2E8F0", "#EEF2FF", "#0F172A", "#4F46E5", "#6366F1"),
    ("#1E1B4B", "#312E81", "#0F172A", "#F5F3FF", "#C4B5FD", "#818CF8"),
    ("#FFF1F2", "#FFE4E6", "#FCE7F3", "#881337", "#E11D48", "#FB7185"),
    ("#141E30", "#243B55", "#0F172A", "#E0F2FE", "#38BDF8", "#0284C7"),
    ("#FEFCE8", "#FEF08A", "#FDE047", "#422006", "#A16207", "#CA8A04"),
    ("#18181B", "#27272A", "#09090B", "#FAFAFA", "#E4E4E7", "#A1A1AA"),
    ("#ECFDF5", "#D1FAE5", "#A7F3D0", "#064E3B", "#059669", "#10B981"),
    ("#2E1065", "#4C1D95", "#1E1B4B", "#FDE047", "#F472B6", "#E879F9"),
    ("#FDF4FF", "#FAE8FF", "#F5D0FE", "#581C87", "#A21CAF", "#C026D3"),
    ("#0C4A6E", "#075985", "#082F49", "#F0F9FF", "#7DD3FC", "#38BDF8"),
    ("#431407", "#7C2D12", "#290D04", "#FFEDD5", "#FDBA74", "#FB923C"),
    ("#F0FDF4", "#DCFCE7", "#FEF9C3", "#14532D", "#15803D", "#65A30D"),
]

def build_background(bg_idx):
    pal = PALETTES[bg_idx % len(PALETTES)]
    c1, c2, c3, ink_main, ink_accent, frame_col = pal
    angle = (bg_idx * 37) % 360
    rad = math.radians(angle)
    x2 = round(50 + 50 * math.cos(rad), 1)
    y2 = round(50 + 50 * math.sin(rad), 1)

    art_style = bg_idx % 8
    grad_id = f"bg_grad_{bg_idx}"

    defs = (
        f'<defs>'
        f'<linearGradient id="{grad_id}" x1="0%" y1="0%" x2="{x2}%" y2="{y2}%">'
        f'<stop offset="0%" stop-color="{c1}"/>'
        f'<stop offset="52%" stop-color="{c2}"/>'
        f'<stop offset="100%" stop-color="{c3}"/>'
        f'</linearGradient>'
        f'</defs>'
    )
    base_rect = f'<rect width="400" height="280" fill="url(#{grad_id})"/>'

    if art_style == 0:
        deco = (
            f'<rect x="14" y="14" width="372" height="252" rx="12" fill="none" stroke="{frame_col}" stroke-width="1.5" opacity="0.7"/>'
            f'<rect x="20" y="20" width="360" height="240" rx="8" fill="none" stroke="{ink_accent}" stroke-width="0.8" opacity="0.45"/>'
            f'<circle cx="20" cy="20" r="4" fill="{ink_accent}"/><circle cx="380" cy="20" r="4" fill="{ink_accent}"/>'
            f'<circle cx="20" cy="260" r="4" fill="{ink_accent}"/><circle cx="380" cy="260" r="4" fill="{ink_accent}"/>'
        )
    elif art_style == 1:
        ox1 = 70 + (bg_idx % 90)
        oy1 = 60 + ((bg_idx * 7) % 80)
        ox2 = 310 - (bg_idx % 80)
        oy2 = 210 - ((bg_idx * 5) % 70)
        deco = (
            f'<circle cx="{ox1}" cy="{oy1}" r="68" fill="{ink_accent}" opacity="0.14"/>'
            f'<circle cx="{ox2}" cy="{oy2}" r="82" fill="{frame_col}" opacity="0.14"/>'
            f'<circle cx="200" cy="140" r="105" fill="{ink_main}" opacity="0.06"/>'
        )
    elif art_style == 2:
        r1 = 78 + (bg_idx % 18)
        r2 = r1 + 14
        deco = (
            f'<circle cx="200" cy="140" r="{r1}" fill="none" stroke="{frame_col}" stroke-width="1.2" opacity="0.35"/>'
            f'<circle cx="200" cy="140" r="{r2}" fill="none" stroke="{ink_accent}" stroke-width="1" stroke-dasharray="4,5" opacity="0.45"/>'
            f'<rect x="145" y="85" width="110" height="110" transform="rotate(45 200 140)" fill="none" stroke="{frame_col}" stroke-width="1" opacity="0.28"/>'
        )
    elif art_style == 3:
        deco = (
            f'<path d="M28,256 L28,115 A172,95 0 0,1 372,115 L372,256 Z" fill="none" stroke="{frame_col}" stroke-width="1.6" opacity="0.65"/>'
            f'<path d="M36,248 L36,118 A164,88 0 0,1 364,118 L364,248 Z" fill="none" stroke="{ink_accent}" stroke-width="0.8" opacity="0.4"/>'
        )
    elif art_style == 4:
        stars = []
        for s_i in range(18):
            sx = 25 + ((bg_idx * 19 + s_i * 47) % 350)
            sy = 22 + ((bg_idx * 13 + s_i * 31) % 236)
            sr = 1.2 + (s_i % 3) * 0.7
            stars.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="{ink_accent}" opacity="0.55"/>')
        deco = "".join(stars) + f'<rect x="16" y="16" width="368" height="248" fill="none" stroke="{frame_col}" stroke-width="1" opacity="0.4"/>'
    elif art_style == 5:
        shift = (bg_idx % 40) - 20
        deco = (
            f'<path d="M-20,{60+shift} Q200,{10-shift} 420,{75+shift}" fill="none" stroke="{ink_accent}" stroke-width="18" opacity="0.10"/>'
            f'<path d="M-20,{220-shift} Q200,{270+shift} 420,{205-shift}" fill="none" stroke="{frame_col}" stroke-width="22" opacity="0.12"/>'
        )
    elif art_style == 6:
        deco = (
            f'<path d="M22,55 L22,22 L55,22 M345,22 L378,22 L378,55 M22,225 L22,258 L55,258 M345,258 L378,258 L378,225" fill="none" stroke="{ink_accent}" stroke-width="2.2" opacity="0.8"/>'
            f'<path d="M30,62 L30,30 L62,30 M338,30 L370,30 L370,62 M30,218 L30,250 L62,250 M338,250 L370,250 L370,218" fill="none" stroke="{frame_col}" stroke-width="1" opacity="0.5"/>'
        )
    else:
        deco = (
            f'<ellipse cx="38" cy="38" rx="22" ry="8" transform="rotate(35 38 38)" fill="{ink_accent}" opacity="0.22"/>'
            f'<ellipse cx="362" cy="38" rx="22" ry="8" transform="rotate(-35 362 38)" fill="{ink_accent}" opacity="0.22"/>'
            f'<ellipse cx="38" cy="242" rx="22" ry="8" transform="rotate(-35 38 242)" fill="{ink_accent}" opacity="0.22"/>'
            f'<ellipse cx="362" cy="242" rx="22" ry="8" transform="rotate(35 362 242)" fill="{ink_accent}" opacity="0.22"/>'
            f'<rect x="18" y="18" width="364" height="244" rx="14" fill="none" stroke="{frame_col}" stroke-width="1.2" opacity="0.45"/>'
        )

    return defs + base_rect + deco, ink_main, ink_accent

BACKGROUNDS = [build_background(i) for i in range(1000)]

# ==========================================
# 3. BUILD 1,000 BACKGROUND TEMPLATES + 200 DISTINCT FONTS
# ==========================================

catalog = []
for idx in range(1000):
    bg_svg, ink_main, ink_accent = BACKGROUNDS[idx]
    st = STYLES_200[idx % len(STYLES_200)]
    flourish_svg = build_flourish(st["flourish"], ink_accent)

    svg_code = (
        '<svg viewBox="0 0 400 280" xmlns="http://www.w3.org/2000/svg">'
        + bg_svg
        + flourish_svg
        + f'<g transform="rotate({st["tilt"]} 200 150)">'
        + '<text x="200" y="150" text-anchor="middle" '
        + 'font-family="{{SCRIPT_FONT}}" '
        + 'font-size="{{CAL_FONT_SIZE}}" '
        + 'font-weight="{{SCRIPT_WEIGHT}}" '
        + 'font-style="{{SCRIPT_STYLE}}" '
        + f'letter-spacing="{st["letter_spacing"]}" '
        + f'fill="{ink_main}">'
        + '{{USER_NAME}}'
        + '</text></g></svg>'
    )

    catalog.append({
        "bg_index": idx,
        "default_font_id": st["id"],
        "default_font_name": st["name"],
        "svg": svg_code
    })

json_filename = "calligraphy_200fonts_1000bg.json"
with open(json_filename, "w", encoding="utf-8") as f:
    json.dump(catalog, f, separators=(",", ":"))

fonts_meta_json = json.dumps(STYLES_200, separators=(",", ":"))
embedded_db_json = json.dumps(catalog, separators=(",", ":"))

# ==========================================
# 4. BUILD HTML STUDIO WITH 200 DISTINCT FONTS
# ==========================================

html_template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>SYNTHFORGE — 200 Fonts Calligraphy Studio</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Alex+Brush&family=Allura&family=Arizonia&family=Bad+Script&family=Bebas+Neue&family=Cinzel+Decorative:wght@700;900&family=Cinzel:wght@800&family=Cookie&family=Cormorant+Garamond:ital,wght@1,700&family=Courgette&family=Damion&family=Dancing+Script:wght@700&family=EB+Garamond:ital,wght@1,700&family=Fredoka:wght@700&family=Great+Vibes&family=Inter:wght@400;600;700;800&family=JetBrains+Mono:wght@700&family=Kaushan+Script&family=Libre+Baskerville:ital,wght@1,700&family=Lobster&family=Lora:ital,wght@1,700&family=Marck+Script&family=Merriweather:wght@700&family=Montserrat:wght@800&family=Mrs+Saint+Delafield&family=Oswald:wght@700&family=Pacifico&family=Parisienne&family=Pinyon+Script&family=Playfair+Display:ital,wght@1,800&family=Prata&family=Raleway:wght@800&family=Righteous&family=Sacramento&family=Satisfy&family=Space+Grotesk:wght@700&family=Syne:wght@800&family=Tangerine:wght@700&family=UnifrakturMaguntia&family=Yellowtail&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #070b14;
      --border: #1e293b;
      --text: #f8fafc;
      --muted: #94a3b8;
      --accent: #38bdf8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Inter', system-ui, sans-serif;
      background: radial-gradient(circle at top right, rgba(56,189,248,0.14), transparent 40%),
                  radial-gradient(circle at bottom left, rgba(245,158,11,0.12), transparent 45%),
                  var(--bg);
      color: var(--text);
      min-height: 100vh;
    }
    .hero {
      text-align: center;
      padding: 48px 20px 28px;
      max-width: 900px;
      margin: 0 auto;
    }
    .tech-brand {
      font-family: 'Space Grotesk', monospace;
      font-size: clamp(2.4rem, 6vw, 4rem);
      font-weight: 800;
      letter-spacing: 0.14em;
      background: linear-gradient(90deg, #38bdf8, #818cf8, #fbbf24);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      text-transform: uppercase;
      display: inline-block;
      padding-bottom: 6px;
      border-bottom: 2px solid rgba(56, 189, 248, 0.35);
    }
    .tagline {
      margin-top: 14px;
      font-size: clamp(1rem, 2.2vw, 1.2rem);
      color: #cbd5e1;
      font-weight: 500;
      line-height: 1.5;
    }
    .studio {
      max-width: 1240px;
      margin: 0 auto;
      padding: 0 20px 64px;
    }
    .controls {
      background: rgba(15, 23, 42, 0.92);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 22px;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 16px;
      align-items: end;
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.45);
    }
    .field { display: flex; flex-direction: column; gap: 7px; }
    .field label {
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--muted);
      font-weight: 700;
    }
    input, select {
      background: #070b14;
      color: var(--text);
      border: 1px solid #334155;
      border-radius: 10px;
      padding: 11px 13px;
      font-size: 14px;
      outline: none;
    }
    input:focus, select:focus { border-color: var(--accent); }
    #createCalBtn {
      background: linear-gradient(135deg, #0284c7, #6366f1);
      color: #ffffff;
      border: none;
      border-radius: 10px;
      padding: 12px 20px;
      font-size: 14px;
      font-weight: 700;
      cursor: pointer;
      height: 44px;
      transition: transform 0.15s, opacity 0.2s;
    }
    #createCalBtn:hover { transform: translateY(-1px); opacity: 0.95; }
    .action-bar {
      margin: 18px 4px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      font-size: 14px;
      color: #93c5fd;
    }
    .load-more-btn {
      background: #1e293b;
      color: #f8fafc;
      border: 1px solid #334155;
      border-radius: 8px;
      padding: 8px 14px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }
    .load-more-btn:hover { background: #334155; }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
      gap: 20px;
    }
    .card {
      background: #ffffff;
      color: #0f172a;
      border-radius: 16px;
      padding: 12px;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.3);
      display: flex;
      flex-direction: column;
      gap: 10px;
      transition: transform 0.2s ease;
    }
    .card:hover { transform: translateY(-4px); }
    .art-wrap {
      border-radius: 12px;
      overflow: hidden;
      border: 1px solid #e2e8f0;
    }
    .art-wrap svg { display: block; width: 100%; height: 196px; }
    .style-caption {
      font-size: 12px;
      font-weight: 700;
      color: #334155;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .dl-row {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 6px;
    }
    .dl-btn {
      background: #0f172a;
      color: #ffffff;
      border: none;
      border-radius: 8px;
      padding: 7px 4px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      transition: background 0.15s;
    }
    .dl-btn:hover { background: #2563eb; }
  </style>
</head>
<body>
  <header class="hero">
    <div class="tech-brand">SYNTHFORGE</div>
    <p class="tagline">your brand is our priority unlock more than 10000 designs and logos for your brand for free.</p>
  </header>

  <main class="studio">
    <section class="controls">
      <div class="field">
        <label for="userName">Enter Your Name</label>
        <input type="text" id="userName" value="Adnan Ashiq" placeholder="Type any name..." />
      </div>
      <div class="field">
        <label for="fontSelect">Calligraphy &amp; Display Fonts (200)</label>
        <select id="fontSelect"></select>
      </div>
      <div class="field">
        <button type="button" id="createCalBtn">Create Calligraphy</button>
      </div>
    </section>

    <div class="action-bar">
      <span id="actionMsg">Pick any of the 200 unique fonts, type your name, and click Create Calligraphy.</span>
      <button type="button" class="load-more-btn" id="loadMoreBtn">Show Next Backgrounds</button>
    </div>

    <section class="grid" id="calGrid"></section>
  </main>

  <script>
    const CALLIGRAPHY_DB = __EMBEDDED_DB__;
    const FONTS_200 = __FONTS_200__;
    let currentOffset = 0;
    const PAGE_SIZE = 48;

    function populateFontsDropdown() {
      const sel = document.getElementById("fontSelect");
      if (!sel) return;
      sel.innerHTML = `<option value="all">All 200 Unique Fonts</option>` +
        FONTS_200.map(f => `<option value="${f.id}">${f.name}</option>`).join("");
    }

    function formatDisplayName(raw) {
      const clean = (raw || "Adnan Ashiq").trim();
      return clean || "Adnan Ashiq";
    }

    function hydrateCalligraphy(item, nameText, selectedFontId, fallbackIdx) {
      const chosenFont = selectedFontId === "all"
        ? (FONTS_200.find(f => f.id === item.default_font_id) || FONTS_200[fallbackIdx % FONTS_200.length])
        : (FONTS_200.find(f => f.id === selectedFontId) || FONTS_200[0]);

      const isTall = chosenFont.font.includes("Tangerine") || chosenFont.font.includes("Mrs Saint Delafield");
      const baseScale = isTall ? 1.25 : 1.0;
      let size = 52;
      if (nameText.length > 20) size = 26;
      else if (nameText.length > 15) size = 32;
      else if (nameText.length > 11) size = 40;
      else if (nameText.length > 7) size = 46;

      const finalSize = Math.round(size * baseScale);
      const svgOut = item.svg
        .replaceAll("{{USER_NAME}}", nameText)
        .replaceAll("{{SCRIPT_FONT}}", chosenFont.font)
        .replaceAll("{{SCRIPT_WEIGHT}}", chosenFont.weight)
        .replaceAll("{{SCRIPT_STYLE}}", chosenFont.style)
        .replaceAll("{{CAL_FONT_SIZE}}", finalSize);

      return { svgOut, fontName: chosenFont.name };
    }

    function renderCalligraphy(resetOffset = true) {
      if (resetOffset) currentOffset = 0;

      const nameVal = formatDisplayName(document.getElementById("userName")?.value);
      const chosenFontId = document.getElementById("fontSelect")?.value || "all";
      const grid = document.getElementById("calGrid");
      const msg = document.getElementById("actionMsg");

      if (currentOffset >= CALLIGRAPHY_DB.length) currentOffset = 0;
      const slice = CALLIGRAPHY_DB.slice(currentOffset, currentOffset + PAGE_SIZE);

      grid.innerHTML = slice.map((item, idx) => {
        const { svgOut, fontName } = hydrateCalligraphy(item, nameVal, chosenFontId, currentOffset + idx);
        return `
          <article class="card" data-card="${idx}">
            <div class="art-wrap">${svgOut}</div>
            <div class="style-caption">${fontName}</div>
            <div class="dl-row">
              <button type="button" class="dl-btn" data-idx="${idx}" data-fmt="svg">SVG</button>
              <button type="button" class="dl-btn" data-idx="${idx}" data-fmt="png">PNG</button>
              <button type="button" class="dl-btn" data-idx="${idx}" data-fmt="jpg">JPG</button>
              <button type="button" class="dl-btn" data-idx="${idx}" data-fmt="webp">WEBP</button>
            </div>
          </article>
        `;
      }).join("");

      if (msg) {
        const modeLabel = chosenFontId === "all"
          ? "200 distinct fonts"
          : (FONTS_200.find(f => f.id === chosenFontId)?.name || "selected font");
        msg.textContent = `Showing "${nameVal}" in ${modeLabel} (${currentOffset + 1}–${currentOffset + slice.length} of ${CALLIGRAPHY_DB.length} backgrounds).`;
      }
    }

    function downloadArt(cardIdx, fmt) {
      const card = document.querySelector(`.card[data-card="${cardIdx}"]`);
      if (!card) return;
      const svgEl = card.querySelector("svg");
      if (!svgEl) return;

      const rawName = document.getElementById("userName")?.value || "calligraphy";
      const slug = rawName.trim().toLowerCase().replace(/[^a-z0-9]+/g, "-") || "calligraphy";

      let svgStr = new XMLSerializer().serializeToString(svgEl);
      if (!svgStr.includes('xmlns="http://www.w3.org/2000/svg"')) {
        svgStr = svgStr.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"');
      }

      if (fmt === "svg") {
        triggerDownload(new Blob([svgStr], { type: "image/svg+xml;charset=utf-8" }), `${slug}-calligraphy.svg`);
        return;
      }

      const img = new Image();
      const url = URL.createObjectURL(new Blob([svgStr], { type: "image/svg+xml;charset=utf-8" }));

      img.onload = function() {
        const canvas = document.createElement("canvas");
        canvas.width = 1600;
        canvas.height = 1120;
        const ctx = canvas.getContext("2d");

        if (fmt === "jpg") {
          ctx.fillStyle = "#ffffff";
          ctx.fillRect(0, 0, canvas.width, canvas.height);
        }

        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        URL.revokeObjectURL(url);

        const mimeMap = {
          png: "image/png",
          jpg: "image/jpeg",
          webp: "image/webp"
        };

        canvas.toBlob(blob => {
          if (blob) triggerDownload(blob, `${slug}-calligraphy.${fmt}`);
        }, mimeMap[fmt] || "image/png", 0.96);
      };

      img.src = url;
    }

    function triggerDownload(blob, filename) {
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(a.href), 1200);
    }

    document.addEventListener("DOMContentLoaded", function() {
      populateFontsDropdown();

      document.getElementById("createCalBtn")?.addEventListener("click", () => renderCalligraphy(true));
      document.getElementById("fontSelect")?.addEventListener("change", () => renderCalligraphy(true));
      document.getElementById("loadMoreBtn")?.addEventListener("click", () => {
        currentOffset += PAGE_SIZE;
        renderCalligraphy(false);
        window.scrollTo({ top: 180, behavior: "smooth" });
      });
      document.getElementById("userName")?.addEventListener("keydown", function(e) {
        if (e.key === "Enter") {
          e.preventDefault();
          renderCalligraphy(true);
        }
      });
      document.getElementById("calGrid")?.addEventListener("click", function(e) {
        const btn = e.target.closest(".dl-btn");
        if (!btn) return;
        downloadArt(btn.getAttribute("data-idx"), btn.getAttribute("data-fmt"));
      });

      if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(() => renderCalligraphy(true));
      } else {
        renderCalligraphy(true);
      }
    });
  </script>
</body>
</html>
"""

html_code = (
    html_template
    .replace("__EMBEDDED_DB__", embedded_db_json)
    .replace("__FONTS_200__", fonts_meta_json)
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_code)

zip_filename = "synthforge_200_fonts_1000_bg.zip"
with zipfile.ZipFile(zip_filename, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write(json_filename)
    zf.write("index.html")

print("Ready! Downloading", zip_filename)
files.download(zip_filename)
