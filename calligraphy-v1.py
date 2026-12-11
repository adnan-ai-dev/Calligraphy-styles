import json
import math
import zipfile
from google.colab import files

# ==========================================
# 1. AUTHENTIC CALLIGRAPHY FONT & FLOURISH STYLES
# ==========================================

CALLIGRAPHY_STYLES = [
    {
        "name": "Copperplate Royal Script",
        "font": "'Pinyon Script', cursive",
        "weight": "400",
        "style": "normal",
        "flourish": "royal_swash"
    },
    {
        "name": "Spencerian Flourish",
        "font": "'Great Vibes', cursive",
        "weight": "400",
        "style": "normal",
        "flourish": "double_wave"
    },
    {
        "name": "Grand Signature Brush",
        "font": "'Alex Brush', cursive",
        "weight": "400",
        "style": "normal",
        "flourish": "signature_tail"
    },
    {
        "name": "Gothic Blackletter",
        "font": "'UnifrakturMaguntia', cursive",
        "weight": "400",
        "style": "normal",
        "flourish": "medieval_crest"
    },
    {
        "name": "Imperial Engraved Roman",
        "font": "'Cinzel Decorative', serif",
        "weight": "700",
        "style": "normal",
        "flourish": "diamond_rule"
    },
    {
        "name": "Parisian Pointed Pen",
        "font": "'Parisienne', cursive",
        "weight": "400",
        "style": "normal",
        "flourish": "loop_underline"
    },
    {
        "name": "Fine Nib Chancery",
        "font": "'Tangerine', cursive",
        "weight": "700",
        "style": "normal",
        "flourish": "royal_swash"
    },
    {
        "name": "Velvet Ribbon Script",
        "font": "'Allura', cursive",
        "weight": "400",
        "style": "normal",
        "flourish": "double_wave"
    },
    {
        "name": "Modern Bounce Monoline",
        "font": "'Sacramento', cursive",
        "weight": "400",
        "style": "normal",
        "flourish": "signature_tail"
    },
    {
        "name": "Aristocrat Aristocratic Hand",
        "font": "'Mrs Saint Delafield', cursive",
        "weight": "400",
        "style": "normal",
        "flourish": "loop_underline"
    },
    {
        "name": "Italic Renaissance Quill",
        "font": "'Cormorant Garamond', serif",
        "weight": "700",
        "style": "italic",
        "flourish": "diamond_rule"
    },
    {
        "name": "Expressive Reed Pen",
        "font": "'Marck Script', cursive",
        "weight": "400",
        "style": "normal",
        "flourish": "medieval_crest"
    }
]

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
# 2. GENERATE 1,000 AMAZING BACKGROUNDS
# ==========================================

