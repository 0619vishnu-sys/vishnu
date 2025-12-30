#string is collection of characters
a = 'vamsi'
print(a)
print(a[3])
print(a[-3])
#string can not be modified
print(len(a))
n = 'parul'
p = 'naca++'
m = p+n
print(m)
for i in m:
    print(i,end=' ')
print('r' in n)
print(r'\n')
name = input('enter your name: ')
print('hi {}'.format(name))