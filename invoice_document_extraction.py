"""Extract invoice fields and reject a total that does not match."""
from __future__ import annotations

def extract(text: str) -> dict:
    supplier = date = None
    total = None
    items = []
    for raw in text.splitlines():
        line = raw.strip()
        lower = line.lower()
        if lower.startswith("supplier:"):
            supplier = line.split(":", 1)[1].strip()
        elif lower.startswith("date:"):
            date = line.split(":", 1)[1].strip()
        elif lower.startswith("total:"):
            total = float(line.split(":", 1)[1].strip())
        elif line.startswith("- "):
            name, qty, price = [part.strip() for part in line[2:].split("|")]
            items.append({"name": name, "qty": float(qty), "price": float(price)})
    if not supplier or not date or total is None or not items:
        raise ValueError("supplier, date, total, and at least one line are required")
    summed = round(sum(item["qty"] * item["price"] for item in items), 2)
    if round(total, 2) != summed:
        raise ValueError("total does not match the line items")
    return {"supplier": supplier, "date": date, "items": items, "total": round(total, 2)}

def main() -> None:
    print(extract("Supplier: North\nDate: 2026-12-01\n- Widget | 2 | 10\nTotal: 20")["supplier"])

if __name__ == "__main__":
    main()
