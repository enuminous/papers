#!/usr/bin/env python3
"""VOYNICH-001 corpus integrity and descriptive baseline.

Downloads the public Zandbergen-Landini ZL3b-n IVTFF transliteration.
This script does not decode or translate the manuscript. It preserves folio
and line boundaries and emits a deterministic descriptive report.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import re
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

SOURCE = "https://www.voynich.nu/data/ZL3b-n.txt"
LINE_RE = re.compile(r"^<(?P<loc>f\d+[rv]\d?\.\d+,(?:@P|\+P|=P)[^>]*)>\s+(?P<body>.*)$")
FOLIO_RE = re.compile(r"^(f\d+[rv](?:\d+)?)")
WORD_RE = re.compile(r"[a-z]+", re.IGNORECASE)


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "VOYNICH-001-research/0.1"})
    with urllib.request.urlopen(req, timeout=60) as response:
        return response.read()


def parse(text: str):
    rows = []
    current_folio = None
    for raw in text.splitlines():
        m = LINE_RE.match(raw.strip())
        if not m:
            continue
        loc, body = m.group("loc"), m.group("body")
        fm = FOLIO_RE.match(loc)
        if fm:
            current_folio = fm.group(1)
        # Drop inline editorial annotations, uncertain readings and markup
        # conservatively by retaining only alphabetic EVA-like runs.
        # Keep punctuation as token separators; report is descriptive only.
        cleaned = re.sub(r"<[^>]*>|\{[^}]*\}|\[[^]]*\]|@[0-9]+;?", " ", body)
        words = [w.lower() for w in WORD_RE.findall(cleaned)]
        if words:
            rows.append({"locus": loc, "folio": current_folio, "words": words})
    return rows


def entropy(counts):
    total = sum(counts.values())
    if not total:
        return 0.0
    return -sum((n / total) * math.log2(n / total) for n in counts.values())


def mutual_information(xs, ys):
    joint = Counter(zip(xs, ys))
    cx, cy = Counter(xs), Counter(ys)
    n = len(xs)
    if not n:
        return 0.0
    return sum((v / n) * math.log2((v * n) / (cx[x] * cy[y]))
               for (x, y), v in joint.items())


def analyse(rows):
    all_words = [w for row in rows for w in row["words"]]
    token_counts = Counter(all_words)
    char_counts = Counter("".join(all_words))
    lengths = Counter(map(len, all_words))
    within = Counter()
    starts, ends = [], []
    boundary_pairs = []
    folio_counts = Counter()
    for row in rows:
        words = row["words"]
        folio_counts[row["folio"]] += len(words)
        for w in words:
            within.update(zip(w, w[1:]))
        if words:
            starts.append(words[0][0])
            ends.append(words[-1][-1])
            boundary_pairs.extend((a[-1], b[0]) for a, b in zip(words, words[1:]))
    bx = [x for x, _ in boundary_pairs]
    by = [y for _, y in boundary_pairs]
    return {
        "folios": len(folio_counts),
        "lines": len(rows),
        "tokens": len(all_words),
        "types": len(token_counts),
        "type_token_ratio": round(len(token_counts) / len(all_words), 6) if all_words else 0,
        "character_entropy_bits": round(entropy(char_counts), 6),
        "within_word_character_bigrams": sum(within.values()),
        "within_word_bigram_types": len(within),
        "within_word_bigram_entropy_bits": round(entropy(within), 6),
        "line_initial_glyphs": dict(sorted(Counter(starts).items())),
        "line_final_glyphs": dict(sorted(Counter(ends).items())),
        "adjacent_word_boundary_mutual_information_bits": round(mutual_information(bx, by), 6),
        "top_25_tokens": token_counts.most_common(25),
        "word_length_distribution": dict(sorted(lengths.items())),
        "largest_folio_token_counts": folio_counts.most_common(10),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", default=SOURCE)
    p.add_argument("--cache", default="voynich_zl3b_n.txt")
    p.add_argument("--output", default="VOYNICH-001-baseline.json")
    a = p.parse_args()
    cache = Path(a.cache)
    if cache.exists():
        raw = cache.read_bytes()
    else:
        raw = fetch(a.source)
        cache.write_bytes(raw)
    text = raw.decode("utf-8", errors="replace")
    rows = parse(text)
    report = {
        "study": "VOYNICH-001",
        "version": "0.1",
        "status": "DESCRIPTIVE_BASELINE_ONLY",
        "source": a.source,
        "retrieval_or_cache_sha256": hashlib.sha256(raw).hexdigest(),
        "raw_bytes": len(raw),
        "parsed": analyse(rows),
        "limitations": [
            "This parser is a preliminary EVA-like lexical extractor, not a full IVTFF parser.",
            "It does not resolve glyph uncertainty, Currier language, scribal hand, labels, or all markup semantics.",
            "Counts are descriptive and must not be interpreted as linguistic or semantic proof.",
            "The analysis does not attempt a translation."
        ]
    }
    Path(a.output).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"output": a.output, "sha256": report["retrieval_or_cache_sha256"],
                      "parsed": report["parsed"]}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
