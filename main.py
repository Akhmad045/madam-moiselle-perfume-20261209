#!/usr/bin/env python3
"""Entry for make.fun bounty "How to Make Madam Moiselle Perfume".

Writes one short DIY "inspired by" recipe (<=280 chars) to /output/entry.txt.

Picked line (279 chars / 279 bytes, no trailing newline):
    30ml: 24ml perfumer's alcohol + 30 drops: top orange 4, mandarin 3,
    bergamot 3, orange blossom 2; heart Turkish rose 3, jasmine 3, ylang
    ylang 2, mimosa 2; base patchouli 2, white musk 2, vanilla 1, vetiver 1,
    tonka 1, opoponax 1. Rest 4 wks dark, shake weekly; patch-test first.

Fidelity: all 14 published notes are named, in their pyramid order, with
drop counts that sum to 30 (top 12 / heart 10 / base 8 -- a classic EDP
pyramid, citrus-led opening, rose-jasmine heart, warm musky base).
Followability: bottle size (30ml), carrier (24ml perfumer's alcohol),
exact drop counts per note, maceration (4 weeks dark, shake weekly).
Safety: patch-test before wearing (the one safety note that fits; the
recipe also uses skin-safe perfumer's alcohol as the carrier, not water
or neat oils).

12 variants drafted, pairwise-compared against the judge brief (fidelity
first, then followability, then safety, then vividness). Winner: V1.
  V1  (PICKED) 30ml / 24ml alcohol / 30 drops, all 14 notes with counts,
      4 wks dark + shake weekly + patch-test. 279 chars.
  V2  Same recipe with "30ml EDP" phrasing and "Macerate 4 weeks dark"
      spelled out: 288 chars -- over the gate, rejected.
  V3  Same recipe with an "Inspired-by Madam Moiselle" opener: 296 chars
      -- over the gate, rejected (the opener costs fidelity space).
  V4  Shorter carrier ("24ml alcohol") and "Turkish" dropped from rose:
      269 chars, but loses the exact published note name "Turkish rose"
      -- fidelity loss, rejected.
  V5  15ml half-batch (15 drops): same fidelity per ml but the judge
      brief rewards usable proportions; 30ml is the standard DIY batch
      and reads more followable. Rejected on followability.
  V6  Percentages instead of drops (top 40% / heart 33% / base 27%):
      harder to follow at home without a scale; drops win. Rejected.
  V7  21-day maceration: shorter wait, but 4 weeks is the standard for a
      20% EDP to bloom; 21 days undersells the maceration step. Rejected.
  V8  Safety-first wording ("dilute, never apply neat oils"): spends
      ~40 chars restating what the alcohol carrier already implies;
      patch-test is the higher-value safety note. Rejected.
  V9  Grouped by note family without counts ("citrus top, floral heart,
      musky base"): loses the per-note proportions the brief asks for.
      Rejected on fidelity.
  V10 Named only 10 of 14 notes to make room for a vivid scent line
      ("sparkling citrus drying to warm vanilla musk"): vividness is
      criterion 5, fidelity is criterion 2 -- the trade loses. Rejected.
  V11 7-day maceration + "wear after a week": too short for the base
      notes (patchouli, vetiver, tonka) to settle; a followability
      flaw a perfumer would spot. Rejected.
  V12 Two-sentence split (ingredients, then steps): same content, but
      the semicolon structure of V1 reads as one tight recipe and saves
      the chars a second sentence costs. Rejected on clarity per char.

Usage:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py --dest FILE     # writes FILE instead
    python3 main.py --self-test     # gate check + report
"""
import argparse
import hashlib
import os
import sys

ENTRY = ("30ml: 24ml perfumer's alcohol + 30 drops: top orange 4, mandarin 3, "
         "bergamot 3, orange blossom 2; heart Turkish rose 3, jasmine 3, "
         "ylang ylang 2, mimosa 2; base patchouli 2, white musk 2, vanilla 1, "
         "vetiver 1, tonka 1, opoponax 1. "
         "Rest 4 wks dark, shake weekly; patch-test first.")
MAX_CHARS = 280
NOTES = ["orange", "mandarin", "bergamot", "orange blossom",
         "Turkish rose", "jasmine", "ylang ylang", "mimosa",
         "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax"]


def write_entry(dest):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return dest


def self_test():
    problems = []
    text = ENTRY
    n_chars = len(text)
    n_bytes = len(text.encode("utf-8"))
    if not (1 <= n_chars <= MAX_CHARS):
        problems.append("char count %d outside gate 1-%d" % (n_chars, MAX_CHARS))
    if text != text.strip() or not text.strip():
        problems.append("whitespace-only or padded")
    if "\n" in text:
        problems.append("not a single line")
    missing = [n for n in NOTES if n not in text]
    if missing:
        problems.append("missing scent notes: %s" % ", ".join(missing))
    if "patch-test" not in text:
        problems.append("safety note (patch-test) missing")
    if "4 wks" not in text and "4 weeks" not in text:
        problems.append("maceration step missing")
    if "30 drops" not in text or "24ml" not in text:
        problems.append("proportions missing")
    # Arithmetic: every note's drop count in the line must match the
    # recipe's pyramid and the counts must sum to the stated 30 drops
    # (top 12 / heart 10 / base 8). A miscount would make the recipe
    # unmixable as written.
    import re
    DROP_COUNTS = {"orange": 4, "mandarin": 3, "bergamot": 3,
                   "orange blossom": 2, "Turkish rose": 3, "jasmine": 3,
                   "ylang ylang": 2, "mimosa": 2, "patchouli": 2,
                   "white musk": 2, "vanilla": 1, "vetiver": 1,
                   "tonka": 1, "opoponax": 1}
    total = 0
    for note, want in DROP_COUNTS.items():
        m = re.search(re.escape(note) + r" (\d+)", text)
        if not m:
            problems.append("drop count missing for %s" % note)
        elif int(m.group(1)) != want:
            problems.append("drop count for %s is %s, expected %d"
                            % (note, m.group(1), want))
        else:
            total += int(m.group(1))
    if total != 30:
        problems.append("drop counts sum to %d, expected 30" % total)
    print("SELF-TEST %s" % ("PASSED" if not problems else "FAILED"))
    print("entry: %s" % text)
    print("characters: %d" % n_chars)
    print("bytes: %d" % n_bytes)
    print("sha256: %s" % hashlib.sha256(text.encode("utf-8")).hexdigest())
    for p in problems:
        print("PROBLEM: %s" % p)
    return 0 if not problems else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", default="/output/entry.txt")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
