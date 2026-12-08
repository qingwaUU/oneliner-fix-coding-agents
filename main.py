"""One Sentence That Fixes Coding Agents entry.

Writes exactly one line, a system prompt instruction for AI coding
agents, to /output/entry.txt (set MAKEFUN_OUTPUT_DIR to override
locally). The line targets a real failure mode: hallucinated APIs
and the broken verification loop. It tells the agent to check every
function name and signature against the real code before using it,
to run the tests after its final edit, and to report what it could
not verify before saying done. The line is 183 characters long.
"""

import os

ENTRY = (
    "Never invent an API: check every function name and signature "
    "against the real code first, run the tests after your final "
    "edit, and report what you could not verify before saying done."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
    if ENTRY.strip() == "" or "\n" in ENTRY:
        raise ValueError("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
