"""Assemble and audit the raw sentence corpus before NER annotation."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import random

from crawl import digest, write_json, write_jsonl
from raw_pilot import Deduplicator, ROOT, apply_audit, measure, read_lines


PILOT_AUDITS = ("raw_pilot", "mango_raw", "pomelo_raw")
DEFAULT_FOLDER = ROOT / "data" / "corpus-10k"
DEFAULT_SCOPE = ROOT / "corpus" / "raw_10k_scopes.json"
CROP_FILES = {"sầu riêng": "durian", "xoài Cát Hòa Lộc": "mango", "bưởi da xanh": "pomelo"}


def known_drops(refine):
    audits = PILOT_AUDITS + (("raw_10k",) if refine else ())
    return {
        row["id"]: row["text_sha256"]
        for name in audits
        for row in read_lines(ROOT / "corpus" / f"{name}_audit.jsonl")
        if row["status"] == "drop"
    }


def assemble(folder, source_folder, scope, audit_file, refine=False, sample_size=50):
    drops = known_drops(refine)
    dedupe = Deduplicator()
    candidates = {}
    statistics = {}
    sample = []
    with ProcessPoolExecutor(max_workers=len(scope)) as pool:
        jobs = {crop: pool.submit(measure, source_folder, entries, refine)
                for crop, entries in scope.items()}
        for crop, job in jobs.items():
            documents, rows, duplicates = job.result()
            counts = Counter(row["reason"] for row in duplicates)
            accepted = []
            for row in rows:
                if drops.get(row["id"]) == digest(row["text"].encode("utf-8")):
                    counts["previous_manual_drop"] += 1
                    continue
                reason, _ = dedupe.match(row)
                if reason:
                    counts[f"cross_crop_{reason}"] += 1
                else:
                    accepted.append(row)
            seed = 20261203 if refine else 20261202
            batch = random.Random(seed).sample(accepted, min(sample_size, len(accepted)))
            sample.extend(sorted(batch, key=lambda row: row["id"]))
            candidates[crop] = accepted
            statistics[crop] = {"candidates": len(accepted), "removed": dict(counts),
                                "by_document": documents}

    write_jsonl(folder / "audit_sample.jsonl", sample)
    failed = set()
    if audit_file:
        sample_ids = {row["id"] for row in sample}
        extra_ids = {row["id"] for row in read_lines(audit_file)} - sample_ids
        audited_rows = sample + [
            row for rows in candidates.values() for row in rows if row["id"] in extra_ids
        ]
        failed = apply_audit(audit_file, audited_rows)
    for crop, rows in candidates.items():
        clean = [row for row in rows if row["id"] not in failed]
        write_jsonl(folder / "by-crop" / f"{CROP_FILES[crop]}.jsonl", clean)
        counts = Counter(row["doc_id"] for row in clean)
        statistics[crop].update(exported=len(clean), contributing_documents=len(counts))
        statistics[crop]["removed"]["manual_drop"] = len(rows) - len(clean)
        for document in statistics[crop]["by_document"]:
            document["exported"] = counts[document["id"]]
        if audit_file:
            group = [row for row in sample if row["crop"] == crop]
            passed = sum(row["id"] not in failed for row in group)
            statistics[crop].update(
                audit_checked=len(group), audit_passed=passed,
                estimated_clean=round(len(rows) * passed / len(group)) if group else 0,
            )
    write_jsonl(folder / "raw_sentences.jsonl", (
        row for rows in candidates.values() for row in rows if row["id"] not in failed
    ))
    report = {
        "target": 10000,
        "exported": sum(batch["exported"] for batch in statistics.values()),
        "unique_documents": len({row["doc_id"] for rows in candidates.values()
                                 for row in rows if row["id"] not in failed}),
        "crops": statistics,
    }
    sources = {}
    for rows in candidates.values():
        for row in rows:
            identifier = row["doc_id"]
            if row["id"] not in failed and identifier not in sources:
                path = source_folder / "raw" / identifier / "metadata.json"
                sources[identifier] = json.loads(path.read_text(encoding="utf-8"))
    if audit_file:
        report["estimated_clean"] = sum(value["estimated_clean"] for value in statistics.values())
    write_json(folder / "report.json", report)
    write_jsonl(folder / "sources.jsonl", (sources[key] for key in sorted(sources)))
    print(json.dumps({crop: {key: value for key, value in batch.items() if key != "by_document"}
                      for crop, batch in statistics.items()}, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_FOLDER)
    parser.add_argument("--scope", type=Path, default=DEFAULT_SCOPE)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--audit", type=Path)
    parser.add_argument("--refine", action="store_true")
    parser.add_argument("--sample-size", type=int, default=50)
    args = parser.parse_args()
    if args.sample_size < 1:
        parser.error("--sample-size must be positive")
    assemble(args.out, args.input or args.out / "input",
             json.loads(args.scope.read_text(encoding="utf-8")), args.audit,
             args.refine, args.sample_size)


if __name__ == "__main__":
    main()
