"""Estimate document needs for an approximately balanced three-fruit corpus."""

from collections import Counter
import json
import math
from pathlib import Path
from statistics import mean

from crawl import write_json
from raw_pilot import Deduplicator, read_lines


DATA = Path(__file__).resolve().parent / "data"
PILOTS = {
    "sầu riêng": "raw-pilot",
    "xoài Cát Hòa Lộc": "raw-mango",
    "bưởi da xanh": "raw-pomelo",
}


def main():
    dedupe = Deduplicator()
    crop_for_row = {}
    cross_by_crop = Counter()
    cross_by_reason = Counter()
    batches = {}
    for crop, folder in PILOTS.items():
        source = DATA / folder
        report = json.loads((source / "report.json").read_text(encoding="utf-8"))
        audit = report["audit"]
        pass_rate = audit["passed"] / audit["checked"]
        for row in read_lines(source / "clean_sentences.jsonl"):
            reason, existing = dedupe.match(row)
            if reason and crop_for_row[existing] != crop:
                cross_by_crop[crop] += 1
                cross_by_reason[reason] += 1
            if not reason:
                crop_for_row[row["id"]] = crop
        other_docs = [d["sentences"] for d in report["by_document"] if d["group"] != "handbook"]
        batches[crop] = {
            "documents": report["documents"],
            "exported": report["exported_sentences"],
            "checked": audit["checked"],
            "passed": audit["passed"],
            "estimated_clean": (report["clean_sentence_candidates"] - cross_by_crop[crop]) * pass_rate,
            "observed_yield": report["mean_per_document"] * pass_rate,
            "yield_without_new_handbooks": mean(other_docs) * pass_rate,
        }

    exported = sum(batch["exported"] for batch in batches.values())
    additional_unique_rate = 1 - sum(cross_by_crop.values()) / exported
    projections = {}
    for target in (30_000, 50_000):
        scenarios = {}
        for scenario, field in (
            ("similar_source_mix", "observed_yield"),
            ("no_additional_handbooks", "yield_without_new_handbooks"),
        ):
            additional = {
                crop: max(0, math.ceil(
                    (target / len(batches) - values["estimated_clean"])
                    / (values[field] * additional_unique_rate)
                ))
                for crop, values in batches.items()
            }
            scenarios[scenario] = {
                "additional_documents_by_crop": additional,
                "additional_documents": sum(additional.values()),
                "total_documents_including_pilot": sum(
                    additional[crop] + batch["documents"] for crop, batch in batches.items()
                ),
            }
        projections[target] = scenarios

    report = {
        "documents_in_pilots": sum(batch["documents"] for batch in batches.values()),
        "crops": batches,
        "cross_crop_duplicates": dict(cross_by_reason),
        "cross_crop_duplicates_by_batch": dict(cross_by_crop),
        "estimated_unique_clean_pilot_sentences": round(sum(b["estimated_clean"] for b in batches.values())),
        "assumption": "Cân bằng số câu giữa ba trái. Ước lượng tỷ lệ sạch và số trùng chéo từ các lô thử.",
        "targets": projections,
    }
    write_json(DATA / "raw-three-fruits" / "report.json", report)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
