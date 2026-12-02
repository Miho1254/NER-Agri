import unittest

from crawl import is_pdf, split_units
from raw_pilot import join_wrapped_pdf_lines, refinement_rejection


def block(number, text, bbox, page=1):
    return {"block": number, "text": text, "bbox": bbox, "kind": "paragraph", "page": page}


class WrappedPdfTest(unittest.TestCase):
    def test_joins_native_lines_and_preserves_sources(self):
        rows = [
            block(1, "Năng suất trung bình của cây", [20, 40, 270, 54]),
            block(2, "thay đổi theo mùa.", [20, 56, 180, 70]),
        ]
        row, = join_wrapped_pdf_lines(rows)
        self.assertEqual(row["text"], "Năng suất trung bình của cây thay đổi theo mùa.")
        self.assertEqual(row["source_blocks"], [1, 2])

    def test_separates_punctuation_columns_and_pages(self):
        rows = [
            block(1, "Xoài được trồng theo VietGAP.", [20, 40, 270, 54]),
            block(2, "Công việc tiếp theo", [20, 56, 270, 70]),
            block(3, "Chú thích bên phải", [170, 72, 270, 86]),
            block(4, "Nội dung ở trang sau", [170, 88, 270, 102], page=2),
        ]
        self.assertEqual([r["source_blocks"] for r in join_wrapped_pdf_lines(rows)],
                         [[1], [2], [3], [4]])


class RefinementTest(unittest.TestCase):
    def test_keeps_compact_strain_identifiers_in_sentences(self):
        text = "Chủng Tr.X2 và Tr.X3 cho kết quả tốt.Theo dõi thêm trong nhà lưới."
        self.assertEqual(list(split_units(text, refine_boundaries=True)), [
            ("Chủng Tr.X2 và Tr.X3 cho kết quả tốt.", "sentence"),
            ("Theo dõi thêm trong nhà lưới.", "sentence"),
        ])

    def test_keeps_author_citation_and_splits_after_vitamin(self):
        text = "Theo Tran et al. (2020), quả có vitamin C. Kết quả này lặp lại."
        self.assertEqual(list(split_units(text, refine_boundaries=True)), [
            ("Theo Tran et al. (2020), quả có vitamin C.", "sentence"),
            ("Kết quả này lặp lại.", "sentence"),
        ])

    def test_filters_table_and_encoding_errors_without_removing_prose(self):
        self.assertEqual(refinement_rejection("Bổ sung đạm 10 11 và lân 12 13."), "table_row_text")
        self.assertEqual(refinement_rejection("PhƢơng pháp thực hiện được mô tả bên dưới."),
                         "encoding_error")
        self.assertIsNone(refinement_rejection("Bón phân định kỳ 2 đến 3 lần mỗi năm."))

    def test_accepts_a_pdf_with_a_utf8_bom(self):
        self.assertTrue(is_pdf(b"\xef\xbb\xbf%PDF-1.7\n"))
        self.assertFalse(is_pdf(b"<!doctype html>%PDF-1.7"))


if __name__ == "__main__":
    unittest.main()
