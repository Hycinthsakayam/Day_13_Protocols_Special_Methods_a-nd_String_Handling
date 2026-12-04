# Checks to try

- Equal Learner IDs should work as dictionary keys.
- Course codes should determine Course equality and hashing.
- Valid attendance lines should be parsed into structured values.
- Wrong IDs, missing fields and invalid dates should be reported as malformed.
- Attendance percentages should be calculated from present / total sessions.
- Changing a frozen AttendanceRecord field should raise an exception.
- `Learner.valid_id()` and `Learner.from_dict()` should validate and construct records.
