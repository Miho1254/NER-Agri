"""Download a fixed list of sources and extract traceable Vietnamese corpus rows."""

import argparse
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from codecs import BOM_UTF8
import hashlib
import json
from pathlib import Path
import re
import shutil
import ssl
import subprocess
import sys
import time
from typing import Optional
import unicodedata
from urllib.error import HTTPError
from urllib.parse import urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, HTTPSHandler, Request, build_opener

from lxml import etree, html
from protego import Protego
import pymupdf
import truststore


ROOT = Path(__file__).resolve().parent
USER_AGENT = "NER-AgriCorpus/0.1"
DOCUMENT_LIMIT = 80 * 1024 * 1024
ROBOTS_LIMIT = 512 * 1024
REDIRECTS = {301, 302, 303, 307, 308}
HEADERS = {"User-Agent": USER_AGENT, "Accept": "text/html, application/pdf, */*"}
BREAK = re.compile(r'[.!?…]+["”’»)]*(?=\s|$|[A-ZÀ-Ỹ])')
ABBREVIATION = re.compile(
    r'\b(?:sp|spp|var|pv|cv|TS|ThS|PGS|GS|ctv|TP|TPHCM|St|STT|v\.v|e\.g|i\.e|[A-Za-z])$',
    re.IGNORECASE,
)
BULLET = re.compile(r"^(?:[+•●▪–-]|\(?\d{1,2}[.)]|[a-z][.)])\s+")
NUMBERED_HEADING = re.compile(r"^\d+(?:\.\d+)+\.?\s+")
CAPTION = re.compile(r"^(?:hình|bảng|figure|table)\s+\d+\b", re.IGNORECASE)
HEADER = re.compile(r"^(?:sổ tay hướng dẫn|tạp chí khoa học|doi:|issn\b|nguồn:)", re.IGNORECASE)
LEXICAL_WORD = re.compile(r"[^\W_]+", re.UNICODE)
RELATION_LANGUAGE = re.compile(
    r"\b(?:phòng\s*,?\s*trừ|phòng (?:ngừa|chống|bệnh|trị)|kiểm soát|điều trị|"
    r"quản lý|diệt|trị|khống chế|ức chế|hạn chế|sử dụng|dùng|quét|phun|tưới|"
    r"có hiệu lực|có hiệu quả)\b",
    re.IGNORECASE,
)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class RobotsDenied(PermissionError):
    pass


def read_response(response, limit):
    body = response.read(limit + 1)
    if len(body) > limit:
        raise ValueError(f"response exceeds {limit // 1024} KiB")
    return body


def is_pdf(body):
    header = body.lstrip()
    while header.startswith(BOM_UTF8):
        header = header[len(BOM_UTF8):].lstrip()
    return header.startswith(b"%PDF")


class Fetcher:
    def __init__(self):
        tls = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        self.opener = build_opener(HTTPSHandler(context=tls), NoRedirect())
        self.robots_opener = build_opener(HTTPSHandler(context=tls))
        self.rules = {}
        self.last_request = {}

    def robots(self, origin):
        if origin not in self.rules:
            request = Request(origin + "/robots.txt", headers=HEADERS)
            try:
                with self.robots_opener.open(request, timeout=15) as response:
                    body = read_response(response, ROBOTS_LIMIT).decode("utf-8-sig", errors="replace")
            except HTTPError as error:
                if error.code not in {404, 410}:
                    raise OSError(f"robots.txt returned HTTP {error.code}") from error
                body = ""
            self.rules[origin] = Protego.parse(body)
        return self.rules[origin]

    def get(self, url):
        seen = set()
        while len(seen) < 6 and url not in seen:
            seen.add(url)
            parts = urlsplit(url)
            if parts.scheme not in {"http", "https"} or not parts.hostname:
                raise ValueError(f"invalid download URL: {url}")
            origin = f"{parts.scheme}://{parts.netloc}"
            rules = self.robots(origin)
            if not rules.can_fetch(url, USER_AGENT):
                raise RobotsDenied(f"robots.txt disallows {url}")
            delay = max(1.0, rules.crawl_delay(USER_AGENT) or 0)
            request_rate = rules.request_rate(USER_AGENT)
            if request_rate and request_rate.requests:
                delay = max(delay, request_rate.seconds / request_rate.requests)
            elapsed = time.monotonic() - self.last_request.get(origin, 0)
            if elapsed < delay:
                time.sleep(delay - elapsed)
            self.last_request[origin] = time.monotonic()
            try:
                with self.opener.open(Request(url, headers=HEADERS), timeout=20) as response:
                    return read_response(response, DOCUMENT_LIMIT), url, response.headers.get_content_type()
            except HTTPError as error:
                location = error.headers.get("Location")
                if error.code not in REDIRECTS or not location:
                    raise
                url = urljoin(url, location)
        raise ValueError("too many redirects")


