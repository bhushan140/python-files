#write a functions greet() that prints "hello, world"
def greet():
    print('hello world')

greet()

# write a functions add(a,b) that returns the sum of two numbers
def add(a,b):
    return a + b
print(add(33,199))

# write a function welcome(name) that prints "welcome,<name>!"

def welcome(name):
    print(f'Welcome,{name}!')
    return name

print(welcome('bhushan'))

#write a function square(n) that returns the square of a number

def square(n):
    return n**2
print(square(7))

#wrie a functio is_even(n) that return True if the number is even,otherwise false

def is_even(n):
    if n%2 == 0:
        return True
    else:
        return False
print(is_even(332))

#maxium of two numbers

def max_number(a=9,b=9):
    if a>b:
        print(f'{a} is the greater than {b}')
    else:
        print(f'{b} is the greater than {a}')
max_number(b=11)

#multiplication table

def table(n):
    
    for i in range(1,11):
        print(f"{n}x{i} = {n*i}")
    
table(8)

#square root finder
#write a function find_sqrt(n) that returns the square root of a number

def find_sqrt(n):
    return n**0.5
a=find_sqrt(3)
print(a)

#write a function string_length(s) that returns the length of a string

def string_length(s):
    return len(s)
a = string_length('python is powerfull language')
print(a)

#write a function greet_time(name,time) that prints "good<time>,<name>!"

def greet_time(name,time):
    print("good",time,name)
greet_time(time='morning',name='bhushan')

#write a function power_value(n) that returns both the square and cube of a number

def power_value(n):
    return n**2,n**3
print(power_value(4))

#write a function minutes_to_hours(minutes) that converts minutes into hours and minutes

def minutes_to_hours(minutes):
    hours = minutes //60
    remining_minutes = minutes%60
    sec = 33

    return hours,remining_minutes,sec
a = minutes_to_hours(2000)
print(f'{a[0]} hours,{a[1]} min,{a[2]} sec')

#write a function is_divsible(a,b) that returns True if 'a' is divisible by 'b',otherwise false

def is_divsible(a,b):
    if a%b == 0:
        return True
    else:
        return False
print(is_divsible(33,3))

#write a function sum_natural(n) that returns the sum of numbers from 1 to n.

def sum_natural(n):
    return n*(n+1)//2
print(sum_natural(33))

#write a function calculator_add(a,b) that returns the sum of two numbers

def calculator_add(a,b):
    return a+b
print(calculator_add(399,22))

# write a function is_leap(year) that returns true if the year is a leap year ,otherwise false
def is_leap(year):
    if year%400 == 0 or (year%4 == 0 and year%100 !=0):
        return True
    else:
        return False
a =2004
b = is_leap(a)
print(b)

# write a function average(a,b,c) that returns the average of three numbers

def average(a,b,c):
    return a+b+c//3
print(average(22,42,595))

# write a function check_sign(num) that prints 'positive','negative',or 'zero'

def check_sign(num):
    if num >0:
        return 'positive'
    elif num<0:
        print('negitive')
    else:
        print('nutral')
print(check_sign(2))

#greeting with default name
#write a function greet(name ="Gest") that print "hello ,<name>!"

def greet(name = "Guest"):
    print(f'hello,{name}!')
greet()

#convert days to weeks and days
def days_to_weeks(days):
    weeks = days//7
    reminin_days = days%7
    return weeks,reminin_days
print(days_to_weeks(345))

#write a function sum_digits(n) that returns the sum of digits of a number

def sum_digits(n):
    a = n
    sum = 0
    
    while a >0:
        sum +=a%10
        a = a//10
    return sum
print(sum_digits(12304))

#check voting eligibility
#write a function can_vote(age) that returns 'true' if age>=18,otherwise 'false'

def can_vote(age):
    if age>17:
        print('you can vote')
    else:
        print('you cant vote')
can_vote(20)

#write a function multiply(a,b) that returns the product of two numbers

def multiply(a,b):
    return a*b
print(multiply(22,2))

#convert kilometer to miles
def km_to_miles(km):
    miles = km*0.621
    return miles
print(km_to_miles(1))

#write a function is_uppercase(s) that returns true if the string is all uppercase, otherwise 'false'

def is_uppercase(s):
    if s.isupper():
        return True
    else:
        return False
print(is_uppercase('HI '))

# write a function fibonacci(n) that returns the first n Fibonacci numbers

def fibonacci(n):
    a,b = 0 , 1
    i = 1
    while i<n:
        print(a)
        a,b = b,a+b
        i+=1
fibonacci(10)

#write a function factorial(n) that returns the factorial of number using recursion

def factorial(n):
    if n<0:
        return 'factorial not defined for negative numbers'
    fact = 1
    for i in range(1,n+1):
        fact*=i
        
    return fact
print(factorial(6))

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n *factorial(n-1)
print(factorial(5))

#write a function is_prime(n) that returns 'true' if n is prime, otherwise 'false'

def is_prime(n):
    if n<= 1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            return False
        return True

print(is_prime(23))

#write a function is_palindrome(s) that cheks if a string is a palindrome

def is_palindrome(s):
    a = ""
    if s == s[::-1]:
        a+="palindrome"
    return a
print(is_palindrome('mom'))

#write a function count_vowels(s) that returns the number of vowels in a string

def count_vowels(s):
    count= 0
    for ch in s:
        if ch in 'aeiou':
            count+=1
    return count
a = 'python is powerfull language and easy to learn'

print(count_vowels(a))

#word frequency write a function word_frequency(text) that returns a dictionary with word counts

def word_frequency(text):
    text = text.lower()
    words = text.split()
    freq = {}

    for word in words:
        if word in freq:
            freq[word] +=1
        else:
            freq[word] =1
    return freq

