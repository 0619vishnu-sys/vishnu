n = input('enter the number')
even = 0
odd = 0
for i in n:
    if int(i)%2==0:
       even = even + int(i)
    else:
        odd = odd + int(i) 
print(even,odd)
