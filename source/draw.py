"""Draw the two theme variants of the profile signature with the Python standard library."""

from pathlib import Path


# Centerlines for the letters in the signature. These paths use a 60-unit cap height.
LETTERS = {
    "Г": (44, "M0 60V0H39"),
    "Е": (46, "M42 0H0V60H43M0 29H37"),
    "Р": (48, "M0 60V0H25C38 0 44 6 44 17S37 35 25 35H0"),
    "М": (62, "M0 60V0H2L29 37 56 0H58V60"),
    "А": (55, "M0 60 25 0H28L52 60M10 39H42"),
    "Н": (51, "M0 0V60M47 0V60M0 30H47"),
    "П": (51, "M0 60V0H47V60"),
    "Ы": (65, "M0 0V60H21C34 60 41 54 41 42S34 25 21 25H0M61 0V60"),
    "Ц": (55, "M0 0V60H47V0M47 60H53V72"),
    "К": (51, "M0 0V60M0 30H17M46 0 17 30 48 60"),
    " ": (27, ""),
}
THEMES = {
    "light": {
        "paper": "#f4f4f1", "ink": "#25282d", "rule": "#b2b9c9",
        "mark": "#33466d", "inset": "#e6e9ef",
    },
    "dark": {
        "paper": "#181d25", "ink": "#eeefea", "rule": "#53627c",
        "mark": "#ccd7ed", "inset": "#242d3d",
    },
}


def name_outline():
    paths = []
    position = 0
    for letter in "ГЕРМАН ПЫРЦАК":
        advance, path = LETTERS[letter]
        if path:
            paths.append(f'    <path d="{path}" transform="translate({position})"/>')
        position += advance + 10
    return "\n".join(paths)


def signature(theme):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="136" viewBox="0 0 920 136">
  <title>Герман Пырцак</title>
  <path fill="{theme["paper"]}" d="M0 0H920V136H0Z"/>
  <path fill="{theme["inset"]}" d="M745 0H920V136H745Z"/>
  <path fill="none" stroke="{theme["rule"]}" d="M745.5 0V136M0 135.5H920"/>
  <g transform="translate(30 42) scale(.83)" fill="none" stroke="{theme["ink"]}" stroke-width="7.5" stroke-linecap="square" stroke-linejoin="round">
{name_outline()}
  </g>
  <g transform="translate(782 34)" fill="{theme["mark"]}">
    <path d="M0 68V0H65V11H11V68Z"/>
    <path d="M26 68V26H100V68H89V37H37V68Z"/>
  </g>
</svg>
'''


def main():
    directory = Path(__file__).resolve().parents[1] / "assets"
    directory.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (directory / f"signature-{name}.svg").write_text(signature(theme), encoding="utf-8")


if __name__ == "__main__":
    main()
