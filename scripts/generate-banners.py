# Co-authored-by: Claude Sonnet 5.5 <noreply@anthropic.com>
"""Generates the banners of the FestivAR organization.

Usage:  python scripts/generate-banners.py profile/banners

Writes one SVG per banner (festivar, dashboard, documentation, preview, demos,
architecture, use-condition, organization) in the folder given as argument.
Each banner has its own accent color on the dark background of the app
(#121410); the drawings are in the BANNERS table at the bottom of this file.
Only the Python standard library is needed.
"""
import sys, os

OUT = sys.argv[1]
FONT = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

ART_STYLE = 'fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'


def svg(c0, c1, c2, kicker, title, subtitle, art, accent):
    art = art.replace('#ffffff', accent).replace('#2a1a6e', '#121410')
    style = ART_STYLE.replace('#ffffff', accent)
    if isinstance(title, str):
        text = f'''    <text x="62" y="164" font-size="58" font-weight="800">{title}</text>
    <text x="64" y="208" font-size="23" font-weight="500" fill="#C2C6B4">{subtitle}</text>'''
    else:
        text = f'''    <text x="62" y="150" font-size="54" font-weight="800">{title[0]}</text>
    <text x="62" y="206" font-size="54" font-weight="800">{title[1]}</text>'''
    return f'''<!-- Co-authored-by: Claude Sonnet 5.5 <noreply@anthropic.com> -->
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c0}"/>
      <stop offset="0.55" stop-color="{c1}"/>
      <stop offset="1" stop-color="{c2}"/>
    </linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.2" fill="{accent}" fill-opacity="0.12"/>
    </pattern>
  </defs>

  <rect width="1200" height="300" rx="20" fill="url(#bg)"/>
  <rect width="1200" height="300" rx="20" fill="url(#grid)"/>

  <g transform="translate(760 45)" {style}>
{art}
  </g>

  <rect x="64" y="62" width="44" height="4" rx="2" fill="{accent}"/>
  <g font-family="{FONT}" fill="#F2F4EC">
    <text x="64" y="102" font-size="18" font-weight="600" letter-spacing="4" fill="{accent}">{kicker}</text>
{text}
  </g>
</svg>
'''


# ---------- illustrations (box of about 370 x 210) ----------

APP = '''    <rect x="130" y="0" width="110" height="210" rx="22" fill="#ffffff" fill-opacity="0.10"/>
    <rect x="167" y="11" width="36" height="6" rx="3" fill="#ffffff" fill-opacity="0.5" stroke="none"/>
    <ellipse cx="185" cy="152" rx="44" ry="11" stroke-dasharray="5 5" stroke-opacity="0.7"/>
    <path d="M185 66 L216 84 L216 120 L185 138 L154 120 L154 84 Z" fill="#ffffff" fill-opacity="0.18"/>
    <path d="M154 84 L185 102 L216 84 M185 102 V138" stroke-opacity="0.9"/>
    <path d="M150 188 H220" stroke-opacity="0.5"/>
    <g stroke-opacity="0.85">
      <path d="M60 78 a16 16 0 1 1 0.01 0 Z M60 78 V120" />
      <circle cx="60" cy="62" r="5" fill="#ffffff" fill-opacity="0.5"/>
      <path d="M270 175 L305 120 L340 175 Z" fill="#ffffff" fill-opacity="0.12"/>
      <path d="M296 175 L305 150 L314 175" stroke-opacity="0.7"/>
      <path d="M262 175 H348" stroke-opacity="0.6"/>
      <path d="M90 40 q40 -30 40 0" stroke-dasharray="4 5" stroke-opacity="0.6"/>
    </g>'''

bars = ''
tops = []
for i, h in enumerate([60, 95, 75, 130, 110, 160]):
    x = 20 + i * 52
    bars += f'      <rect x="{x}" y="{190-h}" width="30" height="{h}" rx="6" fill="#ffffff" fill-opacity="{0.28 if i == 5 else 0.14}"/>\n'
    tops.append((x + 15, 190 - h - 20))
pts = ' '.join(f'{x},{y}' for x, y in tops)
dots = ''.join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#ffffff"/>' for x, y in tops)
DASH = f'''    <path d="M0 190 H370" stroke-opacity="0.6"/>
    <path d="M0 140 H370 M0 90 H370 M0 40 H370" stroke-opacity="0.15" stroke-dasharray="3 6"/>
    <g stroke-opacity="0.9">
{bars.rstrip()}
    </g>
    <polyline points="{pts}" stroke-width="2.5"/>
    <g stroke="none">{dots}</g>'''

