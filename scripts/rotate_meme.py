#!/usr/bin/env python3
"""Randomly rotate the meme/GIF in README.md without repeating the current one."""

from pathlib import Path
import re
import secrets

README_PATH = Path(__file__).resolve().parent.parent / "README.md"

MEMES = [
    ("https://media.giphy.com/media/vapBjVJDwKOvt8YQpg/giphy.gif", "This Is Tuff"),
    ("https://media.giphy.com/media/SLBr5yLzocSYw/giphy.gif", "Iron Man Hologram"),
    ("https://media.giphy.com/media/Bg0mdxmTVzjWZHtGat/giphy.gif", "Tony Stark"),
    ("https://media.giphy.com/media/13GIgrGdslD9oQ/giphy.gif", "Typing Fast"),
    ("https://media.giphy.com/media/iNKS9zdEOBgDXJo6L8/giphy.gif", "Builder Reaction"),
    ("https://media.giphy.com/media/l4rKv47lLAbJKTxnrf/giphy.gif", "Hold Up Let Him Cook"),
    ("https://media.giphy.com/media/NUj5zmWpai3WAYfvnW/giphy.gif", "Let Him Cook"),
    ("https://media.giphy.com/media/NTur7XlVDUdqM/giphy.gif", "This Is Fine"),
    ("https://media.giphy.com/media/SaX384PjtDl2U/giphy.gif", "Wolf of Wall Street"),
    ("https://media.giphy.com/media/3o6ZtokgzQv6ThHzj2/giphy.gif", "Over It"),
    ("https://media.giphy.com/media/g4sCZhKykg1z2/giphy.gif", "Iron Man"),
    ("./assets/memes/praying-hands.png", "Praying Hands"),
    ("./assets/memes/green-passing.jpg", "Green Passing"),
]

PATTERN = re.compile(
    r"(<!-- MEME:START -->)(.*?)(<!-- MEME:END -->)",
    re.DOTALL,
)


def main() -> None:
    content = README_PATH.read_text(encoding="utf-8")
    match = PATTERN.search(content)
    if not match:
        raise SystemExit("Could not find <!-- MEME:START --> ... <!-- MEME:END --> in README.md")

    current_block = match.group(2)
    candidates = [m for m in MEMES if m[0] not in current_block] or MEMES
    url, alt = secrets.choice(candidates)

    new_block = (
        f'\n<p align="center">\n'
        f'  <img src="{url}" alt="{alt}" width="420" />\n'
        f"</p>\n"
    )
    updated = PATTERN.sub(rf"\1{new_block}\3", content, count=1)
    README_PATH.write_text(updated, encoding="utf-8")
    print(f"Rotated meme to: {alt} ({url})")


if __name__ == "__main__":
    main()
