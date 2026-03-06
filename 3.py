import re

s = input()
sub = input()

a = 0
for i in re.findall(sub, s):
    a += 1

print(a)