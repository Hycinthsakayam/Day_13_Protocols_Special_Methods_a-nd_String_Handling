# Notes

The email is the identity key here, so it is stripped and case-folded before comparing customers. Both `__eq__` and `__hash__` use that same normalised email. Equal objects must have equal hashes for sets and dictionaries to work reliably.

The frozen dataclass and `NamedTuple` are immutable record options. The shallow `getsizeof` values are only a small memory illustration, not a complete measurement of everything referenced by each object.

`Notifier` is a protocol. Email and SMS classes satisfy it by implementing `send()`; neither needs to inherit from the protocol. `from_csv_line()` is an alternative constructor and `valid_email()` is a static helper.

Strings cannot be changed in place. Methods such as `strip()` and `casefold()` return new strings.
