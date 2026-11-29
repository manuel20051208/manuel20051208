import sys, pyfiglet
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1]
BLUE, BLUE_T = "#3B5BDB", "#5C7CFA"
W = 1200
CH = 7.8          # mono char width at 13px
X0 = 44

art = [l.rstrip() for l in pyfiglet.figlet_format("manuel ramos", font="slant").split("\n")]
while art and not art[-1].strip():
    art.pop()


def fade(t, d=0.14):
    # Visible by default: the animation only delays its appearance,
    # so it stays visible wherever SMIL does not run.
    end = t + d
    return (f'<animate attributeName="opacity" values="0;0;1" '
            f'keyTimes="0;{t/end:.4f};1" dur="{end:.2f}s" fill="freeze"/>')


parts = []
y = 84
prompt = "manuel@barranquilla"
cmd = "java -jar manuel-ramos.jar"
# Typing effect: the whole line is clipped by a rectangle that grows one character at a time.
# Its resting width covers the whole canvas, so without SMIL the command is simply visible.
start = X0 + 23 * 7.7 - 3
steps = [start + k * 7.9 for k in range(len(cmd) + 1)]
vals = ";".join(f"{v:.1f}" for v in [start] * 2 + steps + [W])
kt = ";".join(f"{v:.4f}" for v in [0, 0.18] + [0.25 + 0.72 * k / (len(steps)) for k in range(len(steps) + 1)])
parts.append(f'<clipPath id="typing"><rect x="0" y="{y-18}" width="{W}" height="26">'
             f'<animate attributeName="width" values="{vals}" keyTimes="{kt}" calcMode="discrete" dur="1.5s" fill="freeze"/></rect></clipPath>')
parts.append(f'<text x="{X0}" y="{y}" class="mono" font-size="14" xml:space="preserve" clip-path="url(#typing)"><tspan fill="{BLUE_T}">{prompt}</tspan><tspan fill="#71717a">:~$</tspan> <tspan fill="#fafafa">{cmd}</tspan></text>')

# ASCII art + info block
y += 26
art_top = y
t = 1.7
for i, line in enumerate(art):
    parts.append(f'<text x="{X0}" y="{y}" class="mono" font-size="14" font-weight="700" fill="url(#artfill)" xml:space="preserve">{esc(line)}{fade(t + i*0.07)}</text>')
    y += 17
art_bottom = y

info = [
    '<tspan fill="#71717a"> :: </tspan><tspan fill="#fafafa" font-weight="700">Manuel Ramos</tspan><tspan fill="#71717a"> ::</tspan><tspan fill="#52525b">   (v2026.11)</tspan>',
    '<tspan fill="#71717a">role    </tspan><tspan fill="#d4d4d8">Java Backend Developer</tspan>',
    '<tspan fill="#71717a">base    </tspan><tspan fill="#d4d4d8">Barranquilla, Colombia</tspan>',
    f'<tspan fill="#71717a">status  </tspan><tspan fill="{BLUE_T}" font-weight="700">OPEN TO WORK</tspan>',
]
ix = 720
iy = art_top + 2
for i, row in enumerate(info):
    parts.append(f'<text x="{ix}" y="{iy}" class="mono" font-size="14" xml:space="preserve">{row}{fade(2.15 + i*0.08)}</text>')
    iy += 22
parts.append(f'<line x1="{ix-28}" y1="{art_top-14}" x2="{ix-28}" y2="{art_top + 72}" stroke="#232326">{fade(2.15)}</line>')

# Spring-style startup log
y = art_bottom + 26
cols = [X0, X0 + 13*CH, X0 + 19*CH, X0 + 26*CH, X0 + 44*CH]


def seg(text, color="#d4d4d8", bold=False):
    b = ' font-weight="700"' if bold else ''
    return f'<tspan fill="{color}"{b}>{esc(text)}</tspan>'


def wh(s):
    return seg(s, "#fafafa")


