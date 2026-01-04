import re

def check_password(password):
    
    if not (8 <= len(password) <= 12):
        res = "Invalid"
    elif not re.search("[a-z]", password):
        res = "Invalid"
    elif not re.search("[A-Z]", password):
        res = "Invalid"
    elif not re.search("[0-9]", password):
        res = "Invalid"
    elif not re.search("[$#@]", password):
        res = "Invalid"
    else:
        res = "Valid"
    
    return res

passwords = ["12$FGasEr9", "qwerty", "45Da#0"]

for p in passwords:
    result = check_password(p)  
    print(result)              