import os

LETTER = """Dear future me,

It's 2:14 a.m. and I just sold everything. The chart was red, my hands were shaking, and I clicked sell before I could think. Three days later the price was back up, and the $340 I lost was never the market's fault. It was mine, for deciding at 2 a.m.

So here is the rule: never sell after midnight. Sleep first. Decide in daylight.

Love, past you"""


def main():
    # Gate kompetisi: entry.txt harus UTF-8, 1-500 karakter, bukan hanya spasi.
    text = LETTER.strip()
    assert 1 <= len(text) <= 500, f"letter length {len(text)} outside 1-500"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