DOCS = '''    <rect transform="rotate(8 215 105)" x="140" y="8" width="160" height="196" rx="12" fill="#ffffff" fill-opacity="0.07" stroke-opacity="0.55"/>
    <rect x="120" y="0" width="160" height="204" rx="12" fill="#ffffff" fill-opacity="0.14"/>
    <path d="M140 30 H212" stroke-width="5"/>
    <path d="M140 58 H258 M140 76 H258 M140 94 H230" stroke-opacity="0.7"/>
    <rect x="140" y="112" width="120" height="44" rx="7" stroke-dasharray="5 5" stroke-opacity="0.7"/>
    <path d="M140 176 H258 M140 192 H214" stroke-opacity="0.7"/>
    <g stroke-opacity="0.8">
      <path d="M32 52 L58 118 L26 170 M58 118 L120 100"/>
      <path d="M280 84 L334 58 M300 130 L346 142"/>
      <circle cx="32" cy="52" r="8" fill="#ffffff" fill-opacity="0.4"/>
      <circle cx="58" cy="118" r="10" fill="#ffffff" fill-opacity="0.4"/>
      <circle cx="26" cy="170" r="6" fill="#ffffff" fill-opacity="0.4"/>
      <circle cx="334" cy="58" r="8" fill="#ffffff" fill-opacity="0.4"/>
      <circle cx="346" cy="142" r="6" fill="#ffffff" fill-opacity="0.4"/>
    </g>'''

PREVIEW = '''    <rect x="10" y="40" width="84" height="150" rx="16" fill="#ffffff" fill-opacity="0.07" stroke-opacity="0.5"/>
    <path d="M26 66 H78 M26 82 H66 M26 110 H78 V150 H26 Z" stroke-opacity="0.4"/>
    <rect x="276" y="40" width="84" height="150" rx="16" fill="#ffffff" fill-opacity="0.07" stroke-opacity="0.5"/>
    <path d="M292 66 H344 M292 82 H332 M292 110 H344 V150 H292 Z" stroke-opacity="0.4"/>
    <rect x="130" y="0" width="110" height="210" rx="22" fill="#ffffff" fill-opacity="0.10"/>
    <path d="M148 34 H190 M148 52 H178" stroke-opacity="0.45"/>
    <path d="M148 80 H222 V132 H148 Z" stroke-opacity="0.45" fill="#ffffff" fill-opacity="0.06"/>
    <path d="M185 80 H222 V132 H185 Z" fill="#ffffff" fill-opacity="0.25" stroke="none"/>
    <path d="M148 154 H222 M148 172 H204" stroke-opacity="0.45"/>
    <path d="M185 10 V200" stroke-width="2.5"/>
    <circle cx="185" cy="105" r="17" fill="#ffffff" stroke="none"/>
    <path d="M180 98 L173 105 L180 112 M190 98 L197 105 L190 112" stroke="#2a1a6e" stroke-width="2.5"/>'''

ticks = ''.join(f'<path d="M{40 + i*36} 152 v-10" stroke-opacity="0.35"/>' for i in range(9))
DEMOS = f'''    <rect x="10" y="10" width="350" height="190" rx="18" fill="#ffffff" fill-opacity="0.10"/>
    <g stroke="none" fill="#ffffff" fill-opacity="0.55"><circle cx="34" cy="32" r="4.5"/><circle cx="52" cy="32" r="4.5"/><circle cx="70" cy="32" r="4.5"/></g>
    <circle cx="185" cy="90" r="40" fill="#ffffff" fill-opacity="0.16"/>
    <path d="M172 68 L208 90 L172 112 Z" fill="#ffffff" stroke-width="2.5"/>
    {ticks}
    <path d="M40 170 H330" stroke-opacity="0.35" stroke-width="4"/>
    <path d="M40 170 H200" stroke-width="4"/>
    <circle cx="200" cy="170" r="7" fill="#ffffff" stroke="none"/>'''

