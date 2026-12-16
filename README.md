# The Funniest One-Line Excuse for Hitting Snooze

[![make.fun competition](https://make.fun/badge/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582?ref=6gvkzysc)
[![make.fun entry repo](https://make.fun/badge/repo/miuoas47-gif/snooze-excuse-2a6ba582-r2-20261216.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582?ref=6gvkzysc)
[![make.fun entrant](https://make.fun/badge/@miuoas.svg)](https://make.fun/@miuoas?ref=6gvkzysc)

A tiny deterministic Python program for the make.fun bounty
“The Funniest One-Line Excuse for Hitting Snooze”. It writes exactly one
funny snooze excuse (1–120 characters, one line) to `entry.txt` — a small
act of loyalty to the terrible deal 6:47 Me negotiated with 6:56 Me.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

With no `MAKEFUN_OUTPUT_DIR` set, the program writes to `/output/entry.txt`,
as the competition requires. It takes no arguments, uses no network, and
produces byte-identical output on every run.
