"""Generate the profile artwork from the public Relay demonstration screenshot."""

from base64 import b64encode
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# This crop shows the demo window from https://relayhost.ru/ru.webp.
SCREENSHOT = ROOT / "source" / "relay-overview.jpg"

PALETTES = {
    "light": {
        "paper": "#f0edf8", "plane": "#d9d5fa", "edge": "#adabef", "accent": "#4b55c6",
        "ink": "#25213d", "code": "#3e387a", "window": "#262342",
    },
    "dark": {
        "paper": "#1e2337", "plane": "#303964", "edge": "#4d5ba4", "accent": "#9ca7ff",
        "ink": "#f5f2ff", "code": "#d4d7ff", "window": "#15192c",
    },
}

# Five outlines for the name in this profile graphic, separate from the product logo.
RELAY = """
<path d="M1 0h36c19 0 30 9 30 25 0 12-6 21-17 24l21 32H50L31 52H19v29H1zm18 15v22h17c8 0 13-4 13-11s-5-11-13-11z"/>
<path transform="translate(73)" d="M59 57H17c2 9 8 13 17 13 7 0 13-2 17-6l7 10c-6 6-14 9-25 9C13 83 0 70 0 51s13-32 31-32c17 0 28 12 28 31zM17 45h27c-1-8-6-13-13-13s-12 5-14 13z"/>
<path transform="translate(142)" d="M1 0h17v63c0 5 2 7 7 7h3v11H17C6 81 1 76 1 66z"/>
<path transform="translate(174)" d="M54 81H39v-7c-5 6-11 9-19 9C8 83 0 75 0 64c0-12 9-20 23-20h15v-2c0-7-5-10-12-10-7 0-13 2-17 6L2 28c6-6 15-9 26-9 17 0 26 9 26 24zM38 55H26c-6 0-10 3-10 8s4 7 9 7c7 0 13-5 13-11z"/>
<path transform="translate(231)" d="M0 21h18l15 38 14-38h17L39 84c-6 15-12 20-25 20H6V91h6c6 0 9-4 12-11z"/>
""".strip()


def feature(colors, screenshot):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="214" viewBox="0 0 920 214">
  <title>Relay Desktop — экран обзора</title>
  <defs>
    <clipPath id="window"><rect width="516" height="228.223" rx="8"/></clipPath>
  </defs>
  <path fill="{colors["paper"]}" d="M0 0h920v214H0z"/>
  <path fill="{colors["plane"]}" d="M494 0h426v214H384z"/>
  <path fill="none" stroke="{colors["edge"]}" d="M514 0 404 214M537 0 427 214"/>
  <path fill="{colors["edge"]}" d="M765 176h155v38H746z" opacity=".8"/>
  <path fill="{colors["accent"]}" d="M0 210h165l-2 4H0z"/>
  <g transform="translate(47 39) scale(.99)" fill="{colors["ink"]}" fill-rule="evenodd">
    {RELAY}
  </g>
  <g fill="{colors["code"]}" font-family="ui-monospace, Menlo, monospace" font-size="20" font-weight="600">
    <text x="50" y="175">localhost</text>
    <text x="227" y="175">HTTPS</text>
  </g>
  <path fill="none" stroke="{colors["accent"]}" stroke-width="2" d="M163 168h45m-8-7 8 7-8 7"/>
  <g transform="translate(491 27) rotate(-5 258 114)">
    <rect x="7" y="10" width="516" height="228.223" rx="8" fill="{colors["window"]}" opacity=".28"/>
    <image width="516" height="228.223" preserveAspectRatio="none" clip-path="url(#window)" href="data:image/jpeg;base64,{screenshot}"/>
    <rect width="516" height="228.223" rx="8" fill="none" stroke="{colors["window"]}" stroke-width="2"/>
  </g>
  <path fill="{colors["accent"]}" d="M842 0h78v4h-80z"/>
</svg>
'''


def main():
    screenshot = b64encode(SCREENSHOT.read_bytes()).decode("ascii")
    (ROOT / "assets").mkdir(exist_ok=True)
    for theme, colors in PALETTES.items():
        (ROOT / "assets" / f"relay-feature-{theme}.svg").write_text(
            feature(colors, screenshot), encoding="utf-8"
        )


if __name__ == "__main__":
    main()