PALETTES = [
    # (c1, c2, c3, ink_main, ink_accent, frame_color)
    ("#090D16", "#162038", "#0B132B", "#FDE68A", "#F59E0B", "#D97706"),  # Royal Obsidian & Gold
    ("#FFFBF5", "#F7EDE2", "#F3D5B5", "#2B1B17", "#B07D62", "#C89F7C"),  # Warm Parchment & Sepia
    ("#062C22", "#0B4F3E", "#041F18", "#ECFDF5", "#6EE7B7", "#34D399"),  # Emerald Palace & Mint Gold
    ("#2A0817", "#4C0E2B", "#1A050E", "#FFE4E6", "#FDA4AF", "#F43F5E"),  # Crimson Velvet & Rose
    ("#F8FAFC", "#E2E8F0", "#EEF2FF", "#0F172A", "#4F46E5", "#6366F1"),  # Carrara Marble & Indigo
    ("#1E1B4B", "#312E81", "#0F172A", "#F5F3FF", "#C4B5FD", "#818CF8"),  # Midnight Twilight & Violet
    ("#FFF1F2", "#FFE4E6", "#FCE7F3", "#881337", "#E11D48", "#FB7185"),  # Blush Silk & Ruby
    ("#141E30", "#243B55", "#0F172A", "#E0F2FE", "#38BDF8", "#0284C7"),  # Deep Sapphire & Ice
    ("#FEFCE8", "#FEF08A", "#FDE047", "#422006", "#A16207", "#CA8A04"),  # Sunlit Gold Leaf
    ("#18181B", "#27272A", "#09090B", "#FAFAFA", "#E4E4E7", "#A1A1AA"),  # Noir Minimalist Silver
    ("#ECFDF5", "#D1FAE5", "#A7F3D0", "#064E3B", "#059669", "#10B981"),  # Jade Mist & Botanical
    ("#2E1065", "#4C1D95", "#1E1B4B", "#FDE047", "#F472B6", "#E879F9"),  # Imperial Magenta & Gold
    ("#FDF4FF", "#FAE8FF", "#F5D0FE", "#581C87", "#A21CAF", "#C026D3"),  # Orchid Pearl
    ("#0C4A6E", "#075985", "#082F49", "#F0F9FF", "#7DD3FC", "#38BDF8"),  # Aegean Sea & Pearl
    ("#431407", "#7C2D12", "#290D04", "#FFEDD5", "#FDBA74", "#FB923C"),  # Terracotta & Amber
    ("#F0FDF4", "#DCFCE7", "#FEF9C3", "#14532D", "#15803D", "#65A30D"),  # Meadow Ivory & Olive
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
        # Luxury Double Border + Corner Ornaments
        deco = (
            f'<rect x="14" y="14" width="372" height="252" rx="12" fill="none" stroke="{frame_col}" stroke-width="1.5" opacity="0.7"/>'
            f'<rect x="20" y="20" width="360" height="240" rx="8" fill="none" stroke="{ink_accent}" stroke-width="0.8" opacity="0.45"/>'
            f'<circle cx="20" cy="20" r="4" fill="{ink_accent}"/>'
            f'<circle cx="380" cy="20" r="4" fill="{ink_accent}"/>'
            f'<circle cx="20" cy="260" r="4" fill="{ink_accent}"/>'
            f'<circle cx="380" cy="260" r="4" fill="{ink_accent}"/>'
        )
    elif art_style == 1:
        # Soft Bokeh / Watercolor Glow Orbs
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
        # Sacred Geometry / Mandala Halo behind Name
        r1 = 78 + (bg_idx % 18)
        r2 = r1 + 14
        deco = (
            f'<circle cx="200" cy="140" r="{r1}" fill="none" stroke="{frame_col}" stroke-width="1.2" opacity="0.35"/>'
            f'<circle cx="200" cy="140" r="{r2}" fill="none" stroke="{ink_accent}" stroke-width="1" stroke-dasharray="4,5" opacity="0.45"/>'
            f'<rect x="145" y="85" width="110" height="110" transform="rotate(45 200 140)" fill="none" stroke="{frame_col}" stroke-width="1" opacity="0.28"/>'
        )
    elif art_style == 3:
        # Archway / Cathedral Frame
        deco = (
            f'<path d="M28,256 L28,115 A172,95 0 0,1 372,115 L372,256 Z" fill="none" stroke="{frame_col}" stroke-width="1.6" opacity="0.65"/>'
            f'<path d="M36,248 L36,118 A164,88 0 0,1 364,118 L364,248 Z" fill="none" stroke="{ink_accent}" stroke-width="0.8" opacity="0.4"/>'
        )
    elif art_style == 4:
        # Starry Constellation / Gold Dust Sparkles
        stars = []
        for s_i in range(18):
            sx = 25 + ((bg_idx * 19 + s_i * 47) % 350)
            sy = 22 + ((bg_idx * 13 + s_i * 31) % 236)
            sr = 1.2 + (s_i % 3) * 0.7
            stars.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="{ink_accent}" opacity="0.55"/>')
        deco = "".join(stars) + f'<rect x="16" y="16" width="368" height="248" fill="none" stroke="{frame_col}" stroke-width="1" opacity="0.4"/>'
    elif art_style == 5:
        # Diagonal Silk Ribbons / Waves
        shift = (bg_idx % 40) - 20
        deco = (
            f'<path d="M-20,{60+shift} Q200,{10-shift} 420,{75+shift}" fill="none" stroke="{ink_accent}" stroke-width="18" opacity="0.10"/>'
            f'<path d="M-20,{220-shift} Q200,{270+shift} 420,{205-shift}" fill="none" stroke="{frame_col}" stroke-width="22" opacity="0.12"/>'
        )
    elif art_style == 6:
        # Art Deco Corner Brackets
        deco = (
            f'<path d="M22,55 L22,22 L55,22 M345,22 L378,22 L378,55 M22,225 L22,258 L55,258 M345,258 L378,258 L378,225" fill="none" stroke="{ink_accent}" stroke-width="2.2" opacity="0.8"/>'
            f'<path d="M30,62 L30,30 L62,30 M338,30 L370,30 L370,62 M30,218 L30,250 L62,250 M338,250 L370,250 L370,218" fill="none" stroke="{frame_col}" stroke-width="1" opacity="0.5"/>'
        )
    else:
        # Botanical Corner Leaves & Soft Vignette
        deco = (
            f'<ellipse cx="38" cy="38" rx="22" ry="8" transform="rotate(35 38 38)" fill="{ink_accent}" opacity="0.22"/>'
            f'<ellipse cx="362" cy="38" rx="22" ry="8" transform="rotate(-35 362 38)" fill="{ink_accent}" opacity="0.22"/>'
            f'<ellipse cx="38" cy="242" rx="22" ry="8" transform="rotate(-35 38 242)" fill="{ink_accent}" opacity="0.22"/>'
            f'<ellipse cx="362" cy="242" rx="22" ry="8" transform="rotate(35 362 242)" fill="{ink_accent}" opacity="0.22"/>'
            f'<rect x="18" y="18" width="364" height="244" rx="14" fill="none" stroke="{frame_col}" stroke-width="1.2" opacity="0.45"/>'
        )

    return defs + base_rect + deco, ink_main, ink_accent

# Pre-build all 1,000 backgrounds
BACKGROUNDS = [build_background(i) for i in range(1000)]

# ==========================================
# 3. COMBINE INTO 1,000 CALLIGRAPHY ARTWORKS
# ==========================================

catalog = []
for idx in range(1000):
    bg_svg, ink_main, ink_accent = BACKGROUNDS[idx]
    cal = CALLIGRAPHY_STYLES[idx % len(CALLIGRAPHY_STYLES)]
    flourish_svg = build_flourish(cal["flourish"], ink_accent)

    svg_code = (
        f'<svg viewBox="0 0 400 280" xmlns="http://www.w3.org/2000/svg">'
        f'{bg_svg}'
        f'{flourish_svg}'
        f'<text x="200" y="150" text-anchor="middle" font-family="{cal["font"]}" '
        f'font-size="{{{{CAL_FONT_SIZE}}}}" font-weight="{cal["weight"]}" font-style="{cal["style"]}" '
        f'fill="{ink_main}">{{{{USER_NAME}}}}</text>'
        f'</svg>'
    )

    catalog.append({
        "style_name": cal["name"],
        "svg": svg_code
    })

json_filename = "calligraphy_1000_backgrounds.json"
with open(json_filename, "w", encoding="utf-8") as f:
    json.dump(catalog, f, separators=(",", ":"))

embedded_json = json.dumps(catalog, separators=(",", ":"))

# ==========================================
# 4. BUILD STANDALONE CALLIGRAPHY STUDIO HTML
# ==========================================

html_code = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>SYNTHFORGE — Calligraphy Name Art Studio</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Alex+Brush&family=Allura&family=Cinzel+Decorative:wght@700&family=Cormorant+Garamond:ital,wght@1,700&family=Great+Vibes&family=Inter:wght@400;600;700;800&family=Marck+Script&family=Mrs+Saint+Delafield&family=Parisienne&family=Pinyon+Script&family=Sacramento&family=Space+Grotesk:wght@700&family=Tangerine:wght@700&family=UnifrakturMaguntia&display=swap" rel="stylesheet">
  <style>
    :root {{
      --bg: #070b14;
      --border: #1e293b;
      --text: #f8fafc;
      --muted: #94a3b8;
      --accent: #38bdf8;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: 'Inter', system-ui, sans-serif;
      background: radial-gradient(circle at top right, rgba(56,189,248,0.14), transparent 40%),
                  radial-gradient(circle at bottom left, rgba(245,158,11,0.12), transparent 45%),
                  var(--bg);
      color: var(--text);
      min-height: 100vh;
    }}
    .hero {{
      text-align: center;
      padding: 48px 20px 28px;
      max-width: 900px;
      margin: 0 auto;
    }}
    .tech-brand {{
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
    }}
    .tagline {{
      margin-top: 14px;
      font-size: clamp(1rem, 2.2vw, 1.2rem);
      color: #cbd5e1;
      font-weight: 500;
      line-height: 1.5;
    }}
    .studio {{
      max-width: 1240px;
      margin: 0 auto;
      padding: 0 20px 64px;
    }}
    .controls {{
      background: rgba(15, 23, 42, 0.92);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 22px;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 16px;
      align-items: end;
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.45);
    }}
    .field {{ display: flex; flex-direction: column; gap: 7px; }}
    .field label {{
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--muted);
      font-weight: 700;
    }}
    input, select {{
      background: #070b14;
      color: var(--text);
      border: 1px solid #334155;
      border-radius: 10px;
      padding: 11px 13px;
      font-size: 15px;
      outline: none;
    }}
    input:focus, select:focus {{ border-color: var(--accent); }}
    #createCalBtn {{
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
    }}
    #createCalBtn:hover {{ transform: translateY(-1px); opacity: 0.95; }}
    .action-bar {{
      margin: 18px 4px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      font-size: 14px;
      color: #93c5fd;
    }}
    .load-more-btn {{
      background: #1e293b;
      color: #f8fafc;
      border: 1px solid #334155;
      border-radius: 8px;
      padding: 8px 14px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }}
    .load-more-btn:hover {{ background: #334155; }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
      gap: 20px;
    }}
    .card {{
      background: #ffffff;
      color: #0f172a;
      border-radius: 16px;
      padding: 12px;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.3);
      display: flex;
      flex-direction: column;
      gap: 10px;
      transition: transform 0.2s ease;
    }}
    .card:hover {{ transform: translateY(-4px); }}
    .art-wrap {{
      border-radius: 12px;
      overflow: hidden;
      border: 1px solid #e2e8f0;
    }}
    .art-wrap svg {{ display: block; width: 100%; height: 196px; }}
    .style-caption {{
      font-size: 12px;
      font-weight: 700;
      color: #334155;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .dl-row {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 6px;
    }}
    .dl-btn {{
      background: #0f172a;
      color: #ffffff;
      border: none;
      border-radius: 8px;
      padding: 7px 4px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      transition: background 0.15s;
    }}
    .dl-btn:hover {{ background: #2563eb; }}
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
        <label for="calStyleSelect">Calligraphy Script</label>
        <select id="calStyleSelect">
          <option value="all">All Calligraphy Scripts (1,000 Backgrounds)</option>
          <option value="Copperplate Royal Script">Copperplate Royal Script</option>
          <option value="Spencerian Flourish">Spencerian Flourish</option>
          <option value="Grand Signature Brush">Grand Signature Brush</option>
          <option value="Gothic Blackletter">Gothic Blackletter</option>
          <option value="Imperial Engraved Roman">Imperial Engraved Roman</option>
          <option value="Parisian Pointed Pen">Parisian Pointed Pen</option>
          <option value="Fine Nib Chancery">Fine Nib Chancery</option>
          <option value="Velvet Ribbon Script">Velvet Ribbon Script</option>
          <option value="Modern Bounce Monoline">Modern Bounce Monoline</option>
          <option value="Aristocrat Aristocratic Hand">Aristocrat Aristocratic Hand</option>
          <option value="Italic Renaissance Quill">Italic Renaissance Quill</option>
          <option value="Expressive Reed Pen">Expressive Reed Pen</option>
        </select>
      </div>
      <div class="field">
        <button type="button" id="createCalBtn">Create Calligraphy</button>
      </div>
    </section>

    <div class="action-bar">
      <span id="actionMsg">Type any name above and click Create Calligraphy to explore 1,000 artistic backgrounds.</span>
      <button type="button" class="load-more-btn" id="loadMoreBtn">Show Next Backgrounds</button>
    </div>

    <section class="grid" id="calGrid"></section>
  </main>

  <script>
    const CALLIGRAPHY_DB = {embedded_json};
    let currentOffset = 0;
    const PAGE_SIZE = 48;

    function formatDisplayName(raw) {{
      const clean = (raw || "Adnan Ashiq").trim();
      if (!clean) return "Adnan Ashiq";
      return clean;
    }}

    function hydrateCalligraphy(svgTpl, nameText, styleName) {{
      // Adjust font size smoothly for short vs long names and tall scripts like Tangerine
      const isTangerine = styleName.includes("Chancery") || styleName.includes("Aristocrat");
      const baseScale = isTangerine ? 1.25 : 1.0;
      let size = 54;
      if (nameText.length > 20) size = 28;
      else if (nameText.length > 15) size = 34;
      else if (nameText.length > 11) size = 42;
      else if (nameText.length > 7) size = 48;

      const finalSize = Math.round(size * baseScale);
      return svgTpl
        .replaceAll("{{{{USER_NAME}}}}", nameText)
        .replaceAll("{{{{CAL_FONT_SIZE}}}}", finalSize);
    }}

    function renderCalligraphy(resetOffset = true) {{
      if (resetOffset) currentOffset = 0;

      const nameVal = formatDisplayName(document.getElementById("userName")?.value);
      const chosenStyle = document.getElementById("calStyleSelect")?.value || "all";
      const grid = document.getElementById("calGrid");
      const msg = document.getElementById("actionMsg");

      const pool = chosenStyle === "all"
        ? CALLIGRAPHY_DB
        : CALLIGRAPHY_DB.filter(item => item.style_name === chosenStyle);

      if (currentOffset >= pool.length) currentOffset = 0;
      const slice = pool.slice(currentOffset, currentOffset + PAGE_SIZE);

      grid.innerHTML = slice.map((item, idx) => {{
        const rendered = hydrateCalligraphy(item.svg, nameVal, item.style_name);
        return `
          <article class="card" data-card="${{idx}}">
            <div class="art-wrap">${{rendered}}</div>
            <div class="style-caption">${{item.style_name}}</div>
            <div class="dl-row">
              <button type="button" class="dl-btn" data-idx="${{idx}}" data-fmt="svg">SVG</button>
              <button type="button" class="dl-btn" data-idx="${{idx}}" data-fmt="png">PNG</button>
              <button type="button" class="dl-btn" data-idx="${{idx}}" data-fmt="jpg">JPG</button>
              <button type="button" class="dl-btn" data-idx="${{idx}}" data-fmt="webp">WEBP</button>
            </div>
          </article>
        `;
      }}).join("");

      if (msg) {{
        msg.textContent = `Showing "${{nameVal}}" in calligraphy (${{currentOffset + 1}}–${{currentOffset + slice.length}} of ${{pool.length}} backgrounds). Download any card below.`;
      }}
    }}

    function downloadArt(cardIdx, fmt) {{
      const card = document.querySelector(`.card[data-card="${{cardIdx}}"]`);
      if (!card) return;
      const svgEl = card.querySelector("svg");
      if (!svgEl) return;

      const rawName = document.getElementById("userName")?.value || "calligraphy";
      const slug = rawName.trim().toLowerCase().replace(/[^a-z0-9]+/g, "-") || "calligraphy";

      let svgStr = new XMLSerializer().serializeToString(svgEl);
      if (!svgStr.includes('xmlns="http://www.w3.org/2000/svg"')) {{
        svgStr = svgStr.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"');
      }}

      if (fmt === "svg") {{
        triggerDownload(new Blob([svgStr], {{ type: "image/svg+xml;charset=utf-8" }}), `${{slug}}-calligraphy.svg`);
        return;
      }}

      const img = new Image();
      const url = URL.createObjectURL(new Blob([svgStr], {{ type: "image/svg+xml;charset=utf-8" }}));

      img.onload = function() {{
        const canvas = document.createElement("canvas");
        canvas.width = 1600;
        canvas.height = 1120;
        const ctx = canvas.getContext("2d");

        if (fmt === "jpg") {{
          ctx.fillStyle = "#ffffff";
          ctx.fillRect(0, 0, canvas.width, canvas.height);
        }}

        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        URL.revokeObjectURL(url);

        const mimeMap = {{
          png: "image/png",
          jpg: "image/jpeg",
          webp: "image/webp"
        }};

        canvas.toBlob(blob => {{
          if (blob) triggerDownload(blob, `${{slug}}-calligraphy.${{fmt}}`);
        }}, mimeMap[fmt] || "image/png", 0.96);
      }};

      img.src = url;
    }}

    function triggerDownload(blob, filename) {{
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(a.href), 1200);
    }}

    document.addEventListener("DOMContentLoaded", function() {{
      document.getElementById("createCalBtn")?.addEventListener("click", () => renderCalligraphy(true));
      document.getElementById("calStyleSelect")?.addEventListener("change", () => renderCalligraphy(true));
      document.getElementById("loadMoreBtn")?.addEventListener("click", () => {{
        currentOffset += PAGE_SIZE;
        renderCalligraphy(false);
        window.scrollTo({{ top: 180, behavior: "smooth" }});
      }});
      document.getElementById("userName")?.addEventListener("keydown", function(e) {{
        if (e.key === "Enter") {{
          e.preventDefault();
          renderCalligraphy(true);
        }}
      }});
      document.getElementById("calGrid")?.addEventListener("click", function(e) {{
        const btn = e.target.closest(".dl-btn");
        if (!btn) return;
        downloadArt(btn.getAttribute("data-idx"), btn.getAttribute("data-fmt"));
      }});

      // Wait for Google Fonts to finish loading so calligraphy scripts render crisply
      if (document.fonts && document.fonts.ready) {{
        document.fonts.ready.then(() => renderCalligraphy(true));
      }} else {{
        renderCalligraphy(true);
      }}
    }});
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_code)

zip_filename = "synthforge_calligraphy_1000_backgrounds.zip"
with zipfile.ZipFile(zip_filename, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write(json_filename)
    zf.write("index.html")

print("Ready! Downloading", zip_filename)
files.download(zip_filename)
