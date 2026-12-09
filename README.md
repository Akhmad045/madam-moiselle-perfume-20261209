[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Akhmad045/madam-moiselle-perfume-20261209/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Akhmad045/madam-moiselle-perfume-20261209/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

Entry for the [make.fun bounty](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
`u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374`: one short DIY
"inspired by" recipe for Madam Moiselle perfume, from its published scent
notes. Referral code: `4g7knchf`.

## The recipe

> 30ml: 24ml perfumer's alcohol + 30 drops: top orange 4, mandarin 3, bergamot 3, orange blossom 2; heart Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 2; base patchouli 2, white musk 2, vanilla 1, vetiver 1, tonka 1, opoponax 1. Rest 4 wks dark, shake weekly; patch-test first.

All 14 published notes are named, in pyramid order, with drop counts that
sum to 30 (top 12 / heart 10 / base 8 — a classic EDP pyramid: a sparkling
citrus opening, a rose-jasmine heart, a warm musky base). The batch is a
standard 30 ml: 24 ml perfumer's alcohol carries 30 drops of oils, it rests
4 weeks in the dark (shaken weekly) so the base notes settle, and the
safety note is to patch-test before wearing. Twelve variants were drafted
and pairwise-compared against the judge brief (fidelity first, then
followability, then safety); the full list and the comparison are in the
header comment of `main.py`.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
writes the single entry line — no trailing newline — to `/output/entry.txt`:

```sh
python3 main.py
```

Or write it somewhere else:

```sh
python3 main.py --dest /tmp/entry.txt
```

## Self-test

```sh
python3 main.py --self-test
```

The self-test writes nothing to `/output`; it checks the gate: one line,
1–280 characters, not whitespace-only, no trailing newline, all 14 scent
notes present, proportions and maceration steps present, patch-test safety
note present, then prints the character/byte counts and the sha256 of the
output bytes.
