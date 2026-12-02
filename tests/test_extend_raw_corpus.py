from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from crawl import digest, write_json, write_jsonl
from extend_raw_corpus import CROP_FILES, extend_release
from raw_pilot import read_lines


class ExtendRawCorpusTest(unittest.TestCase):
    def test_chains_audited_releases_and_keeps_rejections(self):
        crop = "xoài Cát Hòa Lộc"
        with TemporaryDirectory() as directory, redirect_stdout(StringIO()):
            root = Path(directory)
            baseline, source = root / "previous", root / "input"
            first, second = root / "first", root / "second"
            old = {"id": "earlier", "doc_id": "earlier_doc", "crop": crop,
                   "text": "Nông dân thường thu hoạch xoài khi trái vừa đủ độ chín."}
            write_jsonl(baseline / "raw_sentences.jsonl", [old])
            write_jsonl(baseline / "sources.jsonl", [{"id": "earlier_doc", "sha256": "old"}])
            empty_stratum = {"candidates": 0, "audit_checked": 0, "audit_passed": 0}
            write_json(baseline / "report.json", {
                "exported": 1, "estimated_clean": 1, "approx_lower_95": 1,
                "baseline_sha256": "older",
                "crops": {c: {"exported": int(c == crop), "estimated_clean": int(c == crop),
                              "new": empty_stratum} for c in CROP_FILES},
            })

            def source_document(key, sentences, *, scope_crop=False):
                rights = {"status": "permission_unverified",
                          "evidence_url": "https://example.org/",
                          "checked_at": "2026-12-02", "note": "Test fixture"}
                metadata = {
                    "id": key, "sha256": key, "format": "html",
                    "title": key, "url": rights["evidence_url"], "publication_rights": rights,
                }
                if not scope_crop:
                    metadata["crop"] = crop
                write_json(source / "raw" / key / "metadata.json", metadata)
                write_jsonl(source / "processed" / key / "blocks.jsonl", [
                    {"block": number, "kind": "paragraph", "page": None,
                     "bbox": None, "text": sentence}
                    for number, sentence in enumerate(sentences, 1)
                ])
                return {"id": key, "crop": crop} if scope_crop else {"id": key}

            def audit_batch(prior, out, scopes, drop_id=None):
                extend_release(prior, source, scopes, out, 65, None,
                               target=30_000, require_rights=True)
                decisions = out / "decisions.jsonl"
                write_jsonl(decisions, [
                    {"id": row["id"], "status": "drop" if row["id"] == drop_id else "keep",
                     "text_sha256": digest(row["text"].encode())}
                    for row in read_lines(out / "audit_sample.jsonl")
                ])
                extend_release(prior, source, scopes, out, 65, decisions,
                               target=30_000, require_rights=True)

            source_a = source_document("doc_a", [
                "Đầu mùa mưa, kỹ thuật viên kiểm tra dấu hiệu bệnh trên lá xoài.",
                "Người trồng ghi chép tình hình sâu bệnh trước khi thu hoạch.",
            ])
            drop_id = "doc_a_raw_b00002_s01"
            audit_batch(baseline, first, {crop: [source_a]}, drop_id=drop_id)
            source_b = source_document("doc_b", [
                old["text"], "Bà con vệ sinh dụng cụ sau khi cắt bỏ những cành bị bệnh.",
            ], scope_crop=True)
            audit_batch(first, second, {crop: [source_a, source_b]})

            self.assertEqual([r["id"] for r in read_lines(second / "raw_sentences.jsonl")],
                             ["earlier", "doc_a_raw_b00001_s01", "doc_b_raw_b00002_s01"])
            self.assertIn(drop_id, {r["id"] for r in read_lines(second / "audit_rejections.jsonl")})
            report = json.loads((second / "report.json").read_text())
            self.assertEqual(report["target"], 30_000)
            self.assertEqual(report["estimated_clean"], 3)
            self.assertEqual(report["baseline_sha256"],
                             digest((first / "raw_sentences.jsonl").read_bytes()))
            self.assertEqual(report["crops"][crop]["new"]["removed"], {
                "corpus_exact_duplicate": 2, "previous_manual_drop": 1, "manual_drop": 0,
            })


if __name__ == "__main__":
    unittest.main()
