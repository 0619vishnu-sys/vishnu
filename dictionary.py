d = {"Name": "shivadu", "Class": "LKG", "place": "vizag", "Age": "gunta puku"}
print(d)

print(d["Age"])

d["batch no"] = 420
print(d)

print(d.keys())

for i in d:
    print(i)
for i, j in d.items():
        print(f"{i}:  {j}")
d["Name"] = "tepadu"
print(d)