ARCH = '''    <g stroke-opacity="0.9">
      <rect x="0" y="0" width="70" height="40" rx="8" fill="#ffffff" fill-opacity="0.12"/>
      <rect x="100" y="0" width="70" height="40" rx="8" fill="#ffffff" fill-opacity="0.12"/>
      <rect x="200" y="0" width="70" height="40" rx="8" fill="#ffffff" fill-opacity="0.12"/>
      <rect x="300" y="0" width="70" height="40" rx="8" fill="#ffffff" fill-opacity="0.12" stroke-dasharray="5 5"/>
      <rect x="0" y="70" width="70" height="40" rx="8" fill="#ffffff" fill-opacity="0.12"/>
      <rect x="100" y="70" width="70" height="40" rx="8" fill="#ffffff" fill-opacity="0.12"/>
      <rect x="200" y="70" width="70" height="40" rx="8" fill="#ffffff" fill-opacity="0.12"/>
      <rect x="300" y="70" width="70" height="40" rx="8" fill="#ffffff" fill-opacity="0.12" stroke-dasharray="5 5"/>
      <rect x="0" y="140" width="370" height="40" rx="8" fill="#ffffff" fill-opacity="0.2"/>
    </g>
    <g stroke-opacity="0.7" stroke-width="1.6">
      <path d="M35 40 V70 M135 40 V70 M235 40 V70 M335 40 V70"/>
      <path d="M35 110 V140 M135 110 V140 M235 110 V140 M335 110 V140"/>
      <path d="M30 134 L35 140 L40 134 M130 134 L135 140 L140 134 M230 134 L235 140 L240 134 M330 134 L335 140 L340 134"/>
      <path d="M60 180 V210 M185 180 V210 M310 180 V210"/>
    </g>'''

rows = ''
for y in (62, 102, 142):
    rows += f'      <circle cx="30" cy="{y}" r="11" fill="#ffffff" fill-opacity="0.2"/><path d="M25 {y} l4 4 l7 -8"/><path d="M54 {y} H150" stroke-opacity="0.7"/>\n'
HELP = f'''    <rect x="0" y="26" width="180" height="150" rx="16" fill="#ffffff" fill-opacity="0.10"/>
    <g>
{rows.rstrip()}
    </g>
    <circle cx="275" cy="100" r="66" fill="#ffffff" fill-opacity="0.12"/>
    <circle cx="275" cy="100" r="66" stroke-dasharray="6 7" stroke-opacity="0.6"/>
    <path d="M250 84 a25 25 0 1 1 38 21 c-9 6 -13 11 -13 22" stroke-width="7"/>
    <circle cx="275" cy="152" r="5" fill="#ffffff" stroke="none"/>'''

import math
_sat = ['#D9FF3D', '#3DD6F5', '#4DF0A8', '#B388FF', '#FFB955', '#FF7A9C', '#7C9CFF']
_lines = _nodes = ''
for i, col in enumerate(_sat):
    a = math.radians(-90 + i * 360 / 7)
    x, y = 185 + 150 * math.cos(a), 105 + 88 * math.sin(a)
    _lines += f'    <path d="M185 105 L{x:.1f} {y:.1f}" stroke="{col}" stroke-opacity="0.7"/>\n'
    _nodes += f'    <circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="{col}" fill-opacity="0.25" stroke="{col}"/>\n'
ORG = (_lines + _nodes + '    <circle cx="185" cy="105" r="28" fill="#ffffff" fill-opacity="0.18"/>\n'
       '    <circle cx="185" cy="105" r="9" fill="#ffffff" stroke="none"/>')


def mix(accent, t, base='#121410'):
    a = [int(accent[i:i+2], 16) for i in (1, 3, 5)]
    c = [int(base[i:i+2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(c[k] + (a[k] - c[k]) * t) for k in range(3))


def pal(accent):
    return ('#121410', mix(accent, 0.16), mix(accent, 0.5))


BANNERS = {
    'organization': (*pal('#E6E9DC'), 'THE ORGANIZATION', 'All repositories',
                     'Every FestivAR project in one place', ORG, '#E6E9DC'),
    'festivar': (*pal('#D9FF3D'), 'THE ANDROID APP', 'FestivAR',
                 'Prepare and run an event with your volunteers', APP, '#D9FF3D'),
    'dashboard': (*pal('#3DD6F5'), 'LIVE PROJECT METRICS', 'Dashboard',
                  'Contributors, reviews, trends and badges', DASH, '#3DD6F5'),
    'documentation': (*pal('#4DF0A8'), 'HOW IT IS BUILT', 'Documentation',
                      'Guides, feature notes and dependencies', DOCS, '#4DF0A8'),
    'preview': (*pal('#B388FF'), 'EVERY SPRINT', 'Weekly Preview',
                'New screens, before and after, every state', PREVIEW, '#B388FF'),
    'demos': (*pal('#FFB955'), 'WEEK BY WEEK', 'Demos',
              'The walkthrough of each sprint', DEMOS, '#FFB955'),
    'architecture': (*pal('#FF7A9C'), 'SYSTEM DESIGN', ('Architecture', 'Diagram'),
                     '', ARCH, '#FF7A9C'),
    'use-condition': (*pal('#7C9CFF'), 'TERMS · ROLES · TUTORIAL', 'Help Center',
                      'Everything volunteers need to know', HELP, '#7C9CFF'),
}

os.makedirs(OUT, exist_ok=True)
for name, args in BANNERS.items():
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(svg(*args))
print('written', ', '.join(BANNERS))
