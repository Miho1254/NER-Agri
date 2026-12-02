"""Measure the yield of clean Vietnamese sentences in a fruit source batch."""

import argparse
from collections import Counter, defaultdict
from itertools import groupby
import json
import math
from pathlib import Path
import random
import re
from statistics import mean, median

import pymupdf

from crawl import BULLET, LEXICAL_WORD, clean, digest, normalized_key, split_units, write_json, write_jsonl


ROOT = Path(__file__).resolve().parent
VIETNAMESE_MARK = re.compile(r"[àáạảãăâèéẹẻẽêìíịỉĩòóọỏõôơùúụủũưỳýỵỷỹđ]", re.IGNORECASE)
FUNCTION_WORDS = set("và của cho có trên trong được khi với các thì để hoặc từ do là theo nên vào một này đã".split())
LAYOUT_TEXT = re.compile(
    r"^(?:mục lục|tài liệu tham khảo|lời cảm ơn|nguồn (?:ảnh|tin)|từ khóa|doi\b|issn\b|"
    r"ngày (?:nhận|duyệt|chấp nhận) bài|tác giả liên hệ|chỉ đạo sản xuất|"
    r"(?:hình|bảng|biểu mẫu|ảnh)\s*\d+|tổng số cộng)\b",
    re.IGNORECASE,
)
INLINE_HEADING = re.compile(
    r"^(?:tóm tắt|kết luận|đặc điểm gây hại|biện pháp phòng chống)\s+(?=\S)",
    re.IGNORECASE,
)
NUMBER = re.compile(r"\d+(?:[,.]\d+)*")
JOURNAL_REFERENCE = re.compile(r"^.{0,120}\(\d{4}[a-z]?\)\.\s+|\b(?:https?://|www\.)", re.IGNORECASE)
PARENTHETICAL_ELLIPSIS = re.compile(r"(?:\.{2,}|…)\s*[)\]]$")
CROSS_REFERENCE = re.compile(
    r"^(?:xem|biện pháp [^:;,]+ như)\s+(?:ở |tại )?(?:điểm|mục|phần|bảng|hình)\b",
    re.IGNORECASE,
)
CORRUPT_VIETNAMESE = re.compile(r"[\ufffdƢƣĀāĆćČčĘęŁłÞþØø]|[\u0400-\u052f]|\b\w+´\w*")
TABLE_CELL = re.compile(r"\s+(?:QCVN|TCVN|LSD|CV|CT)\s*\d", re.IGNORECASE)
TABLE_COLUMN = re.compile(r"\d(?:[,.]\d+)?\s+\d+(?:[,.]\d+)?(?=\s|[.!?;)]|$)")
NON_BODY = re.compile(
    r"^(?:nhóm tác giả xin|nhật ký sử dụng|nguồn (?:tài liệu|dịch)|tài liệu tập huấn của|"
    r"ghi chú\s*:|tài liệu này được biên soạn gồm|xử lý số liệu\s*:|"
    r"dựa theo (?:QCVN|TCVN)\b|LD\s*50\b|"
    r"(?:QCVN|TCVN)\s*\d|chiều dài vết bệnh\s*\(mm\).*\bnguồn\s*:|"
    r"bảng (?:dưới đây|sau đây)\b)|\snguồn\s*:\s*[^,]{3,}$",
    re.IGNORECASE,
)


def refinement_rejection(text):
    if CORRUPT_VIETNAMESE.search(text):
        return "encoding_error"
    if NON_BODY.search(text):
        return "layout_or_reference"
    if (len(TABLE_COLUMN.findall(text)) >= 2
            or (len(TABLE_COLUMN.findall(text)) == 1 and TABLE_CELL.search(text))):
        return "table_row_text"
    return None


def read_lines(path):
    with path.open(encoding="utf-8") as file:
        yield from map(json.loads, file)


def selected_blocks(blocks, source):
    started = not source.get("starts_at")
    first = source.get("starts_at", "").casefold()
    last = source.get("stops_at", "").casefold()
    ranges = source.get("page_ranges")
    excluded = set(source.get("excluded_blocks", []))
    included = source.get("block_ranges")
    for block in blocks:
        text = block["text"].casefold()
        if first and text.startswith(first):
            started = True
        if started and last and text.startswith(last):
            break
        if (started and block["block"] not in excluded
                and (not included or any(start <= block["block"] <= end for start, end in included))
                and (not ranges or any(start <= block["page"] <= end for start, end in ranges))):
            yield block


def classify_sentence(text, kind):
    if kind != "sentence" or PARENTHETICAL_ELLIPSIS.search(text):
        return "no_sentence_boundary"
    if (LAYOUT_TEXT.match(text) or CROSS_REFERENCE.match(text)
            or JOURNAL_REFERENCE.search(text) or re.search(r"\.{4,}|\|", text)):
        return "layout_or_reference"
    words = LEXICAL_WORD.findall(text)
    if not 6 <= len(words) <= 115 or not text[0].isupper() or text.count("(") != text.count(")"):
        return "short_long_or_fragment"
    if len(re.findall(r"[A-Za-zÀ-ỹĐđ]", text)) < 0.72 * len(text.replace(" ", "")):
        return "numeric_or_nonprose"
    marked = sum(bool(VIETNAMESE_MARK.search(word)) for word in words)
    if marked < 3 or (marked < 5 and not FUNCTION_WORDS.intersection(text.casefold().split())):
        return "language_or_label"
    return None


