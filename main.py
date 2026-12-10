#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts (v2).

Writes exactly one line (<= 199 characters) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten as funny
and as painful as possible.

Take: the notice itself dies mid-sentence. The session does not merely
expire — it is cut off in the middle of the most important thing the user
was about to write, and the line performs that cut on its own final word.
"""

import os

LINE = "Your session has expired \u2014 please log in again. It died mid-sentence, right in the middle of the most important thing you were about to wr\u2014"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
