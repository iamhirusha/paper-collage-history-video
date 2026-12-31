#!/usr/bin/env python3
"""Split narrated lines into short, timed captions.

Usage:
  python make_captions.py voice_timing.json captions.json

Phrase times are proportional to the number of letters in the spoken form of each
phrase, so "1773" (read "seventeen seventy-three") gets the time it takes to say.
The displayed caption text stays as written.
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from numbers_spoken import spoken  # noqa: E402

STOP = set("""
a an the and or but nor so yet for of to in on at by from with into onto over
under after before during through between about as than then that this these
those there here it its it's they them their he him his she her we us our you
your i me my is are was were be been being am has have had do does did can could
will would shall should may might must not no if when while where who what which
how why all some any each every more most very just also only up down out off
again too now one other another such because until since across around
""".split())
WEAK_END = set("""
a an the and or but of to in on at by from with into onto as than that this
these those their his her its our your my is are was were be been has have
across through between about before after during over under
""".split())

def clean(w):
    return w.strip("\"'“”‘’.,!?;:()[]—*").replace("’", "'").lower()

def split_line(text):
    words = text.split()
    n = len(words)
    if n <= 7:
        return [words] if words else []
    # Dynamic programming: balanced phrases of 3–7 words, preferring punctuation.
    best = [float("inf")] * (n + 1)
    prev = [0] * (n + 1)
    best[0] = 0
    for end in range(3, n + 1):
        for size in range(3, 8):
            start = end - size
            if start < 0 or best[start] == float("inf"):
                continue
            cost = best[start] + 1 + 0.35 * abs(size - 5)
            if end < n:
                before = " ".join(words[:end])
                if before.count("*") % 2:
                    cost += 20  # keep an existing highlighted phrase together
                tail = words[end - 1].rstrip("\"'”’)*]")
                if re.search(r"[.!?;:]$", tail):
                    cost -= 4
                elif re.search(r"[,—–]$", tail):
                    cost -= 3
                elif clean(words[end - 1]) in WEAK_END:
                    cost += 3
                elif clean(words[end]) in {"and", "but", "or", "when", "while", "because", "until", "where"}:
                    cost -= 1
            if cost < best[end]:
                best[end] = cost
                prev[end] = start
    chunks = []
    end = n
    while end > 0:
        start = prev[end]
        chunks.append(words[start:end])
        end = start
    return chunks[::-1]

def highlight(words):
    words = list(words)
    if any("*" in w for w in words):
        return " ".join(words)
    candidates = []
    for i, w in enumerate(words):
        core = w.strip("\"'“”‘’.,!?;:()[]")
        key = core.replace("’", "'").lower()
        if re.fullmatch(r"\d[\d,]*(?:st|nd|rd|th)?", key):
            score = 110 if re.fullmatch(r"\d{4}", key) else 100
        elif key in STOP or len(re.sub(r"\W", "", key)) < 3:
            continue
        else:
            score = len(key) + (4 if i > 0 and core[0].isupper() else 0)
        candidates.append((score, -i))
    if candidates:
        i = -max(candidates)[1]
        words[i] = "*" + words[i] + "*"
    return " ".join(words)

def make_captions(timing):
    lines = timing["lines"] if isinstance(timing, dict) else timing
    captions = []
    for line in lines:
        chunks = split_line(line["text"])
        weights = [sum(ch.isalpha() for ch in spoken(" ".join(c).replace("*", ""))) for c in chunks]
        if chunks and not sum(weights):
            weights = [len(c) for c in chunks]
        total = sum(weights)
        if not total:
            continue
        start, end = float(line["start"]), float(line["end"])
        if end < start:
            raise ValueError(f"Line ends before it starts: {line['text']}")
        used = 0
        for chunk, weight in zip(chunks, weights):
            a = start + (end - start) * used / total
            used += weight
            b = start + (end - start) * (used / total)
            captions.append({"text": highlight(chunk), "start": round(a, 3), "end": round(b, 3)})
    return captions

def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__.strip())
    timing = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    captions = make_captions(timing)
    Path(sys.argv[2]).write_text(json.dumps(captions, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(captions)} captions -> {sys.argv[2]}")

if __name__ == "__main__":
    main()
