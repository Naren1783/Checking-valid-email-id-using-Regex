# 📧 Checking Valid Email ID using Regex

A tiny Python script that checks whether a string looks like a valid email address, using a regular expression. Built as part of a **100 Days of Code** challenge (Day 7). 🛡️

## What it does

The script defines a single function, `is_valid_email(email)`, which returns `True` if the input string matches a standard email pattern and `False` otherwise.

```python
import re

def is_valid_email(email):
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    if re.match(pattern, email):
        return True
    else:
        return False

print(is_valid_email("test@example.com"))   # True
print(is_valid_email("invalid-email"))      # False
```

### How the pattern works

| Part | Meaning |
|---|---|
| `[a-zA-Z0-9._%+-]+` | One or more letters, digits, or the symbols `. _ % + -` (the local part, before the `@`) |
| `@` | A literal `@` symbol |
| `[a-zA-Z0-9.-]+` | One or more letters, digits, dots, or hyphens (the domain name) |
| `\.[a-zA-Z]{2,}` | A literal dot followed by two or more letters (the top-level domain, e.g. `.com`, `.org`) |

## Getting started

### Prerequisites
- Python 3.x (no external packages needed — `re` is part of the standard library)

### Run it

```bash
git clone https://github.com/Naren0316/Checking-valid-email-id-using-Regex.git
cd Checking-valid-email-id-using-Regex
python "Checking Email using Regex.py"
```

**Expected output:**
```
True
False
```

### Try your own input

```python
from_your_script import is_valid_email  # or paste the function directly

print(is_valid_email("your.email@domain.com"))
```

## Example results

| Input | Result |
|---|---|
| `test@example.com` | ✅ `True` |
| `invalid-email` | ❌ `False` |
| `user.name+tag@sub.domain.co` | ✅ `True` |
| `@missinglocalpart.com` | ❌ `False` |

## Limitations

This uses `re.match`, which only anchors at the **start** of the string — it doesn't require the pattern to match the entire string, so trailing invalid characters after a valid-looking prefix can still pass. It's also a simplified pattern rather than a full RFC 5322-compliant validator (real email grammar allows quoted strings, comments, and other edge cases this pattern doesn't cover). For production use, consider:
- Anchoring the pattern with `^` and `$` (or using `re.fullmatch`)
- A dedicated library like [`email-validator`](https://pypi.org/project/email-validator/) for stricter, spec-compliant checks

## License

No license specified yet — consider adding one (e.g. MIT) if you'd like others to freely reuse this code.
