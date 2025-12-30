x,n = input('enter the values').split()
x = int(x)
n = int(n)
ans = 1
for i in range(n):
    ans = ans*x
print(ans)