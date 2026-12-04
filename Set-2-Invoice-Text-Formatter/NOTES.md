# Notes

The `+=` loop and `join()` both build the same 1,000-line text. `join()` is generally the better fit when the pieces already exist as an iterable. Timings vary by machine and run, so the program measures them instead of claiming a fixed winner time.

`Invoice` and `InvoiceLine` use `__str__` for a readable display and `__repr__` for developer-oriented detail. The invoice uses an f-string inside a triple-quoted template. `TAX_RATE: Final` tells static type checkers that reassignment is not allowed; Python itself does not enforce it at runtime.

`Printable` is a protocol. `Invoice`, `PlainNote` and `Receipt` are unrelated classes, but each has `render()`, so each can be used where a Printable is expected.
