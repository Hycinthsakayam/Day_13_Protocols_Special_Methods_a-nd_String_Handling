from typing import Final, Protocol
from time import perf_counter

TAX_RATE: Final[float] = 0.18
CURRENCY = "₹"

class Printable(Protocol):
    def render(self) -> str: ...

class InvoiceLine:
    def __init__(self, description, quantity, unit_price):
        self.description, self.quantity, self.unit_price = description, quantity, unit_price
    def __str__(self):
        return f"{self.description}: {self.quantity} x {CURRENCY}{self.unit_price:,.2f}"
    def __repr__(self):
        return f"InvoiceLine(description={self.description!r}, quantity={self.quantity!r}, unit_price={self.unit_price!r})"

class Invoice:
    def __init__(self, invoice_no, customer, lines):
        self.invoice_no, self.customer, self.lines = invoice_no, customer, lines
    def __str__(self): return f"Invoice {self.invoice_no} for {self.customer}"
    def __repr__(self):
        return f"Invoice(invoice_no={self.invoice_no!r}, customer={self.customer!r}, lines={self.lines!r})"
    def render(self):
        rows = "\n".join(
            f"{line.description:<24} {line.quantity:>4} {line.unit_price:>12,.2f} {line.quantity * line.unit_price:>14,.2f}"
            for line in self.lines)
        subtotal = sum(line.quantity * line.unit_price for line in self.lines)
        tax, total = subtotal * TAX_RATE, subtotal * (1 + TAX_RATE)
        return f"""INVOICE {self.invoice_no}
Customer: {self.customer}
{'-' * 64}
{'Item':<24} {'Qty':>4} {'Unit price':>12} {'Line total':>14}
{'-' * 64}
{rows}
{'-' * 64}
{'Subtotal':>48} {CURRENCY}{subtotal:,.2f}
{f'GST ({TAX_RATE:.0%})':>48} {CURRENCY}{tax:,.2f}
{'Amount due':>48} {CURRENCY}{total:,.2f}"""

class PlainNote:
    def __init__(self, text): self.text = text
    def render(self): return f"NOTE: {self.text}"

class Receipt:
    def __init__(self, number, amount): self.number, self.amount = number, amount
    def render(self): return f"Receipt {self.number}: {CURRENCY}{self.amount:,.2f} received"

items = [f"Line item {i:04d}" for i in range(1, 1001)]
start = perf_counter()
joined_with_plus = ""
for item in items: joined_with_plus += item + "\n"
plus_time = perf_counter() - start
start = perf_counter()
joined_with_join = "\n".join(items)
join_time = perf_counter() - start
print("STRING BUILD TIMING (1,000 LINES)")
print(f"+= loop : {plus_time:.6f} seconds")
print(f"join()  : {join_time:.6f} seconds")
print("Same line count:", joined_with_plus.count("\n") == len(joined_with_join.split("\n")))

invoice = Invoice("INV-2026-041", "Northwind Traders", [
    InvoiceLine("Cloud subscription", 3, 1250.00),
    InvoiceLine("Support package", 1, 2800.00),
    InvoiceLine("Data migration", 2, 1750.00)])
print("\nFORMATTED INVOICE")
print(invoice.render())
print("\nDUNDER METHOD CHECK")
print("str(invoice):", str(invoice))
print("repr(invoice):", repr(invoice))
print("str(line):", str(invoice.lines[0]))
print("repr(line):", repr(invoice.lines[0]))
print("\nPRINTABLE PROTOCOL")
for document in (invoice, PlainNote("Payment due within 15 days"), Receipt("R-100", 900.00)):
    print(document.render())
print("\nTYPING.FINAL")
print("TAX_RATE:", TAX_RATE)
print("TAX_RATE is annotated Final; a type checker flags reassignment.")
# Uncommenting TAX_RATE = 0.20 should produce a static type-checker error.
