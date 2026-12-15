from pathlib import Path
from xml.sax.saxutils import escape


PAPER = "#f5f2e7"
BLUE = "#243ff0"
INK = "#10152d"
ICE = "#aabcff"
LILAC = "#eae1ff"

# Vector alphabet drawn for this particular headline on a 72-unit cap height.
CUT_LETTERS = {
    "А": (68, "M0 72 26 0H43L70 72H51L46 58H23L18 72ZM28 44H41L34.5 24Z"),
    "Ч": (66, "M3 0H21V25Q21 34 31 34H45V0H63V72H45V50H29Q3 50 3 26Z"),
    "Т": (63, "M0 0H63V16H40V72H22V16H0Z"),
    "О": (72, "M36-1C57-1 71 14 71 36S57 73 36 73 1 58 1 36 15-1 36-1ZM36 15C25 15 20 24 20 36S25 57 36 57 52 48 52 36 46 15 36 15Z"),
    ",": (22, "M3 56H21L15 79 4 84 8 72H3Z"),
    "Е": (58, "M3 0H56V15H21V28H51V43H21V57H57V72H3Z"),
    "С": (67, "M64 15 51 26C46 18 42 15 35 15 25 15 19 24 19 36 19 49 25 57 35 57 43 57 48 53 52 46L66 56C60 66 50 73 35 73 14 73 1 58 1 36S15-1 35-1C48-1 58 4 64 15Z"),
    "Л": (71, "M12 0H68V72H50V16H29L25 53C23 67 15 73 2 73V57C6 56 8 52 9 44Z"),
    "И": (70, "M3 0H21V44L50 0H67V72H49V28L20 72H3Z"),
    " ": (25, ""),
}


def svg(width, height, contents, title=None):
    label = f"<title>{escape(title)}</title>\n" if title else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n{label}{contents.strip()}\n</svg>\n'
    )


def cut_letters(phrase, x, y, scale=1, fill=PAPER, spacing=3):
    outlines = []
    offset = 0
    for char in phrase:
        advance, path = CUT_LETTERS[char]
        if path:
            outlines.append(f'<path transform="translate({offset})" d="{path}"/>')
        offset += advance + spacing
    return (
        f'<g fill="{fill}" fill-rule="evenodd" transform="translate({x} {y}) scale({scale})">\n'
        + "\n".join(outlines)
        + "\n</g>"
    )


def slice_banner():
    style = """
<style>
@media (prefers-reduced-motion: no-preference) {
  .register { animation: settle 3.6s cubic-bezier(.36,.03,.35,1) both }
}
@keyframes settle {
  0%, 100% { transform: translateX(0) }
  46% { transform: translateX(13px) }
}
</style>"""
    return svg(920, 352, f"""
<defs>
  <pattern id="dots" width="7" height="7" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.02" fill="{ICE}"/>
  </pattern>
  <clipPath id="registration"><path d="M673 0H920V352H546Z"/></clipPath>
</defs>
{style}
<path fill="{BLUE}" d="M0 0h920v352H0z"/>
<path fill="{INK}" d="M686 0H920V352H568Z"/>
<path fill="#405cf4" d="M670 0H715L589 352H543Z"/>
<path fill="#536ff8" d="M659 0H667L540 352H532Z"/>
<path fill="#152b9c" d="M0 302H359L341 352H0Z"/>
<path fill="{INK}" d="M0 315H245L232 352H0Z"/>
<path fill="{ICE}" d="M0 315H68L62 327H0Z"/>
<path fill="{ICE}" d="M0 323H238V324H0Z" opacity=".54"/>
<path fill="#19265e" d="M819 0H920V131H772Z"/>
<path fill="url(#dots)" opacity=".67" d="M856 0H920V112H816Z"/>
<path fill="#1d3290" d="M754 280H920V352H729Z"/>
<path fill="#3956e9" d="M847 292H920V352H825Z"/>
<path fill="url(#dots)" opacity=".64" d="M874 294H920V352H853Z"/>
<path fill="{ICE}" d="M747 319H920V320H747Z" opacity=".53"/>
<g clip-path="url(#registration)" fill="none" stroke="#6980ff" stroke-width="1">
  <path class="register" d="M621 305 731 0M630 328 747 0M637 351 763 0M790 352 902 45M807 352 920 44"/>
</g>
<path fill="{ICE}" d="M628 114 650 77C679 28 740 19 785 30c54 14 71 48 59 82-8 22-27 36-59 52-28 14-50 24-60 45l-4 9h-57l6-18c13-34 34-48 75-70 23-12 38-23 42-36 4-12-5-25-28-28-28-5-54 9-67 32l-9 16z" transform="translate(14 10)"/>
<path fill="{PAPER}" d="M628 114 650 77C679 28 740 19 785 30c54 14 71 48 59 82-8 22-27 36-59 52-28 14-50 24-60 45l-4 9h-57l6-18c13-34 34-48 75-70 23-12 38-23 42-36 4-12-5-25-28-28-28-5-54 9-67 32l-9 16z"/>
<path fill="{ICE}" d="M666 252h61l-19 50h-61z"/>
<path fill="{PAPER}" d="M660 244h60l-19 50h-60z"/>
<path fill="{INK}" d="M639 182h141l-3 5H637z"/>
{cut_letters("А ЧТО,", 54, 51, 1.18)}
{cut_letters("ЕСЛИ", 113, 170, 1.39)}
""", "А что, если?")


