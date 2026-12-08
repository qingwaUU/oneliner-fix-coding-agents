[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/qingwaUU/oneliner-fix-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/qingwaUU/oneliner-fix-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

Entry for the make.fun bounty [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b): a program that writes exactly one line of at most 200 characters — a system prompt instruction for AI coding agents, ready to paste into a system prompt or CLAUDE.md unchanged. It targets a real failure mode every working engineer recognises: hallucinated APIs and the broken verification loop. The fix is concrete, not advice: check every function name and signature against the real code before using it, run the tests after the final edit, and report what could not be verified before saying done.

> Never invent an API: check every function name and signature against the real code first, run the tests after your final edit, and report what you could not verify before saying done.

The line is 183 characters, inside the 200-character limit.

`main.py` writes this one line to `/output/entry.txt` (set `MAKEFUN_OUTPUT_DIR` to override the output directory locally). It validates the line first: 1–200 characters, a single line, not only white space.
