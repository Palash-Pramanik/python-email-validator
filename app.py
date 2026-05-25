import re

def validate_email(email):

    pattern = r'^[a-zA-Z][a-zA-Z0-9._]*@[a-zA-Z0-9]+\.[a-zA-Z]{2,}$'

    if re.match(pattern, email):
        return True

    return False


email = input("Enter Email: ")

if validate_email(email):
    print("Valid Email ✅")
else:
    print("Invalid Email ❌")