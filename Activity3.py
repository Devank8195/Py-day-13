def add(x,y):
    return x+y
def multiplication(x,y):
    return x*y
def devision(x,y):
    return x/y
def subtraction(x,y):
    return x-y
print('please select the opreation,a:add,b:subtract,c:divide,d:multiplication')
choice=input('please enter choice(a/b/c/d)')
num1=int(input('please enter the first number: '))
num2=int(input('please enter the second number: '))
if choice=='a':
    print(num1,' + ',num2,' = ',add(num1,num2))
elif choice=='b':
    print(num1,' - ',num2,' = ',subtraction(num1,num2))
elif choice=='c':
    print(num1,' / ',num2,' = ',devision(num1,num2))
elif choice=='d':
     print(num1,' * ',num2,' = ',multiplication(num1,num2))
else:
    print('this is an invalid input')