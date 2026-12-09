"""ETH Tomorrow: Sharpest Price Call Wins - make.fun entry.

Writes one sharp ETH call for the next trading day (one sentence,
gate: 1-240 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt).

Call as of 2026-12-09 ~07:45 WIB: ETH ~$1,433 (24h range $1,406-$1,467,
down ~14% over 7 days, RSI 29). Direction: down. Catalyst: the FOMC
decision at 19:00 UTC today - a hawkish 2027 dot plot drains risk
appetite. Invalidation: a daily close above $1,467 (today's high)
kills the call.
"""

import os

TEXT = (
    "ETH slides toward $1,390 tomorrow as the FOMC's hawkish 2027 dot "
    "plot drains risk appetite; a daily close above $1,467 kills this call."
)

MAX_CHARS = 240

_FORBIDDEN = set(range(0x00, 0x20)) | {0x7F, 0x85, 0x2028, 0x2029}


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry text is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d gate" % (len(text), MAX_CHARS)
        )
    for ch in text:
        if ord(ch) in _FORBIDDEN:
            raise ValueError("entry text holds forbidden character U+%04X" % ord(ch))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no extra lines")
    if "$1,390" not in text or "$1,467" not in text or "FOMC" not in text:
        raise ValueError("call must name its direction level, catalyst and invalidation")
    if text.count("$") != 2:
        raise ValueError("invalidation must be one exact price, no range or second level")
    for vague in ("around", "about", "roughly", "range", "between"):
        if vague in text.lower():
            raise ValueError("call must not hedge with %r" % vague)
    return text


def main():
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_path = os.path.join(out_dir, "entry.txt") if out_dir else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
