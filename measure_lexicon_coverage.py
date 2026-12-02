"""Count sentence-level exact lexicon matches in the raw crop corpus."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path
import unicodedata

from crawl import compile_lexicon, digest, seed_hits, write_json
from raw_pilot import ROOT, read_lines


def measure_coverage(dataset, lexicon_path):
    lexicon = compile_lexicon(lexicon_path)
    counts = defaultdict(Counter)
    seen = defaultdict(lambda: defaultdict(set))
    for row in read_lines(dataset):
        text = unicodedata.normalize("NFC", row["text"])
        hits = seed_hits(text, lexicon)
        labels = {hit["label"] for hit in hits}
        for group in ("total", row["crop"]):
            bucket = counts[group]
            bucket["sentences"] += 1
            bucket["any"] += bool(labels)
            bucket["all"] += len(labels) == len(lexicon)
            for label in labels:
                bucket[label] += 1
            for hit in hits:
                seen[group][hit["label"]].add(hit["text"].casefold())

    return {
        "dataset_sha256": digest(dataset.read_bytes()),
        "lexicon_sha256": digest(lexicon_path.read_bytes()),
        "definition": "Tỷ lệ câu có ít nhất một từ khóa khớp nguyên cụm, không phân biệt hoa thường.",
        "groups": {
            group: {
                "sentences": n["sentences"],
                "hits": {key: n[key] for key in ("any", *lexicon, "all")},
                "percent": {
                    key: round(100 * n[key] / n["sentences"], 2)
                    for key in ("any", *lexicon, "all")
                },
                "matched_terms_count": {label: len(seen[group][label]) for label in lexicon},
            }
            for group, n in counts.items()
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("--lexicon", type=Path, default=ROOT / "corpus" / "coverage_lexicon.json")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    write_json(args.output, measure_coverage(args.dataset, args.lexicon))


if __name__ == "__main__":
    main()
