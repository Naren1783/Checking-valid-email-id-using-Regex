import re

def is_valid_email(email):
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    if re.match(pattern, email):
        return True
    else:
        return False

print(is_valid_email("test@example.com")) 
print(is_valid_email("invalid-email")) 