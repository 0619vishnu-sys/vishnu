lst = [4,5,6,7,8]
print(lst)
lst.append(45)
print(lst)
lst2 = [7,32,18]
lst.extend(lst2)
print(lst)

lst.pop()
print(lst)
lst.insert(3,99)
print(lst)

lst3= lst + lst2
print(lst)

lst.clear()
print(lst)

del lst2
print(lst3)