@dataclass
class Block:
    text: str
    kind: str
    page: Optional[int] = None
    bbox: Optional[list] = None
    method: str = "native"


def clean(text):
    text = unicodedata.normalize("NFC", text).replace("\u00ad", "").replace("\u200b", "")
    return " ".join(text.split())


def block_kind(text):
    if CAPTION.match(text):
        return "caption"
    if HEADER.match(text) or not any(c.isalpha() for c in text):
        return "header"
    if BULLET.match(text):
        return "bullet"
    if (text.isupper() or NUMBERED_HEADING.match(text)) and len(text.split()) <= 22:
        if not text.endswith((".", "!", "?", ";")):
            return "heading"
    return "paragraph"


def parse_html(body):
    try:
        body.decode("utf-8")
    except UnicodeDecodeError:
        return html.fromstring(body)
    return html.fromstring(body, parser=html.HTMLParser(encoding="utf-8"))


def extract_html(body, article_xpath):
    root = parse_html(body)
    articles = root.xpath(article_xpath)
    if len(articles) != 1:
        raise ValueError(f"expected one article element, found {len(articles)}")
    article = articles[0]
    for element in article.xpath(".//script|.//style|.//noscript|.//iframe"):
        element.drop_tree()

    table_rows = set(article.xpath(".//tr"))
    for element in article.iter():
        tag = element.tag
        if not isinstance(tag, str):
            continue
        # Each textual leaf is read once. Table rows retain their cell boundaries.
        if tag == "tr":
            cells = [clean(cell.text_content()) for cell in element.xpath("./td|./th")]
            if any(cells):
                yield Block(" | ".join(cells), "table")
            continue
        if any(parent in table_rows for parent in element.iterancestors()):
            continue
        if tag not in {"p", "li", "div", "h1", "h2", "h3", "h4", "h5", "h6"}:
            continue
        children = {"p", "li", "div", "tr", "h1", "h2", "h3", "h4", "h5", "h6"}
        if any(descendant.tag in children for descendant in element.iterdescendants()):
            continue
        # HTML br elements are explicit boundaries even inside rich-text paragraphs.
        markup = html.tostring(element, encoding="unicode", method="html", with_tail=False)
        markup = re.sub(r"[\r\n]+", " ", markup)
        markup = re.sub(r"<br\b[^>]*>", "&#8232;", markup, flags=re.IGNORECASE)
        fragment = html.fragment_fromstring(markup, create_parent="div")
        for part in fragment.text_content().splitlines():
            text = clean(part)
            if text:
                kind = "heading" if tag.startswith("h") else block_kind(text)
                yield Block(text, "bullet" if tag == "li" else kind)


def ocr_page(page):
    image = page.get_pixmap(dpi=240).tobytes("png")
    result = subprocess.run(
        ["tesseract", "stdin", "stdout", "-l", "vie+eng", "--psm", "3"],
        input=image,
        capture_output=True,
        check=True,
        timeout=90,
    )
    for paragraph in re.split(r"\n\s*\n", result.stdout.decode("utf-8")):
        text = clean(paragraph)
        if text:
            yield Block(text, block_kind(text), page.number + 1, method="ocr")


