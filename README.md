# Invoice and Document Extraction

An invoice extractor for text you already copied or OCR'd. The total is accepted only when it equals the line items.

Read a text invoice into supplier, date, line items, and a total that must match the lines.

## Features

- Supplier, date, and total are labeled lines.
- A line item is name, quantity, and price.
- The sum of quantity times price must match the total.
- A mismatch is rejected.

## Quick start

```bash
python invoice_document_extraction.py
python test_invoice_document_extraction.py
```

## Example

```python
from invoice_document_extraction import extract
print(extract('Supplier: North\nDate: 2026-12-01\n- Widget | 2 | 10\nTotal: 20')['total'])
```

## How it fits together

This checks the arithmetic a person would check before posting a bill. It does not guess a supplier from a logo. The input is text, so a scan has to be read first.

## Limits

This does not call a vision model. Pair it with your OCR output, then keep the total check.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
