"""Build a versioned corpus by adding audited sentences to an existing raw release."""

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import random

from assemble_raw_corpus import CROP_FILES, known_drops
from crawl import digest, write_json, write_jsonl
from raw_pilot import Deduplicator, ROOT, apply_audit, measure, read_lines


def binomial_variance(size, passed, reviewed):
    if reviewed == size:
        return 0
    if reviewed < 2:
        raise ValueError("An audit stratum must be complete or have at least two reviews")
    rate = passed / reviewed
    return size ** 2 * (1 - reviewed / size) * rate * (1 - rate) / (reviewed - 1)


def baseline_strata(crop_report):
    if "audit_strata" in crop_report:
        return crop_report["audit_strata"]
    if "new" in crop_report:
        # The first extended report retained the new stratum and the pooled estimate.
        return baseline_strata(crop_report["new"])
    if not crop_report["candidates"]:
        return []
    return [{key: crop_report[key] for key in ("candidates", "audit_passed", "audit_checked")}]


def prior_variance(report):
    if "audit_variance" in report:
        return report["audit_variance"]
    if "baseline_sha256" not in report:
        return sum(binomial_variance(s["candidates"], s["audit_passed"], s["audit_checked"])
                   for crop in report["crops"].values() for s in baseline_strata(crop))
    if "approx_lower_95" in report:
        # The legacy extended JSON only stored its lower bound, rounded down.
        # Reconstruct a conservative variance to within one sentence of that bound.
        margin = report["estimated_clean"] - report["approx_lower_95"]
        return (margin / 1.645) ** 2
    raise ValueError("Use an audited baseline release")