def extract_pdf(body, ocr):
    blocks = []
    empty_pages = []
    with pymupdf.open(stream=body, filetype="pdf") as document:
        for page in document:
            native = []
            for x0, y0, x1, y1, content, _, kind in page.get_text("blocks", sort=True):
                if kind != 0:
                    continue
                # A new bullet starts its own unit, even if the PDF groups it with a paragraph.
                for part in re.split(r"\n(?=\s*[+•●▪–-]\s+)", content):
                    text = clean(part)
                    if text:
                        native.append(Block(text, block_kind(text), page.number + 1,
                                            [round(n, 1) for n in (x0, y0, x1, y1)]))
            if not any(item.kind != "header" and len(item.text.split()) >= 4 for item in native):
                page_blocks = list(ocr_page(page)) if ocr and page.get_images() else native
                if not any(len(item.text.split()) >= 4 for item in page_blocks):
                    empty_pages.append(page.number + 1)
            else:
                page_blocks = native
            blocks.extend(page_blocks)
        return blocks, len(document), empty_pages


def split_units(text, *, allow_lowercase_after_period=False, refine_boundaries=False):
    start = 0
    for match in BREAK.finditer(text):
        punctuation = match.group().rstrip('"”’»)')
        before = text[start:match.start()]
        after = text[match.end():].lstrip()
        unit_boundary = (allow_lowercase_after_period and after and after[0].isupper()
                         and re.search(r"\d\s*[mglh]$", before))
        refined_boundary = (refine_boundaries and after and after[0].isupper()
                            and re.search(r"(?:\bvitamin [A-Z]|\d\s*°[CF])$", before, re.IGNORECASE))
        if punctuation == ".":
            if refine_boundaries and re.search(r"\bet\s+al$", before, re.IGNORECASE):
                continue
            if (refine_boundaries and re.search(r"\b[A-Za-z]{1,3}$", before)
                    and re.match(r"[A-Z]{1,3}\d+\b", text[match.end():])):
                continue
            if ABBREVIATION.search(before) and not (unit_boundary or refined_boundary):
                continue
        if (not allow_lowercase_after_period and after and punctuation.startswith(".")
                and after[0].islower()):
            continue
        end = match.end()
        sentence = text[start:end].strip()
        if sentence:
            yield sentence, "sentence"
        start = end
    tail = text[start:].strip()
    if tail:
        yield tail, "fragment"


def compile_lexicon(path):
    terms = json.loads(path.read_text(encoding="utf-8"))
    compiled = {}
    for label, aliases in terms.items():
        ordered = sorted(set(aliases), key=len, reverse=True)
        alternatives = "|".join(re.escape(alias) for alias in ordered)
        compiled[label] = re.compile(rf"(?<!\w)(?:{alternatives})(?!\w)", re.IGNORECASE)
    return compiled


def seed_hits(text, lexicon):
    hits = [
        {"label": label, "start": match.start(), "end": match.end(), "text": match.group()}
        for label, pattern in lexicon.items()
        for match in pattern.finditer(text)
    ]
    return sorted(hits, key=lambda hit: (hit["start"], hit["end"], hit["label"]))


def normalized_key(text):
    return " ".join(LEXICAL_WORD.findall(text.casefold()))


def relation_candidates(rows):
    for row in rows:
        if len(row["seed_labels"]) != 3 or not RELATION_LANGUAGE.search(row["text"]):
            continue
        if CAPTION.match(row["text"]) or re.search(r"\b(?:ảnh|photo)\s*:", row["text"], re.I):
            continue
        yield row


def reviewed_relations(path, rows, document_ids):
    by_id = {row["id"]: row for row in rows}
    seen = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        review = json.loads(line)
        row_id = review["id"]
        if row_id in seen or review["status"] not in {"accept", "reject"}:
            raise ValueError(f"invalid relation review: {row_id}")
        seen.add(row_id)
        if row_id.rsplit("_sent", 1)[0] not in document_ids:
            continue
        row = by_id.get(row_id)
        if row is None or digest(row["text"].encode("utf-8")) != review["text_sha256"]:
            raise ValueError(f"relation review does not match the current sentence: {row_id}")
        if review["status"] == "accept":
            yield row | {"review": review}


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    pending = path.with_suffix(path.suffix + ".tmp")
    pending.write_bytes(data)
    pending.replace(path)


def write_json(path, value):
    data = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    atomic_write(path, data.encode("utf-8"))


def write_jsonl(path, rows):
    data = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
    atomic_write(path, data.encode("utf-8"))


