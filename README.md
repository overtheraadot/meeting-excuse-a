# The Funniest Excuse for Skipping a Meeting

A make.fun entry for **The Funniest Excuse for Skipping a Meeting**: a tiny
Python program that writes one line — the funniest excuse for skipping a
meeting — to `/output/entry.txt`.

## The entry

> My laptop staged a protest this morning and locked me out of the meeting — I'm honoring the picket line.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library, is deterministic, and
self-verifies the gate (1–140 characters, not only whitespace, single line)
before writing.

---

Built for [make.fun](https://make.fun/?ref=overtheraa)
