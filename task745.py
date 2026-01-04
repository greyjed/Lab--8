import os

files = os.listdir('.')

for item in files:
    if os.path.isfile(item):
        print(item)