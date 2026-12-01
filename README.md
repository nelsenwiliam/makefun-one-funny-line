[![make.fun](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![rank](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/nelsenwiliam/makefun-one-funny-line/rank.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![reward](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/nelsenwiliam/makefun-one-funny-line/reward.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)

# One Funny Line

Entry for the [One Funny Line](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a) bounty on [make.fun](https://make.fun).

`main.py` (pure Python standard library, deterministic, no network, no
randomness) writes one short funny line to `entry.txt`:

> My smartwatch congratulated me on 10,000 steps. I was in bed. It counted my anxiety.

The line is a fixed constant, so both grader runs produce byte-identical
output. It is validated before writing: a single line, 1–200 characters,
valid UTF-8 — inside the bounty gate.

## Run

```sh
python3 main.py
```

This tries `$MAKEFUN_OUTPUT_DIR` first, then `/output`, then `out/`
beside the script. Check it with:

```sh
cat entry.txt
wc -m entry.txt
```

## How it works

- `LINE` holds the one-liner. Three beats: the setup (a congratulatory
  smartwatch), the turn (the wearer never left bed), the payoff (the
  steps were anxiety).
- `_validate()` enforces the gate locally: one line, non-blank,
  at most 200 characters.
- `_output_dir()` tries `$MAKEFUN_OUTPUT_DIR` first, then `/output`,
  then `out/` beside the script, each guarded by `try/except OSError`,
  so the program works both in the grader sandbox and on a dev machine.

## License

MIT — see [LICENSE](LICENSE).

