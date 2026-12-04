# Checks to try

- Same email with different letter case should be treated as the same customer.
- Different emails should remain separate.
- Equal customers must have equal hashes.
- Updating either immutable record should raise an exception.
- Both notifier classes should work through their shared `send()` interface.
- Phone output should reveal only the last four digits.