def sentence_rows(block, source_id, url, rejected, *, refine=False):
    if block["kind"] not in {"paragraph", "bullet"}:
        rejected["nonprose_blocks"] += 1
        return
    text = clean("".join(char if char.isprintable() else " " for char in block["text"]))
    text = BULLET.sub("", text, count=1)
    if heading := INLINE_HEADING.match(text):
        if text[heading.end()].isupper():
            text = text[heading.end():]
    for index, (sentence, kind) in enumerate(
        split_units(text, allow_lowercase_after_period=True,
                    refine_boundaries=refine), 1
    ):
        reason = classify_sentence(sentence, kind)
        if refine and not reason:
            reason = refinement_rejection(sentence)
        if reason:
            rejected[reason] += 1
            continue
        row = {
            "id": f"{source_id}_raw_b{block['block']:05d}_s{index:02d}",
            "doc_id": source_id,
            "source_url": url,
            "page": block["page"],
            "block": block["block"],
            "bbox": block["bbox"],
            "text": sentence,
        }
        if block.get("source_blocks"):
            row["source_blocks"] = block["source_blocks"]
        if block.get("cnxml_id"):
            row["cnxml_id"] = block["cnxml_id"]
        yield row


def without_pdf_tables(blocks, asset, rejected):
    tables_by_page = {}
    with pymupdf.open(asset) as document:
        for block in blocks:
            page_number = block["page"]
            if page_number not in tables_by_page:
                page = document[page_number - 1]
                tables_by_page[page_number] = [
                    pymupdf.Rect(table.bbox) for table in page.find_tables().tables
                    if table.row_count >= 2 and table.col_count >= 2
                ]
            block_box = pymupdf.Rect(block["bbox"]) if block["bbox"] else None
            if block_box and any(
                (block_box & table).get_area() >= block_box.get_area() * 0.75
                for table in tables_by_page[page_number]
            ):
                rejected["pdf_table_blocks"] += 1
                continue
            yield block


def wrap_continues(previous, current, right_edge, max_gap_ratio=0.45):
    if (previous["kind"] not in {"paragraph", "bullet"} or current["kind"] != "paragraph"
            or current["block"] != previous["block"] + 1
            or re.search(r'[.!?…:;]+[”")]*$', previous["text"])):
        return False
    x0, y0, x1, y1 = previous["bbox"]
    next_x0, next_y0, _, next_y1 = current["bbox"]
    return (
        x1 >= right_edge - 8
        and -25 <= next_x0 - x0 <= 8
        and -1 <= next_y0 - y1 <= max_gap_ratio * (y1 - y0)
        and max(y1 - y0, next_y1 - next_y0) <= 22
    )


