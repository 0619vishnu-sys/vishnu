'''
#conditional statement 
age = int(input('enter the age'))
if(age>=18):
    print('your eligible')
else:
    print('not eligible' )
    '''
marks = int(input('Enter your marks: '))
if(marks>=85):
    print('grade: a')
elif(marks<85 and marks>=75):
    print('grade: b')
elif(marks<75 and marks>=65):
    print('grade: c')
else:
    print('fail')
