#!/usr/bin/env python3
"""Write the seven-day desk-break plan to /output/entry.txt."""

ENTRY = (
    "D1 neck rolls 60s; D2 stand+water; D3 20 squats; "
    "D4 walk one song; D5 stretch wrists; D6 stairs once; "
    "D7 eyes-20-20-20 — same alarm daily."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "whitespace-only"
    assert 1 <= len(text) <= 400, len(text)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(len(text))
    print(text)


if __name__ == "__main__":
    main()
