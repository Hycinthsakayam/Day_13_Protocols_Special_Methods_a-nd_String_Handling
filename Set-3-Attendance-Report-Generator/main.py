from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Learner:
    learner_id: str
    name: str
    def __post_init__(self):
        if not self.valid_id(self.learner_id): raise ValueError(f"Invalid learner ID: {self.learner_id}")
    def __eq__(self, other):
        if not isinstance(other, Learner): return NotImplemented
        return self.learner_id == other.learner_id
    def __hash__(self): return hash(self.learner_id)
    @staticmethod
    def valid_id(learner_id): return learner_id.startswith("L") and learner_id[1:].isdigit()
    @classmethod
    def from_dict(cls, data): return cls(data["learner_id"], data["name"])

@dataclass(frozen=True)
class Course:
    course_code: str
    title: str
    def __eq__(self, other):
        if not isinstance(other, Course): return NotImplemented
        return self.course_code == other.course_code
    def __hash__(self): return hash(self.course_code)

@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    course_code: str
    attended: int
    total: int
    session_date: date
    @property
    def percentage(self): return self.attended / self.total * 100 if self.total else 0.0

def parse_line(line):
    parts = line.strip().split("|")
    if len(parts) != 4: raise ValueError("expected 4 fields separated by |")
    learner_id, course_code, day, status = parts
    if not Learner.valid_id(learner_id): raise ValueError("learner ID must look like L101")
    if not course_code.strip() or status not in {"P", "A"}: raise ValueError("course code or attendance status is invalid")
    try: parsed_date = date.fromisoformat(day)
    except ValueError as exc: raise ValueError("date must use YYYY-MM-DD") from exc
    return learner_id, course_code, parsed_date, status

learners = [Learner.from_dict({"learner_id": "L101", "name": "Asha"}),
            Learner.from_dict({"learner_id": "L102", "name": "Bharat"}),
            Learner.from_dict({"learner_id": "L103", "name": "Charan"})]
courses = [Course("PY101", "Python Foundations"), Course("DB201", "Database Basics")]
raw_lines = ["L101|Asha|2026-12-01|P", "L102|Bharat|2026-12-01|P",
             "L103|Charan|2026-12-01|A", "L101|Asha|2026-12-02|P",
             "L102|Bharat|2026-12-02|A", "L103|Charan|2026-12-02|P",
             "L10X|Wrong ID|2026-12-02|P", "L104|Missing field", "L101|Asha|not-a-date|P"]
valid_rows, errors = [], []
for number, line in enumerate(raw_lines, 1):
    try: valid_rows.append(parse_line(line))
    except ValueError as exc: errors.append((number, str(exc), line))

summary = {}
for learner in learners:
    rows = [row for row in valid_rows if row[0] == learner.learner_id]
    present = sum(row[3] == "P" for row in rows)
    summary[learner.learner_id] = (learner, present, len(rows))

print("TRAINING ATTENDANCE REPORT")
print("=" * 68)
print(f"{'Learner':^12} {'Learner name':<16} {'Sessions':>10} {'Present':>9} {'Attendance':>12}")
print("-" * 68)
for learner_id, (learner, present, total) in summary.items():
    pct = present / total * 100 if total else 0
    print(f"{learner_id:^12} {learner.name:<16} {total:>10} {present:>9} {pct:>11.1f}%")
print("-" * 68)
print(f"Valid lines: {len(valid_rows)} | Malformed lines: {len(errors)}")
print("\nMALFORMED INPUTS")
for number, reason, line in errors: print(f"Line {number}: {reason} -> {line}")
print("\nDICTIONARY KEY CHECK")
learner_lookup = {learner: learner.name for learner in learners}
course_lookup = {course: course.title for course in courses}
print("Learner keys:", len(learner_lookup), "| Course keys:", len(course_lookup))
print("Learner ID L101 valid:", Learner.valid_id("L101"))
record = AttendanceRecord("L101", "PY101", 2, 2, date(2026, 12, 2))
print("Frozen attendance record:", record)
try: record.attended = 1
except Exception as exc: print("Frozen record update:", type(exc).__name__)
