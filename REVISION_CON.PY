#BASIC CONTITION
# take a number as input and print whether it is positive,negative or zero

numb = 27
if numb>0:
    print(f'{numb} is positive')
elif numb<0:
    print(f'{numb} is negative')
else:
    print(f'{numb} is zero')

#check if a number is even or odd using if-else

number = 21
if number %2 == 0:
    print('even')
else:
    print('odd')

# take a string input and check if it starts with a vowel

string ='a for apple'
vowle = 'aeiou'
if string[0] in vowle:
    print('string starts with vowel')
else:
    print('string starts with constan')

# write a program to check if a year is a leap year 

year = 2024
if year%4 == 0 and(year%400 == 0 or year%100 != 0):
    print(f'{year} is leap year')
else:
    print(f'{year} is not a leap year')

#nested conditions

marks = 83
if marks >= 90:
    print('A grade')
elif 75<=marks<90:
        print('B grade')
elif 60<=marks<75:
    print('C grade')
elif marks<60:
    print('D grade')
else:
    print('fali')

# check if a number is divisible by both 3 and 5

nub = 15
if nub %3 == 0:
    if nub%5 == 0:
        print('divisble by both 3 and 5')
    else:
        print('divisble by 3 only')
else:
    print('not divisble by 3 and 5')

# check the person is eligible to vote

age = 19
citizen = 'Indian'
if age >= 18:
    if citizen == 'Indian':
        print('your eligibel to vote')
    else:
        print(f'{citizen}. You should be Indian')
else:
    print('not eligible')

# multiple conditions
# take a number and print
numb = 199
if numb<10:
    print('small')
elif numb>=10:
    if numb<100:
        print('medium')
    elif numb>=100:
       print('large')

#take a character and check if it is :
char = '3'
if char.isupper():
    print('upper')
elif char.islower():
    print('lower')
elif char.isdigit():
    print('digit')
elif char.isalpha():
    print('alpha')
else:
    print('special character')

#boolean logic
#check if a number is between 10 and 50 using 'and'

cnum = 23
if cnum >=10 and cnum<=50:
    print('True')
else:
    print('False')

# writa a program to validate a password:
password = 'h1a3bh058a4'
if len(password)>8:
    if password.isalnum():
        print('valid')
    else:
        print('this contain only alpha')
else:
    print('to short')

# build a cli tool that asks for temperature and prints
# cold ,warm,hot
temp = 20
if temp<15:
    print('cold')
elif 15<=temp<=25:
    print('worm')
elif temp>25:
    print('hot')

# take three numbers and print the largest using nested if
a = 130
b =20
c =1000
if a>b:
    if a>c:
        print(f'{a} is greater')
    else:
        print(f'{c} is grater')
elif b>a:
    if b>c:
       print(f'{b} is greater')
    else:
        print(f'{c} is greater')