# My alarm warned my boss first — one excuse, three snoozes, one screenshot Priya opened

[![make.fun · u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/rengorengoku-a11y/makefun-slept-through-alarm/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/rengorengoku-a11y/makefun-slept-through-alarm/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

A single-line entry for **Funniest Excuse for Sleeping Through Your Alarm**.

> I named my 7am alarm 'do not trust me', so the screenshot boss Priya opened at standup showed me snoozing it at 7:01, 7:10 and 7:19.

## How it works

`main.py` writes that one line to `entry.txt` inside the output directory:
`$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`. It creates the directory
if needed and writes UTF-8 with no extra dependencies.

Run it:

```bash
python3 main.py
# or, for a local check:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Program is `main.py` (or `main.ts`) | `main.py` at the repo root, runnable with `python3 main.py` |
| Writes one text to `/output/entry.txt` | `main()` writes `ENTRY` to `entry.txt` in the output dir, default `/output` |
| `MAKEFUN_OUTPUT_DIR` env override | `os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")` in `main()` |
| UTF-8 | `write_text(..., encoding="utf-8")` |
| 1 to 140 characters | The line is 132 characters; `main()` also guards the 1–140 / non-whitespace gate before writing |
| Not only whitespace | The line is a full sentence about the alarm, the screenshot, and Priya |
| One short line / funniest excuse | One sentence: a self-incriminating alarm name, then the screenshot evidence with three exact snooze times |

## Design notes

One mechanism, one scene: the narrator warned themselves in the alarm's own
name, and the final clause is the evidence object — the screenshot boss Priya
opened at standup — showing the three snoozes. The narrator is the problem;
no external spectacle, no advice.

## License

MIT — see `LICENSE`.