def extend_release(baseline, source_folder, scopes, output, sample_size, audit, *,
                   target=10_000, require_rights=False, audit_seed="raw-topup-20261202"):
    prior = json.loads((baseline / "report.json").read_text(encoding="utf-8"))
    baseline_path = baseline / "raw_sentences.jsonl"
    baseline_rows = list(read_lines(baseline_path))
    baseline_ids = {row["id"] for row in baseline_rows}
    if len(baseline_ids) != len(baseline_rows) or len(baseline_rows) != prior["exported"]:
        raise ValueError("Baseline IDs or row count do not match its report")
    if "estimated_clean" not in prior:
        raise ValueError("Use an audited baseline release")
    variance = prior_variance(prior)
    previous_sources = {row["id"]: row for row in read_lines(baseline / "sources.jsonl")}
    known_sources = {row["sha256"]: key for key, row in previous_sources.items()}
    old_audit = ROOT / "corpus" / "raw_refined_audit.jsonl"
    drops = known_drops(refine=True)
    drops.update((row["id"], row["text_sha256"]) for row in read_lines(old_audit)
                 if row["status"] == "drop")
    carried_rejections = baseline / "audit_rejections.jsonl"
    if carried_rejections.exists():
        drops.update((row["id"], row["text_sha256"]) for row in read_lines(carried_rejections))
    elif "baseline_sha256" in prior:
        legacy_audit = ROOT / "corpus" / "raw_topup_audit.jsonl"
        sample_path = baseline / "audit_sample.jsonl"
        if legacy_audit.exists() and sample_path.exists():
            legacy_reviews = list(read_lines(legacy_audit))
            samples = {row["id"]: digest(row["text"].encode("utf-8")) for row in read_lines(sample_path)}
            if samples == {row["id"]: row["text_sha256"] for row in legacy_reviews}:
                drops.update((row["id"], row["text_sha256"]) for row in legacy_reviews
                             if row["status"] == "drop")

    deduper = Deduplicator()
    for row in baseline_rows:
        if deduper.match(row)[0]:
            raise ValueError(f"Duplicate text in baseline corpus at {row['id']}")
    candidates, counts, source_meta = {}, {}, {}
    sample = []
    for crop, source_scopes in scopes.items():
        for source in source_scopes:
            key = source["id"]
            path = source_folder / "raw" / key / "metadata.json"
            info = json.loads(path.read_text(encoding="utf-8"))
            previous = previous_sources.get(key)
            if previous and info["sha256"] != previous["sha256"]:
                raise ValueError(f"Source {key} no longer matches the baseline document")
            if require_rights and key not in previous_sources:
                rights = info.get("publication_rights", {})
                if not all(rights.get(field) for field in ("status", "evidence_url", "checked_at", "note")):
                    raise ValueError(f"Missing publication-rights record for {key}")
            canonical_id = known_sources.setdefault(info["sha256"], key)
            if canonical_id != key:
                raise ValueError(f"Source {key} is already archived as {canonical_id}")
            source_meta[key] = previous or info
        documents, rows, duplicates = measure(source_folder, source_scopes, refine=True)
        rejected = Counter(row["reason"] for row in duplicates)
        fresh = []
        for row in rows:
            key = row["id"]
            if drops.get(key) == digest(row["text"].encode("utf-8")):
                rejected["previous_manual_drop"] += 1
                continue
            reason, _ = deduper.match(row)
            if reason:
                rejected[f"corpus_{reason}"] += 1
                continue
            if key in baseline_ids:
                raise ValueError(f"Source block changed the text of existing ID {key}")
            baseline_ids.add(key)
            fresh.append(row)
        counts[crop] = {"candidates": len(fresh), "removed": dict(rejected),
                        "by_document": documents}
        candidates[crop] = fresh
        rng = random.Random(f"{audit_seed}-{crop}")
        sample.extend(sorted(rng.sample(fresh, min(sample_size, len(fresh))), key=lambda r: r["id"]))

    failures = apply_audit(audit, sample) if audit else set()
    write_jsonl(output / "audit_sample.jsonl", sample)
    if audit:
        drops.update((row["id"], row["text_sha256"]) for row in read_lines(audit)
                     if row["status"] == "drop")
        write_jsonl(output / "audit_rejections.jsonl", (
            {"id": key, "text_sha256": value} for key, value in sorted(drops.items())
        ))
    added = [row for rows in candidates.values() for row in rows if row["id"] not in failures]
    rows = baseline_rows + added
    for crop, label in CROP_FILES.items():
        write_jsonl(output / "by-crop" / f"{label}.jsonl", (r for r in rows if r["crop"] == crop))
    write_jsonl(output / "raw_sentences.jsonl", rows)
    write_jsonl(output / "added_sentences.jsonl", added)
    sources = previous_sources | {r["doc_id"]: source_meta[r["doc_id"]] for r in added}
    write_jsonl(output / "sources.jsonl", (sources[key] for key in sorted(sources)))

    report = {
        "target": target, "exported": len(rows), "unique_documents": len(sources),
        "baseline_sha256": digest(baseline_path.read_bytes()),
        "baseline_exported": len(baseline_rows), "baseline_estimated_clean": prior["estimated_clean"],
        "added": len(added), "audit_seed": audit_seed, "crops": {},
    }
    for crop in CROP_FILES:
        old = prior["crops"][crop]
        group = counts.get(crop, {"candidates": 0, "removed": {}, "by_document": []})
        new_exported = sum(r["crop"] == crop for r in added)
        group.update(exported=new_exported)
        group["removed"]["manual_drop"] = group["candidates"] - new_exported
        report["crops"][crop] = {"exported": old["exported"] + new_exported, "new": group}
        if audit:
            reviewed = [r for r in sample if r["crop"] == crop]
            passed = sum(r["id"] not in failures for r in reviewed)
            size = group["candidates"]
            estimate = round(size * passed / len(reviewed)) if reviewed else 0
            group.update(audit_passed=passed, audit_checked=len(reviewed), estimated_clean=estimate)
            report["crops"][crop]["estimated_clean"] = old["estimated_clean"] + estimate
            report["crops"][crop]["audit_strata"] = baseline_strata(old) + baseline_strata(group)
            if reviewed:
                variance += binomial_variance(size, passed, len(reviewed))
    if audit:
        estimate = sum(group["estimated_clean"] for group in report["crops"].values())
        report["estimated_clean"] = estimate
        report["audit_variance"] = variance
        report["approx_lower_95"] = math.floor(estimate - 1.645 * math.sqrt(variance))
    write_json(output / "report.json", report)
    print(json.dumps({key: value for key, value in report.items() if key != "crops"}, ensure_ascii=False))
    for crop, group in report["crops"].items():
        print(crop, {k: v for k, v in group["new"].items() if k != "by_document"})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("baseline", "input", "scope", "out"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    parser.add_argument("--audit", type=Path)
    parser.add_argument("--sample-size", type=int, default=65)
    parser.add_argument("--target", type=int, default=10_000)
    parser.add_argument("--audit-seed", default="raw-topup-20261202")
    parser.add_argument("--require-rights", action="store_true")
    args = parser.parse_args()
    if args.sample_size < 2:
        parser.error("--sample-size must be at least 2")
    if args.out.resolve() in {args.baseline.resolve(), args.input.resolve()}:
        parser.error("--out must be separate from --baseline and --input")
    scopes = json.loads(args.scope.read_text(encoding="utf-8"))
    if args.target < 1:
        parser.error("--target must be positive")
    extend_release(args.baseline, args.input, scopes, args.out, args.sample_size, args.audit,
                   target=args.target, require_rights=args.require_rights, audit_seed=args.audit_seed)


if __name__ == "__main__":
    main()
