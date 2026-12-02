"""Reproduce and validate the manual NER pilot on the frozen raw corpus."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from crawl import ROOT, compile_lexicon, digest, seed_hits, write_jsonl
from raw_pilot import read_lines


LABELS = ("CROP", "PEST", "DRUG")
QUOTAS = {"drug_hit": 6, "drug_context": 3, "other": 3}
DRUG_CONTEXT = re.compile(
    r"\b(?:thuốc|hoạt chất|chế phẩm|nấm đối kháng|phun|xử lý hạt)\b", re.IGNORECASE
)


def build_sample(raw, lexicon_path, seed):
    lexicon = compile_lexicon(lexicon_path)
    pools = defaultdict(list)
    for row in read_lines(raw):
        text = row["text"]
        drug_hits = [hit for hit in seed_hits(text, lexicon) if hit["label"] == "DRUG"]
        if drug_hits:
            stratum = "drug_hit"
        elif DRUG_CONTEXT.search(text):
            stratum = "drug_context"
        else:
            stratum = "other"
        rank = digest(f"{seed}\n{row['id']}".encode("utf-8"))
        pools[row["crop"], stratum].append((rank, row, drug_hits))

    selected = []
    for crop in sorted({crop for crop, _ in pools}):
        seen_docs = set()
        for stratum, quota in QUOTAS.items():
            count = 0
            candidates = sorted(pools[crop, stratum], key=lambda candidate: candidate[0])
            for _, row, drug_hits in candidates:
                if row["doc_id"] in seen_docs:
                    continue
                selected.append(dict(row, stratum=stratum, drug_hits=drug_hits))
                seen_docs.add(row["doc_id"])
                count += 1
                if count == quota:
                    break
            if count != quota:
                raise ValueError(f"insufficient rows for {crop}, {stratum}: {count}/{quota}")
    return selected


def validate_reviews(sample, reviews_path):
    expected = {row["id"]: row for row in sample}
    summary = defaultdict(Counter)
    seen = set()
    drug_span_matches = Counter({"exact": 0, "overlap_only": 0, "no_overlap": 0})
    for review in read_lines(reviews_path):
        row_id = review["id"]
        if row_id in seen or row_id not in expected:
            raise ValueError(f"unexpected or duplicate review: {row_id}")
        seen.add(row_id)
        row = expected[row_id]
        text = row["text"]
        if review["text_sha256"] != digest(text.encode("utf-8")) or review["stratum"] != row["stratum"]:
            raise ValueError(f"review does not match frozen sample: {row_id}")
        entities = review["entities"]
        status = review["status"]
        if status not in {"annotated", "excluded"}:
            raise ValueError(f"invalid review status: {row_id}")
        if status == "excluded" and (entities or not review.get("note")):
            raise ValueError(f"excluded review requires a note and no entities: {row_id}")

        cursor = 0
        for entity in entities:
            start, end, label = entity["start"], entity["end"], entity["label"]
            if label not in LABELS or not 0 <= cursor <= start < end <= len(text):
                raise ValueError(f"invalid or overlapping entity span: {row_id}: {entity}")
            span = text[start:end]
            if span != span.strip():
                raise ValueError(f"entity starts or ends with whitespace: {row_id}: {entity}")
            cursor = end
            if label == "DRUG":
                hits = row["drug_hits"]
                if any(hit["start"] == start and hit["end"] == end for hit in hits):
                    drug_span_matches["exact"] += 1
                elif any(hit["start"] < end and start < hit["end"] for hit in hits):
                    drug_span_matches["overlap_only"] += 1
                else:
                    drug_span_matches["no_overlap"] += 1

        labels = Counter(entity["label"] for entity in entities)
        counts = {status: 1, "with_drug": int(bool(labels["DRUG"])), **labels}
        for key in ("total", row["stratum"], row["crop"]):
            summary[key].update(counts)
    if seen != expected.keys():
        raise ValueError(f"missing reviews: {sorted(expected.keys() - seen)}")
    report = {key: dict(counts) for key, counts in summary.items()}
    report["drug_lexicon_span_matches"] = dict(drug_span_matches)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=ROOT / "corpus" / "snapshot_v1.json")
    parser.add_argument("--data-dir", type=Path, help="override the local data directory in the manifest")
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--sample-out", type=Path, help="save the sample with source text to a local file")
    actions.add_argument("--reviews", type=Path, help="verify text-free span annotations and print counts")
    args = parser.parse_args()
    manifest = json.loads(args.snapshot.read_text(encoding="utf-8"))
    data_dir = args.data_dir or ROOT / manifest["local_data_dir"]
    for name, checksum in manifest["files"].items():
        if digest((data_dir / name).read_bytes()) != checksum:
            raise ValueError(f"snapshot checksum mismatch: {name}")
    lexicon = ROOT / manifest["lexicon"]["path"]
    if digest(lexicon.read_bytes()) != manifest["lexicon"]["sha256"]:
        raise ValueError("lexicon checksum mismatch")
    sample = build_sample(data_dir / "raw_sentences.jsonl", lexicon, manifest["pilot_seed"])
    if args.sample_out:
        write_jsonl(args.sample_out, sample)
    else:
        print(json.dumps(validate_reviews(sample, args.reviews), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
