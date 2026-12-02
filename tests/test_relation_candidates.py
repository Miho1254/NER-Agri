import unittest
from pathlib import Path

from crawl import compile_lexicon, make_rows, relation_candidates, Block


class RelationCandidateTest(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parents[1]
        self.lexicon = compile_lexicon(root / "corpus/seed_lexicon.json")

    def candidates(self, *blocks):
        rows = make_rows({"id": "durian_doc99", "url": "https://example.org"},
                         blocks, self.lexicon)
        return list(relation_candidates(row for row in rows if row["unit"] == "sentence"))

    def test_native_sentence_with_decimal_and_scientific_abbreviation(self):
        text = "Bio-VAAS.1 giúp kiểm soát Phytophthora spp. trên sầu riêng với hiệu lực 71,5%."
        row, = self.candidates(Block(text, "paragraph", 3))
        self.assertEqual(row["text"], text)
        self.assertEqual(row["page"], 3)

    def test_entities_in_adjacent_sentences_do_not_combine(self):
        text = "Rệp sáp gây hại trên sầu riêng. Người trồng sử dụng dầu khoáng."
        self.assertEqual(self.candidates(Block(text, "paragraph")), [])

    def test_entities_in_heading_do_not_supply_missing_crop(self):
        blocks = [Block("Quản lý dịch hại trên cây sầu riêng", "heading", 2),
                  Block("Sử dụng dầu khoáng để phòng trừ rệp sáp.", "bullet", 2)]
        self.assertEqual(self.candidates(*blocks), [])

    def test_caption_and_table_are_not_sentences(self):
        text = "Dầu khoáng được dùng để phòng trừ rệp sáp trên sầu riêng."
        blocks = [Block("Hình 2. " + text, "caption", 1), Block(text, "table", 2)]
        self.assertEqual(self.candidates(*blocks), [])


if __name__ == "__main__":
    unittest.main()
