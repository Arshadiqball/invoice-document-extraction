import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import invoice_document_extraction as m
class InvoiceTests(unittest.TestCase):
    def test_a_matching_total_is_accepted(self):
        result = m.extract("Supplier: North\nDate: 2026-12-01\n- Widget | 2 | 10\n- Fee | 1 | 5\nTotal: 25")
        self.assertEqual(result["total"], 25)
        self.assertEqual(result["items"][0]["qty"], 2)

    def test_a_wrong_total_is_rejected(self):
        with self.assertRaises(ValueError):
            m.extract("Supplier: North\nDate: 2026-12-01\n- Widget | 2 | 10\nTotal: 15")

    def test_a_missing_supplier_is_rejected(self):
        with self.assertRaises(ValueError):
            m.extract("Date: 2026-12-01\n- Widget | 1 | 10\nTotal: 10")
