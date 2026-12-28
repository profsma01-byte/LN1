#!/usr/bin/env python3
"""Redistribute MCQ correct-answer positions across a chapter source.

Reads the existing answer key (**MCQ:** 1-X, 2-Y, ...), shuffles each
question's four options deterministically, rewrites the question lines and
the key line. Option texts and the identity of the correct answer are
preserved exactly; only positions change. Usage: shuffle_mcq_options.py FILE...
"""
import random, re, sys
from collections import Counter


def process(path, seed_base):
    lines = open(path, encoding="utf-8").read().splitlines()
    text = "\n".join(lines)
    m = re.search(r"\*\*MCQ:\*\*\s*([0-9]+-[A-D](?:\s*,\s*[0-9]+-[A-D])*)", text)
    if not m:
        print(f"SKIP (no key): {path}"); return
    key = {int(n): L for n, L in re.findall(r"(\d+)-([A-D])", m.group(1))}
    start = next(i for i, l in enumerate(lines) if "Multiple-choice questions" in l)
    end = next(i for i, l in enumerate(lines) if "Short-answer questions" in l)
    new_key = {}
    for i in range(start, end):
        line = lines[i]
        qm = re.match(r"^(\d+)\.\s+", line)
        if not qm or " A. " not in line:
            continue
        n = int(qm.group(1))
        idx = {L: line.index(f" {L}. ") for L in "ABCD"}
        stem = line[: idx["A"]].strip()
        opts = []
        starts = [idx[L] + 4 for L in "ABCD"]  # skip " X. " separator (4 chars)
        ends = [idx[L] for L in "BCD"] + [len(line)]  # segment ends at next separator's leading space
        for k in range(4):
            opts.append(line[starts[k]: ends[k]].strip())
        if n not in key or len(opts) != 4 or len(set(opts)) != 4:
            print(f"  WARN q{n} in {path}: key={key.get(n)} opts={opts}")
            continue
        correct_text = opts["ABCD".index(key[n])]
        rng = random.Random(seed_base * 1000 + n)
        rng.shuffle(opts)
        new_key[n] = "ABCD"[opts.index(correct_text)]
        lines[i] = stem + "  " + "  ".join(f"{L}. {o}" for L, o in zip("ABCD", opts))
    if len(new_key) != len(key):
        print(f"ABORT {path}: processed {len(new_key)} of {len(key)} questions")
        return
    key_str = ", ".join(f"{n}-{new_key[n]}" for n in sorted(new_key))
    text2 = "\n".join(lines)
    text2 = re.sub(r"\*\*MCQ:\*\*\s*[0-9]+-[A-D](?:\s*,\s*[0-9]+-[A-D])*\.",
                   f"**MCQ:** {key_str}.", text2, count=1)
    open(path, "w", encoding="utf-8").write(text2 + "\n")
    print(f"{path}: key distribution {dict(Counter(new_key.values()))} -> {key_str}")


if __name__ == "__main__":
    for j, p in enumerate(sys.argv[1:]):
        process(p, j + 1)
