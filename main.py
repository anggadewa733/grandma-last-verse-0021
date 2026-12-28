"""One line: the song kept on repeat the longest.

Mechanism: a real, specific song plus the exact lyric that triggers the
rewind. The stakes are a named relationship and a funeral; the second
twist is that rewinding literally keeps Grandma from reaching the last
verse, so the loop itself is the reason the song never left the
headphones. The line ends on a noun image, nothing after it explains
the feeling away.
"""

import os

LINE = (
    "'I Will Follow You Into the Dark' on repeat since Grandma's funeral: "
    "at 'someday you will die,' I rewind so she never reaches the last verse."
)


def main() -> None:
    assert 100 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    assert "on repeat" in LINE, "persona vocab: repeat"
    assert "rewind" in LINE, "persona vocab: rewind"
    assert "Grandma's funeral" in LINE, "stakes-max named relationship"
    assert LINE.endswith("the last verse."), "noun-image ending"
    output = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {output}")
    print(LINE)


if __name__ == "__main__":
    main()