a = 'python is is python is is is a a a'
print(word_frequency(a))

#write a function unique_elements(lst) that returns a list of unique elements

def unique_elements(lst):
    a= set(lst)
    return list(a)
print(unique_elements([1,22,3,3,3,2,5]))

#write a function max_in_list(lst) that returns the largest number in a list

def max_in_list(lst):
    a = lst
    large = a[0]
    for i in a:
        if i>large:
            large = i
    return large
a = [-88,399,200,999]
print(max_in_list(a))

#write a function sum_list(lst) that returns the sum of all elements in a list

def sum_list(lst):
    a = lst
    sum = 0
    for i in a:
        sum+=i
    return sum
a = [1,2,3]
print(sum_list(a))

#write a function calcualator(a,b,operation) that performs addition,subtraction,multiplication,or division based on the operation parameter

def calcualator(a,b,operation):
    if operation == '+':
        return a+b
    elif operation == '-':
        return a-b
    elif operation == '*':
        return a*b
    elif operation == '/':
        return a/b
print(calcualator(2,2,'-'))

#write a function is_armstrong(n) that checks if a number is an armstrong number

def is_armstring(n):
    a = str(n)
    power = len(a)
    sum = 0
    for i in a:
        sum = sum +int(i)**power
    if sum == int(a):
        print('armstrong')
    else:
        print('not armstrong')
    
is_armstring(9474)

#Anagram checker writa function is_anagram(s1,s2) that checks if two strings are anagrams

def is_anagram(s1,s2):
    s1 = s1.lower()
    s2 = s2.lower()

    s1 = s1.replace(' ','')
    s2 = s2.replace(' ','')

    return sorted(s1) == sorted(s2)

print(is_anagram('earth','heart '))

#variable length arguments
#example
def tupl(*args):
    print(args)
    total = 0
    for i in args:
        total+=int(i)
    return total
print(tupl(1,2,45,'32'))

#keyword arguments
#example
def key(**kwargs):
    a= kwargs
    for key,value in a.items():
        print(f'{key}:{value}')
        
key(a=0,c=3)

#comibination of both

def demo(*args,**kwargs):
    print('args',args)
    print('kvargs:', kwargs)
demo(1,2,3,name ='bhushan',city = 'bangluru')

#write a function sum_all(*args) that returns the sum of all numbers passed

def sum_all(*args):
    sum = 0
    for i in args:
        sum+=i
    return sum
print(sum_all(1,2,3))

#writa a function max_num(*args) that returns the largest number among the arguments

def max_num(*args):
    maxi = args[0]
    for i in args:
        if i>maxi:
            maxi = i
    return maxi
print(max_num(33,44,53,299))

#writa a function average(*args) that returns the average of all numbers passed

def average(*args):
    freq = len(args)
    sum = 0
    for i in args:
        sum+=i
    return sum/freq
print(average(22,36,33,20,80))

#write a function concat_strings(*args) that join all strings into one
def concat_string(*args):
   result = ''
   for s in args:
       result+=s
   return result
print(concat_string('hello',' ','world'))

#write a function multiply_all(*args) that multiplies all numbers together

def multiply_all(*args):
    pro = 1
    for i in args:
        pro*=i
    return pro
print(multiply_all(3,2,1))

#write a function student_info(**kwargs) that prints student details like name,age,grade

def student_info(**kwargs):
    for key,value in kwargs.items():
        print(f'{key}:{value}')
student_info(sname = 'bhushan',age = 22,grade ='c')

#write a function salay_details(**kwargs) that prints details like name,position, and salary

def salary_details(**kwargs):
    for key,value in kwargs.items():
        print(f'{key}:{value}')
salary_details(name='dhanush',position = 'python developer',sal = 50000)

#write a function car_specs(**kwargs) that prints car attributes like brand, model,year

def car_specs(**kwargs):
    for key,value in kwargs.items():
        print(f'{key}:{value}')
car_specs(
    brand = 'land rover',
    model = 'range rover',
    year = 2025
)

#flexible greeting
#write a function greet(**kwargs) that prints 'hello <name>,from <city>' if both are provided

def greet(**kwargs):
    if 'name' in kwargs and 'city' in kwargs:
        print(f'hello {kwargs['name']},from {kwargs['city']}')
    else:
        print('hello frind')
greet(name = 'bhushan',city = 'bangaluru')

#write a function cart_items(**kwargs) that prints items and their quantities

def cart_items(**kwargs):
    if not kwargs:
        print('your cart is empty')
        return
    print('shooping cart')
    for key,value in kwargs.items():
        print(f'{key}:{value}')
cart_items(apple = 3,choclate = 5)

#write a function calculator(*args,**kwargs) that performs operations (sum,product,average) based on a keyword argument operations

def calculator(*args, **kwargs):
    # Handle empty input
    if not args:
        return "No numbers provided"
    
    # Get the operation keyword (default to 'sum')
    operation = kwargs.get("operation", "sum")
    
    if operation == "sum":
        return sum(args)
    
    elif operation == "product":
        result = 1
        for num in args:
            result *= num
        return result
    
    elif operation == "average":
        return sum(args) / len(args)
    
    else:
        return f"Unknown operation: {operation}"

print(calculator(1,2,3,operation = 'average'))

#write a function log_event(*args,**kwargs) that prints event messages (*args) and metadata(**kwargs)

def log_event(*args,**kwargs):
    if args:
        print('event message:')
        for msg in args:
            print(f'-{msg}')
    else:
        print('no event messages provided')

    if kwargs:
        print('\nMetadata:')
        for key,value in kwargs.items():
            print(f'{key}:{value}')
    else:
        print('\n no metadata provided')
log_event('user logged in','clicked dashboard',user = 'bhushan')
