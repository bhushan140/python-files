# operators
#what does a%b return when a = -7 and b = 3

print(-7%3)

# write a programm to check if a numnber is between 10 and 50 using and

num = 33
print(num>10 and num<50)

#arithmetic operators
a = 2
b = 6
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

# write a program to calculate the square root of a number using **

num = 2
print(num**2)

#given a number, check if it is divisible by both 3 and 5 using % and and oper

num = 15
print(num%3 == 0 and num%5 == 0)
print(f'True -> {num} is divisble by both')
print(f'flase-> {num} is not divisble by both')

# comparison operators
# take two inputs and print:
# which one is greater

input_1 = 10
input_2 = 30
if input_1>input_2:
    print(f'{input_1} is greater')
else:
    print(f'{input_2} is greater')
    

# whether they are equal
if input_1 == input_2:
    print('they are equal')
else:
    print('they are not equal')
    

#whether one is less than or equal to the other

if input_1<=input_2:
    print(f'{input_1} is lesser than or equal to {input_2}')
else:
    print(f'{input_2} is lesser than or equal to {input_1}')

#logical operators

a = True
b = False
print(a and b)
print(b or a)
print(not a)

# write a program to check if a person is elgibel to vote

age = 30
if age>= 18:
    print('your are eligibel to vote')
else:
    print('citizenship is "Indian"')

# assignment operators
# start with x = 10 and apply

x= 10
x+=5
print(x)
x*=2
print(x)
x%=4
print(x)

# membership and identity operators
# check if 'a' is in "apple" using in 

print('a' in 'apple')

#create two lists with the same values and check:

list_1 =[1,2,3,4]
list_2 = [1,2,3,4]
print(list_1 == list_2)
print(list_1 is list_2)