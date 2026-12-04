from dataclasses import dataclass
from typing import NamedTuple, Protocol
import sys

def normalise_email(email: str) -> str:
    return email.strip().casefold()

class Customer:
    def __init__(self, name, email, phone):
        self.name, self.email, self.phone = name.strip(), normalise_email(email), phone.strip()
    def __eq__(self, other):
        if not isinstance(other, Customer): return NotImplemented
        return self.email == other.email
    def __hash__(self): return hash(self.email)
    def __repr__(self): return f"Customer(name={self.name!r}, email={self.email!r})"
    def __str__(self): return f"{self.name} <{self.email}>"
    @classmethod
    def from_csv_line(cls, line):
        name, email, phone = (part.strip() for part in line.split(","))
        return cls(name, email, phone)
    @staticmethod
    def valid_email(email):
        return "@" in email and "." in email.rsplit("@", 1)[-1]
    def clean_name(self): return " ".join(self.name.split()).title()
    def masked_phone(self):
        digits = "".join(ch for ch in self.phone if ch.isdigit())
        return "*" * max(0, len(digits)-4) + digits[-4:]

@dataclass(frozen=True)
class CustomerRecord:
    name: str
    email: str
    phone: str
    def __post_init__(self): object.__setattr__(self, "email", normalise_email(self.email))

class CustomerTuple(NamedTuple):
    name: str
    email: str
    phone: str

class Notifier(Protocol):
    def send(self, message: str) -> str: ...

class EmailNotifier:
    def send(self, message): return f"Email sent: {message}"

class SmsNotifier:
    def send(self, message): return f"SMS sent: {message}"

raw = ["Asha, ASHA@example.com, 9876543210", "Bala, bala@example.com, 9123456780",
       "Asha R, asha@EXAMPLE.com, 9000011111", "Charan, charan@example.com, 9988776655"]
customers = [Customer.from_csv_line(line) for line in raw]
unique_customers = list(dict.fromkeys(customers))
print("CUSTOMER MASTER CLEANUP")
print(f"Records received : {len(customers)}")
print(f"Unique customers : {len(unique_customers)}")
for customer in unique_customers: print(f"- {customer} | phone: {customer.masked_phone()}")
print("\nSPECIAL METHOD CHECK")
print("Duplicate objects equal:", customers[0] == customers[2])
print("Duplicate hashes equal:", hash(customers[0]) == hash(customers[2]))
print("Unique set size:", len(set(customers)))
print("String form:", str(customers[0]))
print("Cleaned name:", customers[0].clean_name())
print("Valid email:", Customer.valid_email(customers[0].email))
print("\nRECORD TYPE COMPARISON")
record = CustomerRecord("Asha", "ASHA@example.com", "9876543210")
tuple_record = CustomerTuple("Asha", "asha@example.com", "9876543210")
print("Dataclass:", record)
print("NamedTuple:", tuple_record)
print("Both immutable: frozen dataclass and NamedTuple")
print("Approx. shallow size (bytes):", sys.getsizeof(record), "and", sys.getsizeof(tuple_record))
try: record.name = "Changed"
except Exception as exc: print("Frozen dataclass update:", type(exc).__name__)
try: tuple_record.name = "Changed"
except Exception as exc: print("NamedTuple update:", type(exc).__name__)
print("\nNOTIFICATIONS")
for notifier in (EmailNotifier(), SmsNotifier()): print(notifier.send("Your customer record is ready"))
