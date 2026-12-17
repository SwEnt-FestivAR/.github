# Co-authored-by: Claude Sonnet 5.5 <noreply@anthropic.com>
"""Generate the link buttons of the wiki sidebar, in the colors of the FestivAR banners.

Usage: python scripts/generate-sidebar.py profile/sidebar
"""
import os
import sys
from xml.sax.saxutils import escape

BG, TEXT = "#17180F", "#F2F4EC"
LIME, CYAN, PINK, AMBER, SOFT = "#D9FF3D", "#3DD6F5", "#FF7A9C", "#FFB955", "#E6E9DC"

BUTTONS = [
    ("home", "🏠", "Home", LIME), ("use-conditions", "🛟", "Use conditions", LIME),
    ("dashboard", "📊", "Dashboard", CYAN), ("preview", "🎬", "Preview", CYAN),
    ("demos", "🎥", "Demos", CYAN), ("documentation", "📚", "Documentation", CYAN),
    ("architecture", "🧩", "Architecture diagram", PINK), ("m3", "✅", "M3 (current)", PINK),
    ("contribution", "🤝", "Contribution", AMBER), ("ai-pipelines", "🤖", "AI pipelines", AMBER),
    ("link-screen", "🧭", "Link your screen", AMBER), ("issue-template", "📝", "Issue template", AMBER),
    ("pr-template", "🔀", "PR template", AMBER), ("review-template", "🔍", "Review template", AMBER),
    ("organization", "🌐", "All the repositories", SOFT),
]

def svg(emoji, label, accent):
    return f"""<!-- Co-authored-by: Claude Sonnet 5.5 <noreply@anthropic.com> -->
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 34" width="240" height="34" role="img" aria-label="{escape(label)}">
  <rect x="0.5" y="0.5" width="239" height="33" rx="8" fill="{BG}" stroke="{accent}" stroke-opacity="0.45"/>
  <rect x="0.5" y="0.5" width="5" height="33" rx="2.5" fill="{accent}"/>
  <text x="22" y="22" font-family="Segoe UI Emoji, Apple Color Emoji, Noto Color Emoji, sans-serif" font-size="14">{emoji}</text>
  <text x="46" y="22" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="14" font-weight="600" fill="{TEXT}">{escape(label)}</text>
  <text x="224" y="22" text-anchor="end" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="14" font-weight="700" fill="{accent}">›</text>
</svg>
"""

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for name, emoji, label, accent in BUTTONS:
    with open(os.path.join(out, name + ".svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg(emoji, label, accent))
