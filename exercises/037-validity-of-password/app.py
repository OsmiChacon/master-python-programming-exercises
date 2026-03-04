# Your code here
import re

def valid_password(password):
    if not (6 <= len(password) <= 12):
        return "Invalid password. Please try again"
    
    has_lower = re.search("[a-z]", password)
    has_upper = re.search("[A-Z]", password)
    has_number = re.search("[0-9]", password)
    has_special = re.search("[$#@]", password)

    if has_lower and has_upper and has_number and has_special:
        return "Valid password"
    else:
        return "Invalid password. Please try again"

print(valid_password("ABd1234@1"))