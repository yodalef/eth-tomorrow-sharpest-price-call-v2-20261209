"""ETH tomorrow price call.

A one-to-two sentence entry for the make.fun competition
"ETH Tomorrow: Sharpest Price Call Wins". The script keeps the call
text, checks it against the 240-character gate, and writes it to
entry.txt inside the output directory.
"""

import os

CALL_TEXT = (
    "ETH reclaims $1,520 tomorrow as the Fed rate cut pulls buyers back "
    "in after $1,400 held twice this week. The call is dead if ETH closes "
    "below $1,400."
)

CHAR_LIMIT = 240

# A call earns its place only if a single price can prove it wrong.


def write_call():
    call = CALL_TEXT.strip()
    if not call:
        raise ValueError("call text is empty")
    if len(call) > CHAR_LIMIT:
        raise ValueError(
            f"call is {len(call)} characters, over the {CHAR_LIMIT} limit"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(call + "\n")
    print(f"Wrote {len(call)} characters to {entry_path}")


if __name__ == "__main__":
    write_call()