def join_wrapped_pdf_lines(blocks, max_gap_ratio=0.45):
    for _, page_blocks in groupby(blocks, key=lambda block: block["page"]):
        page = list(page_blocks)
        edges = sorted(block["bbox"][2] for block in page
                       if block["bbox"] and block["kind"] in {"paragraph", "bullet"})
        right_edge = edges[(len(edges) - 1) * 9 // 10] if edges else 0
        current = None
        previous = None
        for block in page:
            if (previous and previous["bbox"] and block["bbox"]
                    and wrap_continues(previous, block, right_edge, max_gap_ratio)):
                current["text"] += " " + block["text"]
                current["source_blocks"].append(block["block"])
                current["bbox"] = list(pymupdf.Rect(current["bbox"]) | pymupdf.Rect(block["bbox"]))
            else:
                if current:
                    yield current
                current = block | {"source_blocks": [block["block"]]}
            previous = block
        if current:
            yield current


class Deduplicator:
    def __init__(self):
        self.exact = {}
        self.grams = defaultdict(list)
        self.signatures = {}

    def match(self, row):
        key = normalized_key(row["text"])
        if key in self.exact:
            return "exact_duplicate", self.exact[key]

        words = key.split()
        if len(words) >= 12:
            trigrams = set(zip(words, words[1:], words[2:]))
            number_tokens = NUMBER.findall(row["text"])
            possible = Counter(rid for gram in trigrams for rid in self.grams[gram])
            for rid, shared in possible.most_common():
                other_grams, other_numbers = self.signatures[rid]
                if number_tokens == other_numbers and shared * 10 >= 9 * len(trigrams | other_grams):
                    return "near_duplicate", rid
            self.signatures[row["id"]] = (trigrams, number_tokens)
            for gram in trigrams:
                self.grams[gram].append(row["id"])
        self.exact[key] = row["id"]
        return None, None


def measure(pilot, scope, refine=False):
    dedupe = Deduplicator()
    documents, accepted, duplicates = [], [], []
    for source in scope:
        key = source["id"]
        raw_dir = pilot / "raw" / key
        metadata = json.loads((raw_dir / "metadata.json").read_text(encoding="utf-8"))
        block_file = source.get("block_file", "blocks.jsonl")
        blocks = selected_blocks(read_lines(pilot / "processed" / key / block_file), source)
        rejected = Counter()
        if metadata["format"] == "pdf":
            if source.get("filter_pdf_tables", True):
                blocks = without_pdf_tables(blocks, raw_dir / "source.pdf", rejected)
            if source.get("join_wrapped_lines"):
                blocks = join_wrapped_pdf_lines(blocks, source.get("max_wrap_gap_ratio", 0.45))
        before = len(accepted)
        url = source.get("reference_url") or metadata.get("reference_url", metadata["url"])
        replacements = source.get("text_replacements", {})
        for block in blocks:
            if source.get("replace_legacy_horn"):
                block = block | {"text": block["text"].replace("ƣ", "ư").replace("Ƣ", "Ư")}
            for original, corrected in replacements.get(str(block["block"]), []):
                if original not in block["text"]:
                    raise ValueError(f"OCR correction for {key} block {block['block']} no longer matches")
                block = block | {"text": block["text"].replace(original, corrected, 1)}
            for row in sentence_rows(block, key, url, rejected, refine=refine):
                reason, original = dedupe.match(row)
                if reason:
                    duplicates.append({"id": row["id"], "matches": original, "reason": reason})
                    rejected[reason] += 1
                else:
                    row["crop"] = source["crop"] if "crop" in source else metadata["crop"]
                    if block.get("method", "").startswith("ocr"):
                        row["extraction"] = block["method"]
                    if metadata.get("archive_member"):
                        row["source_member"] = metadata["archive_member"]
                    accepted.append(row)
        documents.append(source | {
            "title": metadata["title"],
            "sentences": len(accepted) - before,
            "rejected": dict(rejected),
        })
    return documents, accepted, duplicates


def apply_audit(path, sample):
    reviews = {row["id"]: row for row in read_lines(path)}
    if reviews.keys() != {row["id"] for row in sample}:
        raise ValueError("audit must cover exactly the current sample")
    for row in sample:
        review = reviews[row["id"]]
        if (review["status"] not in {"keep", "drop"}
                or review["text_sha256"] != digest(row["text"].encode("utf-8"))):
            raise ValueError(f"invalid audit for {row['id']}")
    return {key for key, review in reviews.items() if review["status"] == "drop"}


def planning_estimate(documents, audit_pass_rate):
    long_yields = [d["sentences"] for d in documents if d["group"] == "handbook"]
    other_yields = [d["sentences"] for d in documents if d["group"] != "handbook"]
    cases = {
        "batch_mix": mean(long_yields + other_yields),
        "ten_percent_handbooks": 0.1 * mean(long_yields) + 0.9 * mean(other_yields),
    }
    return {
        name: {
            "estimated_clean_sentences_per_document": yield_per_doc * audit_pass_rate,
            "documents_for_30000": math.ceil(30000 / (yield_per_doc * audit_pass_rate)),
            "documents_for_50000": math.ceil(50000 / (yield_per_doc * audit_pass_rate)),
        }
        for name, yield_per_doc in cases.items()
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", type=Path, default=ROOT / "data/pilot")
    parser.add_argument("--scope", type=Path, default=ROOT / "corpus/raw_pilot_sources.json")
    parser.add_argument("--output", type=Path, default=ROOT / "data/raw-pilot")
    parser.add_argument("--audit", type=Path)
    args = parser.parse_args()
    scope = json.loads(args.scope.read_text(encoding="utf-8"))
    documents, accepted, duplicates = measure(args.pilot, scope)
    groups = defaultdict(list)
    for doc in documents:
        groups[doc["group"]].append(doc["sentences"])
    by_group = {
        key: {"documents": len(counts), "sentences": sum(counts), "mean": mean(counts)}
        for key, counts in groups.items()
    }
    rng = random.Random(20261202)
    sample = rng.sample(accepted, min(40, len(accepted)))
    dropped = apply_audit(args.audit, sample) if args.audit else set()
    exported = [row for row in accepted if row["id"] not in dropped]
    report = {
        "documents": len(documents),
        "clean_sentence_candidates": len(accepted),
        "exported_sentences": len(exported),
        "mean_per_document": mean(doc["sentences"] for doc in documents),
        "median_per_document": median(doc["sentences"] for doc in documents),
        "duplicates": dict(Counter(row["reason"] for row in duplicates)),
        "groups": by_group,
        "by_document": documents,
    }
    if args.audit:
        passed = len(sample) - len(dropped)
        pass_rate = passed / len(sample)
        report["audit"] = {
            "checked": len(sample),
            "passed": passed,
            "estimated_clean_sentences": round(len(accepted) * pass_rate),
        }
        report["planning_estimate"] = planning_estimate(documents, pass_rate)
    write_jsonl(args.output / "clean_sentences.jsonl", exported)
    write_jsonl(args.output / "duplicates.jsonl", duplicates)
    write_jsonl(args.output / "audit_sample.jsonl", sample)
    write_json(args.output / "report.json", report)
    print(json.dumps({k: v for k, v in report.items() if k != "by_document"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