def relay_art(dark=False):
    base, pale, ink, sheet, line = (
        ("#201b32", "#c5a9fa", "#291d42", "#e7d7ff", "#715c92") if dark else
        ("#ece4f9", "#c2a8f4", "#262137", "#fbf7ff", "#a58ec7")
    )
    fold = "M485 0H621L486 192H350Z"
    route = "M231 115H432M510 73h71l31 31h29m-20-15 20 15-20 15"
    route_on_fold = (
        f'<path d="{route}" clip-path="url(#fold)" fill="none" stroke="{ink}" stroke-width="3"/>'
        if dark else ""
    )
    return svg(920, 192, f"""
<defs>
  <clipPath id="fold"><path d="{fold}"/></clipPath>
  <pattern id="stamp" width="6" height="6" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r=".84" fill="{line}"/>
  </pattern>
</defs>
<path fill="{base}" d="M0 0h920v192H0z"/>
<path fill="url(#stamp)" d="M0 133H276L235 192H0ZM807 0H920V60H764Z"/>
<path fill="{pale}" d="{fold}"/>
<path fill="{line}" d="M638 0H646L511 192H503Z"/>
<path d="{route}" fill="none" stroke="{pale if dark else ink}" stroke-width="3"/>
{route_on_fold}
<path fill="{pale}" d="M95 60h142v100H95zM652 41h168v113H652z"/>
<path fill="{ink}" d="M83 47h142v100H83zM640 29h168v113H640z"/>
<path fill="{sheet}" d="M87 65h134v78H87zM644 49h160v89H644z"/>
<path d="M97 56h5m5 0h5m5 0h5m550-17h74" stroke="{pale}" stroke-width="3"/>
<path fill="{pale}" d="M98 76h50v55H98zM656 62h72v63H656z"/>
<path fill="{ink}" d="M155 79h53v4h-53zm0 12h41v4h-41zm0 12h46v4h-46zm581-37h55v4h-55zm0 12h44v4h-44zm0 12h51v4h-51z"/>
<path fill="{ink}" d="M102 129 121 103l9 12 7-10 9 13v11zm559-7 25-32 12 14 12-17 14 18v17z"/>
<g fill="none" stroke="{pale}" stroke-width="1.5">
  <path d="M655 37v-2a3 3 0 0 1 6 0v2m-7 0h8v6h-8z"/>
</g>
<path d="M438 115h17l10-25h20l8-17h12" fill="none" stroke="{ink}" stroke-width="5"/>
<g fill="{ink}"><circle cx="438" cy="115" r="5"/><circle cx="505" cy="73" r="5"/></g>
""", "Публикация проекта через Relay")


def project_mark(kind):
    if kind == "taskflow":
        paths = '<path fill="#b9c8ff" d="M0 0h40v27H0z"/><path fill="#253be2" d="M6 5h7v16H6zm10 0h7v11h-7zm10 0h7v8h-7z"/>'
    elif kind == "coffee":
        paths = '<path fill="#e0caf8" d="M0 0h40v27H0z"/><path fill="#563678" d="M12 19c-4-3-3-7 1-11 5-4 11-4 15-1 4 3 3 8-2 12-5 4-10 4-14 0z"/><path d="M13 21c1-3 4-4 8-6 4-2 6-5 6-8" fill="none" stroke="#e0caf8" stroke-width="1.6"/>'
    else:
        raise ValueError(f"Unknown project: {kind}")
    return svg(40, 27, paths)


def main():
    assets = Path(__file__).resolve().parents[1] / "assets"
    assets.mkdir(exist_ok=True)
    graphics = {
        "banner.svg": slice_banner(),
        "relay-light.svg": relay_art(),
        "relay-dark.svg": relay_art(dark=True),
        "taskflow.svg": project_mark("taskflow"),
        "coffee.svg": project_mark("coffee"),
    }
    for name, artwork in graphics.items():
        (assets / name).write_text(artwork, encoding="utf-8")


if __name__ == "__main__":
    main()
