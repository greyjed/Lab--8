import re

def process_emails():
    data = open('input7742.txt', 'r').read()
    pattern = r'(\w+)@(\w+)'
    results = re.findall(pattern, data)
    print(results)

process_emails()