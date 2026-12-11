# It Works On My Machine — One-Line Excuse

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/duyplus2022/works-on-my-machine-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/duyplus2022/works-on-my-machine-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

A Make.fun bounty entry: a single-line excuse for why production broke
even though it works on my machine. The program writes the excuse to
`entry.txt` in the output directory.

## How to run

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set the
`MAKEFUN_OUTPUT_DIR` environment variable to choose a different
output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Pure Python standard library, no dependencies.

## Output

Running the program creates `entry.txt` containing the one-line
excuse (188 characters, UTF-8, no trailing newline) with file
permissions `0o644`.

