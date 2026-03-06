
import re
text = input()
s = input()
b = input()
match = re.sub(s, b, text)
print(match)