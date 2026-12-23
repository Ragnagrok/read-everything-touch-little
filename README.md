# Read everything, touch little

The evidence of the article *Leer todo, tocar poco* ([español](https://blog.ragnagrok.com/es/2026-12-23-leer-todo-tocar-poco),
[English](https://blog.ragnagrok.com/en/2026-12-23-leer-todo-tocar-poco)), on whether hiding information is still worth it when an agent writes the code.

`./check.sh` checks all of it, in a few seconds. It needs Python 3, Node and Go.

- [`reading/`](reading): what twelve agents read of a program in packages before they changed it, and what they changed. **No agent was run for this.** The sessions are the
  twelve of [strict-go-experiments](https://github.com/Ragnagrok/strict-go-experiments/blob/main/experiment/changes/calibration/RESULTS.md) (Haiku 5.5, plain Go, 2026-12-22), run
  for another question. `sessions.csv` was taken from their transcripts, which are not here, with `measure.py`; `exports.txt` comes from their diffs, which are public, with `exports.py`. So does
  `depends.txt`, which package imports which before and after each change, with `depends.py`.
- [`wall/`](wall): the same line of JavaScript against a field with an underscore, which it breaks, and against one with `#`, which it cannot name.
- [`representation/`](representation): a package that keeps its stock in a list or in a map (`-tags table`), and one `main.go` for both.

## What it does not say

The twelve sessions had the same program, with the same walls. There is no version of it without them, so nothing here says that the walls were the cause of anything. It is one
program, of 3000 lines, and one model. Lines of less than 12 characters or that are in two places are not counted, so what was read is an estimate.
