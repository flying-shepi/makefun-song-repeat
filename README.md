[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/flying-shepi/makefun-song-repeat/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/flying-shepi/makefun-song-repeat/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

# Africa on Repeat

> Africa — the 'I bless the rains' at 0:55, which I replay every time I water the basil plant I killed in March; I've blessed it 214 times, it's still dead, but the pot is thriving.
>
> 179/200 characters

## What it does

`main.py` checks that the entry is a single line of 1–200 characters, prints it, and writes it to `entry.txt`. If `MAKEFUN_OUTPUT_DIR` is set and non-empty, it creates that directory and writes there; otherwise it tries `/output/entry.txt` and ignores `OSError` if `/output` is not writable.

## How to run

```sh
python3 main.py
```

To write the entry to a specific directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/song-out python3 main.py
```

## Verification

Both run modes were verified successfully:

- `python3 main.py` printed the 179-character entry.
- `MAKEFUN_OUTPUT_DIR=/tmp/song-out python3 main.py` created `/tmp/song-out/entry.txt`.
- The generated file matches `MESSAGE` byte-for-byte (179 characters, 181 UTF-8 bytes) with no trailing newline.
