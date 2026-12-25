"""Wrap It, Let It Sweat — one-line classic fast-food cheeseburger recipe.

Writes a single line (max 160 characters) to /output/entry.txt.
The trick is not a fancy ingredient: it is the wrap. A steamed bun,
American cheese and ketchup-mustard need sixty seconds sealed together
so the heat melds everything into that drive-thru bite.
"""
import os

LINE = (
    "Smash two 40g patties lacy 90 sec, salt after crust; American cheese, "
    "two pickles, rehydrated onion, ketchup-mustard, steamed bun"
    "—wrap 60 sec, let it sweat."
)


def main() -> None:
    # Gate: one line, 1-160 characters, UTF-8 text at /output/entry.txt.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
