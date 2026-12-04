# Checks to try

- Both string-building approaches should contain 1,000 lines.
- Invoice columns should align and use comma separators.
- The tax and final amount should match the 18% calculation.
- `str()` should be readable and `repr()` should show constructor-style detail.
- Invoice, PlainNote and Receipt should all provide `render()`.
- A static type checker should flag reassignment of `TAX_RATE`.
