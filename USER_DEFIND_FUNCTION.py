#funtions

def greet():
    print('hello world')
greet()
greet()
greet()

def wish():
    print('good moring')
wish()
print('have a good day')

#parameters and arguments

def sum(a,b):
    c = a+b
    print(c)
sum(15,10)

def add(a,b,c):
    print(a+b+c)
    
add(10,30,20)

#return

def add(a,b):
    c=a+b
    return c
resl =add(10,100)
print(resl)

def sum(a,b):
    c =a+b
    return 
print(sum(1,3))

def diff(a,b):
    c=(a-b)
    return c
    print('hello')
c=diff(39,40)
print(c)
greet()

#types of user defind function
#without argument and without result

def greet():
    print('hello python')
greet()
e=c+1

def sum():
    a =10
    b = 20
    print(a+b)
sum()

#with argument without return 

def greeting(name):
    print(f'hello {name}')
greeting('bhushan')

def sub(a,b):
    print(a-b)
sub(30,19)

# without argument with return value

def add():
    a ,b =9,10
    return(a+b)
print(add())

def mul():
    a,b =1,2
    return(a*b)
print(mul())


# with arrgument and with return
# fully dynamic functions

def add(a,b):
    return(a+b)
print(add(3,4))

def div(a,b):
    return(a/b)
print(div(2,4))

# to swap 2 variable without using third variable

def swap():
    a = 10
    b = 20
    a = a+b
    b = a-b
    a = a-b
    print(f'after swapint a :{a},b:{b}')
swap()

def swap(a,b):
    a,b =b,a
    print(f'after swap a :{a},b:{b}')
swap(30,40)

#to swap using third variable

def swap():
    a = 10
    b = 20
    temp = a
    a= b
    b =temp
    print(f'a: {a},b :{b}')
swap()

def swap():
    a =10
    b =20
    print(f'a:{b},b:{a}')
swap()

#types of arrguments
#psitional arrguments


def add(a,b):
    return(a+b)
print(add(20,10))

#keyword arrguments

def greetin(name,message):
    print(f'hello {name},{message}')
    
greetin(message='good morning',name='bhushan')

#default argument

def add(a=0,b=0):
    return (a+b)
c = 40+add()
print(c)

#verable length argument

def num(*a):
    print(a)
num(10)
num(20,30,40)

def num(a=6,*b):
    print(a,b)
num(100,344,55)

def num(*a,b):
    print(a,b)
num(199,399,454,0,b=6)

#key verable length argument

def num(**key):
    print(key)
num(name = 'bhushan',age = 22)

def student_info(**kwarge):
    for key in kwarge:
        print(key,':')
student_info(name = 'bhushan',age =22)

#ex for (positional,keyword,variable length arg,keyword length arg)

def emp(ename,sal,*loc,**others):
    print(f'name of the employe: {ename}')
    print(f'salary of the employe:{sal}')
    print(f'loctions of the employe:{loc}')
    print(f'other detials of the employe:{others}')
emp('smith',800,'banglore','hyderba',age = 32,numb = 2233445566)

# nested function

def outer():
    print('outer function')
    def inner():
        print('inner function')
    inner()
    def inner2():
        print('inner 2')
    inner2()
outer()
