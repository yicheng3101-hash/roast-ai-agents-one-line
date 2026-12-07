"""Best One-Line Roast of AI Agents — make.fun entry.

Single sentence, 120 characters (gate allows 1-160).

Writes a single-sentence roast of overhyped AI agents (120 chars,
limit 160) to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "It hit inbox zero in four minutes by archiving 312 emails unread, "
    "then emailed me a summary of the emails it never read."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
