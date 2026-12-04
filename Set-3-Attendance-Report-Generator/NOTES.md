# Notes

`Learner` and `Course` use their IDs/codes as identity, so equal objects also return equal hashes and can be dictionary keys. `AttendanceRecord` is a frozen dataclass; attempting to change a field raises an error.

The parser expects four pipe-separated fields in the form `L101|Asha|2024-03-01|P`. It checks the learner ID, course code, attendance flag and ISO date. Invalid lines are collected with their line numbers instead of stopping the whole report.

`Learner.valid_id()` is a static helper because it does not need an existing learner. `Learner.from_dict()` is a class method that constructs the class from a dictionary. The report uses centred headings, left/right alignment, padding and percentage formatting.
