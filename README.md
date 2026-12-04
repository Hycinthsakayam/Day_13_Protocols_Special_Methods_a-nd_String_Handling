# Day 13 – Protocols, Special Methods and String Handling

This day had three different mini-tasks, so I kept them in separate folders. I tried to make each example show the concept in the scenario rather than just defining a class and leaving it unused.

## What I worked on

### Set 1 – Customer Master De-duplication
Customers are compared using a cleaned-up email address. The program shows why `__eq__` and `__hash__` need to use the same identity value, compares a frozen dataclass with a NamedTuple, masks phone numbers and sends a message through two classes that satisfy the same Protocol.

### Set 2 – Invoice Text Formatter
This one builds 1,000 text lines using both `+=` and `join()`, then prints a formatted invoice. It also uses `__str__`, `__repr__`, a triple-quoted f-string template, `Final` for the tax rate and a small Printable Protocol example.

### Set 3 – Attendance Report Generator
Learner and Course objects can be dictionary keys. Attendance lines are parsed and checked, malformed records are reported without stopping the complete report, and a frozen dataclass is used for an attendance record.

## Folder contents

Each set has:
- `main.py` – the program
- `output.txt` – console output from running the program
- `NOTES.md` – a short explanation of the concepts
- `test_cases.md` – a few checks to try

## Run a set

Open the set's folder in a terminal and run:

```bash
python main.py
```

The invoice timing numbers can change from one machine/run to another. Also, `typing.Final` is checked by a static type checker; Python does not block reassignment at runtime.

## Concepts covered

Protocols · `__eq__` · `__hash__` · `__repr__` · `__str__` · dataclasses · NamedTuple · class methods · static methods · `typing.Final` · string formatting · parsing · immutability
