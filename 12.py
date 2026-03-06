import re

text = input()
digits = re.findall(r'\d{2,}', text)
print(" ".join(digits))