logs = [
    [seg("Starting "), wh("ManuelRamos"), seg(" using Java 25 · Barranquilla, CO")],
    [seg("Flyway: successfully validated "), wh("10 migrations"), seg(" · schema is up to date")],
    [seg("Stack loaded: Spring Boot 4 · PostgreSQL 16 · Docker · AWS EC2 · Next.js")],
    [seg("Mapped "), seg("GET ", BLUE_T, True), wh("/projects/habita   "), seg(" → residential complex management")],
    [seg("Mapped "), seg("GET ", BLUE_T, True), wh("/projects/biz-admin"), seg(" → multi-vendor e-commerce")],
    [seg("CI/CD ready: push → tests → Docker image → GHCR → EC2")],
    [seg("Tomcat started on port "), wh("8080"), seg(" (http) with context path '/'")],
    [wh("Started ManuelRamos in 2.41 seconds"), seg(" · status: "), seg("OPEN TO WORK", BLUE_T, True)],
]
t = 2.7
for i, msg in enumerate(logs):
    ms = 1137 + i * 211; ts = f"09:00:{ms // 1000:02d}.{ms % 1000:03d}"
    if i == len(logs) - 1:
        t += 0.45
    parts.append(
        f'<text y="{y}" class="mono" font-size="13" xml:space="preserve">'
        f'<tspan x="{cols[0]}" fill="#52525b">{ts}</tspan>'
        f'<tspan x="{cols[1]}" fill="{BLUE_T}" font-weight="700">INFO</tspan>'
        f'<tspan x="{cols[2]}" fill="#52525b">[main]</tspan>'
        f'<tspan x="{cols[3]}" fill="#8a8a8f">d.m.ManuelRamos</tspan>'
        f'<tspan x="{cols[4]-2*CH:.1f}" fill="#52525b">:</tspan>'
        f'<tspan x="{cols[4]:.1f}">{"".join(msg)}</tspan>'
        f'{fade(t)}</text>')
    y += 24
    t += 0.32

# Final prompt with blinking cursor
y += 14
t += 0.3
parts.append(f'<text x="{X0}" y="{y}" class="mono" font-size="14" xml:space="preserve"><tspan fill="{BLUE_T}">{prompt}</tspan><tspan fill="#71717a">:~$</tspan> '
             f'<tspan fill="{BLUE_T}">█<animate attributeName="fill-opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" begin="{t:.2f}s" repeatCount="indefinite"/></tspan>'
             f'{fade(t)}</text>')

H = int(y + 34)
label = ("Terminal: manuel@barranquilla runs java -jar manuel-ramos.jar. ASCII art: manuel ramos. "
         ":: Manuel Ramos :: (v2026.11). Role: Java Backend Developer. Base: Barranquilla, Colombia. Status: open to work. "
         "Startup log: Starting ManuelRamos using Java 25. Flyway validated 10 migrations. "
         "Stack: Spring Boot 4, PostgreSQL 16, Docker, AWS EC2, Next.js. "
         "Mapped GET /projects/habita, residential complex management. Mapped GET /projects/biz-admin, multi-vendor e-commerce. "
         "CI/CD: push, tests, Docker image, GHCR, EC2. Tomcat started on port 8080. Started ManuelRamos in 2.41 seconds, status: open to work.")

body = "\n".join("  " + p for p in parts)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', Menlo, monospace; }}
  </style>
  <defs>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="#ffffff" stroke-opacity="0.03"/>
    </pattern>
    <radialGradient id="glow" cx="88%" cy="0%" r="60%">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0.20"/>
      <stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="artfill" x1="{X0}" y1="0" x2="{X0 + 74*8.4:.0f}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#fafafa"/>
      <stop offset="0.55" stop-color="#c7d0f8"/>
      <stop offset="1" stop-color="{BLUE_T}"/>
    </linearGradient>
    <clipPath id="round"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#round)">
    <rect width="{W}" height="{H}" fill="#0a0a0b"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <rect width="{W}" height="{H}" fill="url(#glow)"/>
    <rect width="{W}" height="42" fill="#111113"/>
    <line x1="0" y1="42.5" x2="{W}" y2="42.5" stroke="#232326"/>
  </g>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#26262a"/>
  <circle cx="24" cy="21" r="6" fill="#3f3f46"/><circle cx="44" cy="21" r="6" fill="#3f3f46"/><circle cx="64" cy="21" r="6" fill="#3f3f46"/>
  <text x="{W/2:.0f}" y="26" class="mono" font-size="12" fill="#71717a" text-anchor="middle">manuel-ramos — java -jar — 120×32</text>
  <text x="{W-24}" y="26" class="mono" font-size="11" letter-spacing="2" fill="#52525b" text-anchor="end">SPRING BOOT 4 · JAVA 25</text>
{body}
</svg>
'''
open(OUT, "w", encoding="utf-8").write(svg)
print("height", H)
