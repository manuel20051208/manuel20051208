"""Generates the profile hero in two themes: python hero.py  ->  hero-dark.svg + hero-light.svg"""
from pathlib import Path

W, H = 1200, 290
BLUE = "#3B5BDB"

THEMES = {
    "dark": dict(bg="#0a0a0b", grid="#ffffff", grid_op="0.035", border="#26262a", text="#fafafa",
                 sub="#d4d4d8", muted="#8a8a8f", faint="#71717a", sep="#232326", pill="#141416",
                 pill_border="#2a2a2e", accent="#5C7CFA", glow_op="0.18"),
    "light": dict(bg="#ffffff", grid="#000000", grid_op="0.04", border="#e4e4e7", text="#0a0a0b",
                  sub="#27272a", muted="#52525b", faint="#71717a", sep="#e4e4e7", pill="#f4f4f5",
                  pill_border="#e4e4e7", accent="#3B5BDB", glow_op="0.10"),
}

STATS = [("380", "TESTS"), ("229", "ENDPOINTS"), ("24", "MIGRATIONS")]

LABEL = ("Manuel Ramos. Java backend developer in Barranquilla, Colombia. Open to work. "
         "Spring Boot APIs for payments, stock and bookings. Tested in CI, deployed to AWS. "
         "Every claim below links to the code. 380 tests, 229 endpoints, 24 database migrations "
         "across 2 deployed apps.")


def render(t):
    stats = []
    x0, colw = 792, 124
    for i, (num, lab) in enumerate(STATS):
        x = x0 + i * colw
        stats.append(f'''
  <rect x="{x}" y="128" width="22" height="3" rx="1.5" fill="{BLUE}"/>
  <text x="{x - 2}" y="182" class="sans" font-size="46" font-weight="800" letter-spacing="-1.5" fill="{t['text']}">{num}</text>
  <text x="{x}" y="208" class="mono" font-size="11" letter-spacing="2" fill="{t['faint']}">{lab}</text>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{LABEL}">
  <style>
    .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', Menlo, monospace; }}
  </style>
  <defs>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_op']}"/>
    </pattern>
    <radialGradient id="glow" cx="90%" cy="0%" r="60%">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="{t['glow_op']}"/>
      <stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="round"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  </defs>

  <g clip-path="url(#round)">
    <rect width="{W}" height="{H}" fill="{t['bg']}"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <rect width="{W}" height="{H}" fill="url(#glow)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['border']}"/>

  <rect x="60" y="52" width="36" height="4" rx="2" fill="{BLUE}"/>
  <text x="60" y="90" class="mono" font-size="13" letter-spacing="3" fill="{t['faint']}">JAVA BACKEND DEVELOPER  /  BARRANQUILLA, CO</text>
  <text x="56" y="160" class="sans" font-size="64" font-weight="800" letter-spacing="-2" fill="{t['text']}">Manuel Ramos</text>
  <text x="60" y="206" class="sans" font-size="22" font-weight="600" fill="{t['sub']}">Spring Boot APIs for payments, stock and bookings.</text>
  <text x="60" y="238" class="sans" font-size="18" fill="{t['muted']}">Tested in CI, deployed to AWS. Every claim below links to the code.</text>

  <line x1="744" y1="60" x2="744" y2="238" stroke="{t['sep']}"/>

  <g transform="translate(792 52)">
    <rect width="164" height="32" rx="16" fill="{t['pill']}" stroke="{t['pill_border']}"/>
    <circle cx="20" cy="16" r="4" fill="{BLUE}"/>
    <text x="34" y="21" class="mono" font-size="12" letter-spacing="1.5" fill="{t['sub']}">OPEN TO WORK</text>
  </g>
{''.join(stats)}
  <text x="792" y="240" class="mono" font-size="11" letter-spacing="2" fill="{t['faint']}">ACROSS 2 DEPLOYED APPS</text>
</svg>
'''


if __name__ == "__main__":
    here = Path(__file__).parent
    for name, theme in THEMES.items():
        (here / f"hero-{name}.svg").write_text(render(theme), encoding="utf-8")
        print("wrote", f"hero-{name}.svg")
