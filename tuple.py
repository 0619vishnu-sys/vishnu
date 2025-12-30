t = (1,2,3,4,5)
print(t) #in tuple we cant modify once created

y = list(t)
print(y)
y.append(19)
print(y)

t = tuple(y)
print(t)

t2 = (9,8,7,7,7)
t += t2
print(t)

for i in t:
    print(i,end=' ')

f3=("apple","mango","pineapple")#packing
(apple,mango,pineapple) =f3
print("apple")
print("mango")
print("pineapple")

print(t.count(7))

print(t.index(9))