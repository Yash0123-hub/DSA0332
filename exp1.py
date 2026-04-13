import re

text = "Call me at 9876543210"

# search pattern
result = re.search(r"\d{10}", text)

if result:
    print("Found:", result.group())