s = {12,13,14,15,16,17,18,19,2,0}
print(s)

s.add(45)
print(s)

s.remove(0)
print(s)

for i in s:
    print(i)

s2 = frozenset({17,7,18,9999})
print(s2) # frozen set is immutable
