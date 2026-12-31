#!/usr/bin/env python3
"""Record a Kokoro narration and write phrase timings.

Usage:
  python voice.py script.txt voice.wav voice_timing.json

script.txt: one spoken line per paragraph/line.
Requires: kokoro-onnx, soundfile, numpy, and Kokoro model files.
Set KOKORO_MODEL and KOKORO_VOICES, or place them in ./models/.
"""
import json, os, re, sys
from pathlib import Path
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

ONES = [
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
    "sixteen", "seventeen", "eighteen", "nineteen",
]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
SCALES = [(10**12, "trillion"), (10**9, "billion"), (10**6, "million"), (1000, "thousand")]

def cardinal(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        tens, ones = divmod(n, 10)
        return TENS[tens] + ("-" + ONES[ones] if ones else "")
    if n < 1000:
        hundreds, rest = divmod(n, 100)
        return ONES[hundreds] + " hundred" + (" and " + cardinal(rest) if rest else "")
    for value, name in SCALES:
        if n >= value:
            count, rest = divmod(n, value)
            result = cardinal(count) + " " + name
            if rest:
                result += (" and " if rest < 100 else " ") + cardinal(rest)
            return result
    raise ValueError(n)

def ordinal(n):
    words = cardinal(n)
    m = re.search(r"[a-z]+$", words)
    last = m.group()
    irregular = {
        "one": "first", "two": "second", "three": "third", "five": "fifth",
        "eight": "eighth", "nine": "ninth", "twelve": "twelfth",
    }
    if last in irregular:
        last = irregular[last]
    elif last.endswith("y"):
        last = last[:-1] + "ieth"
    else:
        last += "th"
    return words[:m.start()] + last

def year_words(n):
    if n == 1000 or 2000 <= n <= 2009 or not 1000 <= n <= 9999:
        return cardinal(n)
    first, last = divmod(n, 100)
    if last == 0:
        return cardinal(first) + " hundred"
    if last < 10:
        return cardinal(first) + " oh " + cardinal(last)
    return cardinal(first) + " " + cardinal(last)

MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
NUM = r"(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?"

NUMBER_RE = re.compile(
    rf"(?<![\w$£€])(?<!\d[.,])(?:"
    rf"(?P<month>{MONTH})\s+(?P<day>\d{{1,2}})(?:st|nd|rd|th)?"
    rf"|(?P<day2>\d{{1,2}})(?:st|nd|rd|th)?(?P<of>\s+of)?\s+(?P<month2>{MONTH})"
    rf"|(?P<sign>[-−])?(?P<currency>[$£€])?(?P<num>{NUM})"
    rf"(?P<suffix>st|nd|rd|th|'s|’s|s|%)?"
    rf")(?!\w)"
)

QUANTITY_WORDS = set("""
people persons men women children soldiers troops workers inhabitants residents
citizens villagers prisoners slaves dollars pounds euros francs cents rupees
miles kilometers kilometres meters metres feet inches yards tons tonnes kilograms
kilos grams ounces gallons liters litres acres chests barrels crates ships boats
horses houses buildings books pages copies years months weeks days hours minutes
seconds pieces items blocks deaths casualties coins
hundred thousand million billion trillion
""".split())
YEAR_CONTEXT = re.compile(
    r"(?:\b(?:in|since|until|till|during|year|circa|AD|C\.?E\.?|before|after|by|from)"
    r"|\b(?:" + MONTH + r")(?:\s+\d{1,2}(?:st|nd|rd|th)?)?,?"
    r")\s*$", re.IGNORECASE
)

def digits(s):
    return " ".join(ONES[int(c)] for c in s)

def number_words(s):
    whole, dot, fraction = s.partition(".")
    plain = whole.replace(",", "")
    if len(plain) > 15 or (len(plain) > 1 and plain.startswith("0")):
        words = digits(plain)
    else:
        words = cardinal(int(plain))
    if dot:
        words += " point " + digits(fraction)
    return words

def plural(words):
    if words.endswith("y"):
        return words[:-1] + "ies"
    if words.endswith(("s", "x", "ch", "sh")):
        return words + "es"
    return words + "s"

CLOCK_RE = re.compile(
    r"(?<![\w$£€:.,/])(?P<hour>\d{1,2}):(?P<minute>[0-5]\d)(?::(?P<second>[0-5]\d))?"
    r"(?P<meridiem>\s*(?:[aApP]\.[mM]\.|(?:AM|PM|am|pm|Am|Pm)\b))?"
    r"(?!\w|:|[.,]\d)"
)
FRACTION_RE = re.compile(
    r"(?<![\w$£€/.,])(?P<sign>[-−])?"
    r"(?:(?P<whole>\d{1,15})\s+)?"
    r"(?P<numerator>\d{1,15})/(?P<denominator>\d{1,15})"
    r"(?![\w/]|[.,]\d)"
)
PRICE_RE = re.compile(
    r"(?<![\w$£€.,])(?P<sign>[-−])?(?P<currency>[$£€])"
    r"(?P<whole>\d{1,3}(?:,\d{3})+|\d+)\.(?P<cents>\d{1,2})(?!\w|[.,]\d)"
)
CURRENCIES = {
    "$": (("dollar", "dollars"), ("cent", "cents")),
    "£": (("pound", "pounds"), ("penny", "pence")),
    "€": (("euro", "euros"), ("cent", "cents")),
}

def signed(t, m, words):
    sign = m.group("sign") or ""
    before = t[:m.start()]
    if not sign:
        return words
    if re.search(r"\w$", before):
        return "-" + words
    return "minus " + words

def clock_words(m):
    hour = int(m.group("hour"))
    if hour > 24 or (hour == 24 and (m.group("minute") != "00" or m.group("second") not in (None, "00"))):
        return m.group(0)
    minute = int(m.group("minute"))
    second = int(m.group("second") or 0)
    meridiem = m.group("meridiem") or ""
    words = cardinal(hour)
    if minute:
        words += (" oh " if minute < 10 else " ") + cardinal(minute)
    elif not meridiem and not second:
        words += " o'clock"
    if second:
        words += " and " + cardinal(second) + (" second" if second == 1 else " seconds")
    if meridiem and not meridiem[0].isspace():
        words += " "
    return words + meridiem

def fraction_words(numerator, denominator):
    if denominator == 2:
        name = "half" if numerator == 1 else "halves"
    else:
        name = "quarter" if denominator == 4 else ordinal(denominator)
        if numerator != 1:
            name = plural(name)
    return cardinal(numerator) + " " + name

def spoken(t):
    def replace(m):
        if m.group("month"):
            day = int(m.group("day"))
            if 1 <= day <= 31:
                return m.group("month") + " " + ordinal(day)
            return m.group("month") + " " + cardinal(day)
        if m.group("month2"):
            day = int(m.group("day2"))
            if 1 <= day <= 31:
                prefix = "" if re.search(r"\bthe\s+$", t[:m.start()], re.IGNORECASE) else "the "
                return prefix + ordinal(day) + " of " + m.group("month2")
            return cardinal(day) + (m.group("of") or "") + " " + m.group("month2")

        sign = m.group("sign") or ""
        currency = m.group("currency") or ""
        num = m.group("num")
        suffix = m.group("suffix") or ""
        before, after = t[:m.start()], t[m.end():]

        # A sign between two numbers is a range separator, as in 1806-1833.
        is_range = bool(sign and re.search(r"\d$", before))

        integer = "." not in num and "," not in num
        value = int(num) if integer and len(num) <= 15 else None
        explicit_year = bool(YEAR_CONTEXT.search(before)) or bool(
            re.match(r"\s+(?:AD|BC|BCE|CE)\b", after)
        ) or bool(re.search(r"\b(?:in|since|until|from|year)\s+\d{4}\s*[-–—]\s*$", before, re.I))
        next_word = re.match(r"\s+([A-Za-z]+)", after)
        quantity = bool(next_word and next_word.group(1).lower() in QUANTITY_WORDS)
        is_year = (
            value is not None and len(num) == 4 and not currency
            and 1000 <= value <= 2099
            and (explicit_year or not quantity)
        )

        words = year_words(value) if is_year and suffix in ("", "s", "'s", "’s") else number_words(num)
        unit = ""
        if suffix in ("st", "nd", "rd", "th"):
            if value is not None:
                words = ordinal(value)
        elif suffix in ("s", "'s", "’s"):
            words = plural(words)
        elif suffix == "%":
            unit = " percent"

        if currency:
            singular, many = {"$": ("dollar", "dollars"), "£": ("pound", "pounds"), "€": ("euro", "euros")}[currency]
            unit = " " + (singular if num == "1" else many)
        prefix = ""
        if sign:
            prefix = "-" if is_range or re.search(r"\w$", before) else "minus "
        return prefix + words + unit

    # Put currency units after scale words: "$2 million" -> "two million dollars".
    t = re.sub(
        r"(?<!\w)([$£€])(" + NUM + r")\s+(hundred|thousand|million|billion|trillion)\b",
        lambda m: m.group(2) + " " + m.group(3) + " " + {"$": "dollars", "£": "pounds", "€": "euros"}[m.group(1)],
        t, flags=re.I,
    )

    def price(m):
        major, minor = CURRENCIES[m.group("currency")]
        whole = m.group("whole")
        cents = int(m.group("cents").ljust(2, "0"))
        whole_value = int(whole.replace(",", ""))
        parts = []
        if whole_value or not cents:
            parts.append(number_words(whole) + " " + major[0 if whole_value == 1 else 1])
        if cents:
            parts.append(cardinal(cents) + " " + minor[0 if cents == 1 else 1])
        return signed(t, m, " and ".join(parts))

    def fraction(m):
        denominator = int(m.group("denominator"))
        if denominator == 0:
            return m.group(0)
        words = fraction_words(int(m.group("numerator")), denominator)
        if m.group("whole") is not None:
            words = number_words(m.group("whole")) + " and " + words
        return signed(t, m, words)

    t = PRICE_RE.sub(price, t)
    t = CLOCK_RE.sub(clock_words, t)
    t = FRACTION_RE.sub(fraction, t)
    return NUMBER_RE.sub(replace, t)

def trim(a, sr):
    hop = int(sr * 0.01)
    n = len(a) // hop
    rms = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2) + 1e-12) for i in range(n)])
    db = 20 * np.log10(rms)
    thr = max(-48, float(db.max()) - 38)
    idx = np.where(db > thr)[0]
    st = max(0, int((idx[0] * 0.01 - 0.03) * sr))
    en = min(len(a), int(((idx[-1] + 1) * 0.01 + 0.06) * sr))
    return a[st:en]