def digest(body):
    return hashlib.sha256(body).hexdigest()


def get_document(source, out, fetcher, refresh):
    doc_dir = out / "raw" / source["id"]
    asset = doc_dir / f"source.{source['format']}"
    metadata_path = doc_dir / "metadata.json"
    if not refresh and asset.exists() and metadata_path.exists():
        body = asset.read_bytes()
        cached = json.loads(metadata_path.read_text(encoding="utf-8"))
        if cached.get("url") == source["url"] and cached.get("sha256") == digest(body):
            return body, cached | source

    body, final_url, content_type = fetcher.get(source["url"])
    if (source["format"] == "pdf") != is_pdf(body):
        raise ValueError(f"unexpected document format ({content_type})")
    metadata = source | {
        "final_url": final_url,
        "http_content_type": content_type,
        "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "sha256": digest(body),
        "bytes": len(body),
        "language": "vi",
        "crop": source.get("crop", "sầu riêng"),
    }
    atomic_write(asset, body)
    write_json(metadata_path, metadata)
    return body, metadata


def parse_document(source, body, ocr):
    if source["format"] == "pdf":
        return extract_pdf(body, ocr)
    return list(extract_html(body, source["article_xpath"])), None, []


def make_rows(source, blocks, lexicon):
    counter = 0
    page_range = source.get("focus_pdf_pages")
    first_heading = source.get("focus_after_heading", "").casefold()
    last_heading = source.get("focus_before_heading", "").casefold()
    inside_section = not first_heading
    section = None
    for index, block in enumerate(blocks, 1):
        if block.kind == "heading":
            section = {"text": block.text, "page": block.page, "block": index}
            heading = block.text.casefold()
            if first_heading and heading.startswith(first_heading):
                inside_section = True
            if last_heading and heading.startswith(last_heading):
                inside_section = False
            continue
        if block.kind not in {"paragraph", "bullet"}:
            continue
        focus = inside_section and (not page_range or page_range[0] <= block.page <= page_range[1])
        for text, unit in split_units(block.text):
            if len(LEXICAL_WORD.findall(text)) < 5:
                continue
            counter += 1
            hits = seed_hits(text, lexicon)
            yield {
                "id": f"{source['id']}_sent{counter:05d}",
                "doc_id": source["id"],
                "source_url": source.get("reference_url", source["url"]),
                "page": block.page,
                "block": index,
                "section": section,
                "extraction": block.method,
                "unit": unit,
                "text": text,
                "seed_hits": hits,
                "seed_labels": sorted({hit["label"] for hit in hits}),
                "in_focus": focus,
            }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, action="append",
                        help="source manifest; repeat to combine lists")
    parser.add_argument("--lexicon", type=Path, default=ROOT / "corpus/seed_lexicon.json")
    parser.add_argument("--output", type=Path, default=ROOT / "data/pilot")
    parser.add_argument("--relation-review", type=Path,
                        help="export accepted relation sentences from a manual review JSONL")
    parser.add_argument("--only", nargs="+", help="source IDs to fetch")
    parser.add_argument("--refresh", action="store_true", help="download again even if raw data is cached")
    parser.add_argument("--ocr", action="store_true", help="OCR scanned PDF pages using Tesseract vie+eng")
    parser.add_argument("--raw-only", action="store_true", help="archive and extract blocks without seed or relation filtering")
    args = parser.parse_args()
    if args.ocr and (not shutil.which("tesseract")):
        parser.error("--ocr requires Tesseract with vie and eng language data")

    manifests = args.manifest or [ROOT / "corpus/sources.json"]
    sources = [source for manifest in manifests
               for source in json.loads(manifest.read_text(encoding="utf-8"))]
    source_ids = [source["id"] for source in sources]
    if len(source_ids) != len(set(source_ids)):
        parser.error("source IDs must be unique")
    if any(not re.fullmatch(r"(?:durian|mango|pomelo)_doc\d{2,}", key) for key in source_ids):
        parser.error("source IDs must use durian_docNN, mango_docNN or pomelo_docNN")
    if args.only:
        if unknown := set(args.only) - set(source_ids):
            parser.error(f"unknown IDs: {', '.join(sorted(unknown))}")
        sources = [source for source in sources if source["id"] in args.only]
    if args.only and args.output == ROOT / "data/pilot":
        args.output = ROOT / "data/demo"

    if args.raw_only and args.relation_review:
        parser.error("--raw-only cannot be combined with --relation-review")
    lexicon = {} if args.raw_only else compile_lexicon(args.lexicon)
    fetcher = Fetcher()
    documents, sentences, candidates, skipped, errors = [], [], [], [], []
    hashes, seen_sentences = set(), set()
    for source in sources:
        doc_id = source["id"]
        try:
            body, metadata = get_document(source, args.output, fetcher, args.refresh)
            if metadata["sha256"] in hashes:
                raise ValueError("same file as an earlier source")
            blocks, pages, empty_pages = parse_document(source, body, args.ocr)
            rows = [] if args.raw_only else list(make_rows(source, blocks, lexicon))
            if not (blocks if args.raw_only else rows):
                raise ValueError("no extractable prose")
            write_jsonl(args.output / "processed" / doc_id / "blocks.jsonl",
                        [asdict(block) | {"block": index} for index, block in enumerate(blocks, 1)])
            sentences.extend(rows)
            hashes.add(metadata["sha256"])
            count_before = len(candidates)
            for row in rows:
                if row["in_focus"] and row["seed_hits"]:
                    key = normalized_key(row["text"])
                    if key not in seen_sentences:
                        seen_sentences.add(key)
                        candidates.append(row)
            documents.append(metadata | {
                "pages": pages, "pages_without_text": empty_pages,
                "units": len(rows), "candidates": len(candidates) - count_before,
            })
            if args.raw_only:
                print(f"{doc_id} OK {len(blocks)} blocks", flush=True)
            else:
                print(f"{doc_id} OK {len(rows)} units, {len(candidates) - count_before} candidates", flush=True)
        except RobotsDenied as error:
            skipped.append({"doc_id": doc_id, "url": source["url"], "reason": str(error)})
            print(f"{doc_id} SKIP {error}", file=sys.stderr, flush=True)
        except (OSError, ValueError, RuntimeError, KeyError, etree.LxmlError, subprocess.SubprocessError) as error:
            errors.append({"doc_id": doc_id, "url": source["url"], "error": str(error)})
            print(f"{doc_id} ERROR {error}", file=sys.stderr, flush=True)

    filtered_sentences = []
    seen_complete_sentences = set()
    for row in sentences:
        if row["unit"] != "sentence" or not row["in_focus"] or not row["seed_hits"]:
            continue
        key = normalized_key(row["text"])
        if key not in seen_complete_sentences:
            seen_complete_sentences.add(key)
            filtered_sentences.append(row)

    relation_rows = list(relation_candidates(filtered_sentences))
    if args.relation_review:
        try:
            verified = list(reviewed_relations(
                args.relation_review, relation_rows, {doc["id"] for doc in documents}
            ))
        except (OSError, ValueError, KeyError) as error:
            parser.error(str(error))
        write_jsonl(args.output / "relation_verified.jsonl", verified)
    report = {
        "requested_documents": len(sources),
        "successful_documents": len(documents),
        "skipped_documents": len(skipped),
        "total_units": len(sentences),
        "deduplicated_seed_candidates": len(candidates),
        "sentence_candidates": len(filtered_sentences),
        "same_sentence_all_three_hits": sum(
            len(row["seed_labels"]) == 3 for row in filtered_sentences
        ),
        "relation_review_candidates": len(relation_rows),
        "documents": documents,
        "skipped": skipped,
        "errors": errors,
    }
    if args.relation_review:
        report["verified_relation_sentences"] = len(verified)
    if not args.raw_only:
        write_jsonl(args.output / "sentences.jsonl", sentences)
        write_jsonl(args.output / "candidates.jsonl", candidates)
        write_jsonl(args.output / "filtered_sentences.jsonl", filtered_sentences)
        write_jsonl(args.output / "relation_candidates.jsonl", relation_rows)
    write_json(args.output / "report.json", report)
    print(json.dumps({key: value for key, value in report.items() if isinstance(value, int)}))
    return 1 if errors or not documents else 0


if __name__ == "__main__":
    sys.exit(main())
