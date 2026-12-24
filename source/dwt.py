"""Render both profile banners with the standard library."""
from pathlib import Path

assets = Path(__file__).resolve().parents[1] / "assets"
themes = {
    "dark": ("#241c1b", "#503324", "#92613c", "#ffc360", "#fff3dc"),
    "light": ("#fff4dc", "#ffda99", "#dfa458", "#974208", "#352119"),
}
ticks = "".join(
    f'<path transform="rotate({i*6})" stroke-width="{4 if i%5==0 else 1.5}" d="M0 -110v{13 if i%5==0 else 6}"/>'
    for i in range(60)
)
for theme, (bg, panel, line, accent, ink) in themes.items():
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="214" viewBox="0 0 920 214">
  <title>Don't Waste Time — мод для Don't Starve Together</title>
  <defs>
    <linearGradient id="gold" x2="1" y2="1"><stop stop-color="#fc9634"/><stop offset=".32" stop-color="#ffe89c"/><stop offset=".58" stop-color="#d47920"/><stop offset=".82" stop-color="#ffc552"/><stop offset="1" stop-color="#9a4812"/></linearGradient>
  </defs>
  <path fill="{bg}" d="M0 0h920v214H0z"/>
  <path fill="{panel}" d="M494 0h426v214H384z"/>
  <path stroke="{line}" d="M514 0 404 214M537 0 427 214"/>
  <path fill="{accent}" d="M0 210h165l-2 4H0zM840 0h80v4h-82z"/>
  <g fill="{ink}" font-family="Arial, Helvetica, sans-serif" font-weight="900" font-size="62" letter-spacing="-2">
    <text x="45" y="71">Don't Waste</text><text x="45" y="132">Time</text>
  </g>
  <g fill="{ink}" font-family="Menlo, monospace" font-size="19" font-weight="bold">
    <text x="50" y="177">DST</text><text x="185" y="177">Item Speedrun</text>
  </g>
  <path stroke="{accent}" fill="none" stroke-width="2" d="M104 170h61m-8-7 8 7-8 7"/>
  <g transform="translate(706 177) rotate(-17)">
    <circle cx="7" cy="10" r="141" opacity=".22"/>
    <g fill="url(#gold)" stroke="#321d12" stroke-width="4">
      <rect x="-13" y="-159" width="26" height="30" rx="4"/>
      <rect x="-27" y="-174" width="54" height="20" rx="6"/>
      <rect transform="rotate(42)" x="-17" y="-155" width="34" height="24" rx="5"/>
      <circle r="141"/><circle r="122" fill="#211e1a"/>
    </g>
    <circle r="116" fill="none" stroke="#bc8643"/>
    <g stroke="#ffdc95">{ticks}</g>
    <g fill="#fff1cd" font-family="Arial, sans-serif" font-size="22" font-weight="bold" text-anchor="middle">
      <text y="-72">60</text><text x="-82" y="8">45</text><text x="82" y="8">15</text>
    </g>
    <path d="M-5 0 0-99 5 0 3 28H-3Z" transform="rotate(63)" fill="#ff973d"/>
    <circle r="10" fill="url(#gold)"/><circle r="4" fill="#362316"/>
  </g>
</svg>
"""
    (assets / f"dwt-feature-{theme}.svg").write_text(svg, encoding="utf-8")