def main():
    script, out_wav, out_json = sys.argv[1:4]
    model = os.environ.get("KOKORO_MODEL", "models/kokoro-v1.0.onnx")
    voices = os.environ.get("KOKORO_VOICES", "models/voices-v1.0.bin")
    voice = os.environ.get("KOKORO_VOICE", "am_michael")
    speed = float(os.environ.get("KOKORO_SPEED", "0.95"))
    k = Kokoro(model, voices)
    lines = [l.strip() for l in Path(script).read_text().splitlines() if l.strip()]
    parts, timing = [], []
    sr = 24000
    t = 0.0
    parts.append(np.zeros(int(0.4 * sr)))
    t += 0.4
    for i, line in enumerate(lines):
        a, sr = k.create(spoken(line), voice=voice, speed=speed, lang="en-us")
        a = trim(np.asarray(a, dtype=np.float32), sr)
        start = t
        parts.append(a)
        t += len(a) / sr
        timing.append(dict(i=i, text=line, start=round(start, 3), end=round(t, 3)))
        gap = 0.45 if i < len(lines) - 1 else 1.2
        parts.append(np.zeros(int(gap * sr)))
        t += gap
    sf.write(out_wav, np.concatenate(parts), sr)
    json.dump(dict(sr=sr, duration=len(np.concatenate(parts)) / sr, lines=timing), open(out_json, "w"), indent=1)
    print(round(t, 2))

if __name__ == "__main__":
    main()
