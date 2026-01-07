# to print numbers from 1 to 5
i = 1 
while i<=5:
    print(i)
    i+=1

# to print numbers in reverse 
i = 5
while i >=1:
    print(i)
    i-=1

# t0 print even numbers from 1 t0 20 using while loop
i =2
while i <= 20:
    print(i)
    i+=2

# to print odd numbers from 1 to 20 using while loop
i = 1 
while i <=20:
    print(i)
    i+=2

# to print hello 3 times
i =1
while i <= 3:
    print('hello')
    i += 1

# to print 10 natural number and there square
i = 1
while i <= 10:
    print(f'{i} squre of {i} is {i*i}')
    i+=1

# to print tables of given number
num =2
i = 1
while i <= 10:
    print(f'{num} x {i} = {i*num}')
    i+=1

# to print even number from 1 to 10 using if condition
i = 1
while i <= 10:
    if i % 2 == 0:
        print(i)
    i = i +1

# to print odd number using if condition from 1 to 10
i = 1
while i <= 10:
    if i % 2 == 1:
        print(i)
    i = i +1

# to print elememts of list are even of odd
list = [33, 55,53,22,44]    
i = 0
while i < len(list):
    if list[i]%2==0:
        print(f'{list[i]} is even')
    elif list[i]%2==1:
        print(f'{list[i]} is odd')
    i+=1 

# to find a sum of 'n' number
num = 5
i = 1
sum = 0
while i <= num:
    sum = sum + i
    i = i + 1
print(sum)

# to multiply 'n' number
num =5
i =1
produsct = 1
while i <= num:
    produsct = produsct * i
    i += 1
print(produsct)

# to find squars of the number
num = 5
i = 1
product = 1
while i <= num:
    product = product * num
    print(product)
    i+=1

# tables of number

num = 233
i = 1
sum = 0
while i <= 10:
    sum = sum + num
    print(f'233 x {i} = {sum}')
    i += 1

# to reverse a string using a while loop

numb = 1234
while numb>0:
    rnum = numb%10
    print(rnum, end='')
    numb=numb//10


# find the sum of digit

n =123
sum = 0
while n>0:
    i = n%10
    sum = sum + i
    n = n // 10
print(sum)    

# Countdown from 1 to 10

i = 10
while i > 1:
    print(i)
    i = i-1

# sum until limit 

list = [5, 8, 12, 3, 7, 6]
i = 0
total = 0
while total<=30 and i <len(list):
    tnum = list[i]
    total = total + tnum
    i = i+1
print(total)

# User Input Loop

inum = eval(input('enter the number:'))

while inum != 0:

    inum = eval(input('enter the number:'))
print('you enter the number 0')

# skip odd number 

i = 1
while i <= 10:
    if i%2!=0:
        print(i)
    i=i+1    
# user input loop

number = eval(input('enter the number:'))
while number!=0:
    number = eval(input('enter the number:'))

# reverse a list

item = ['apple', 'banana','cherry','date']
i = len(item)-1
while i >=0:
    print(i)
    i = i-1

# count digits

cnub = eval(input('enter the number: '))
count = 0
while cnub >0:
    count = count+1
    cnub=cnub//10
print(count)

# password retry

password = 'python123'
attempt = 0

while attempt<3:
    epass = eval(input('enter the password: '))
    if epass == password:
        print('accuse granted')
        break
    else:
        print('accuse dininde')    
    i = i+1
else:
    print('too many faild attempt')

#remove duplicates

lnums = [4,7,4,2,7,9,2]
unicq =[]
i = 0
while i <len(lnums):
    if lnums(i) not in unicq:
        unicq.append(lnums(i))
    i =i+1
print('unique element are:',unicq)    

# print odd number in range 

i=1
while i <= 20:
    print(i)
    i=i+2

# Factorial Calculator

fnum = 5
product = 1
i =1
while i <= fnum:
    product = product*i
    i = i + 1
print('factorial of num', product)

# character counter

text ="Here we go, everyone!"
i=0
tcount = 0
while i < len(text):
    if text[i] == 'e':
        tcount+=1
    i+=1
print('number of "e" present are : ',tcount)

# to remove the 0 from the list

znumb = [0,3,0,5,7,0,9]
i = 0
wnumb = []
while i<len(znumb):
    if wnumb[i] != 0:
        wnumb += [wnumb[i]]
    i=i+1    
print(wnumb)

# number guessing game

snum = 7
enum = eval(input('guess the secret number:' ))
while enum != snum:
    print('your guess is worng')
    enum = eval(input('guess again:'))
print('you guessed it right')

# find first negative number

listed = [3, 7, 0, 5, -2, 8, -4]
i = 0
while i < len(listed):
    if listed[i] <0:
        finum = listed[i]
        print('first negative number: ',finum)
        break
    else:
        i=i+1

# count vowels

vtext = "Programming is powerful!"
i =0
while i < len(vtext):
    if vtext[i] in 'aeiouAEIOU':
        vcount = vcount+1
    i =i + 1
print('number of vowels are : ',vcount)

# remove all spaces

stext = "Python is fun to learn"
wstext = ''
i = 0
while i < len(stext):
    if stext[i] != ' ':
        wstext = wstext + stext[i]
    i+=1
print(wstext)

# sum of digits

dnum = 3456
dsum = 0
while dnum >0:
    dsum = dsum + dnum%10
    dnum=dnum//10
print(dsum)   

# pattern printer

i = 1
while i <=5:
    print(i*'*')
    i+=1

# print squares

snum = 1

while snum <= 10:
    print(f'sqare of {snum} = {snum**2}')
    snum+=1

# find max value

linum = [12, 45, 7, 89, 23, 67]
maxvl = 0
i = 0
while i < len(linum):
    if linum[i] > maxvl:
        maxvl=linum[i]
    i+=1    
print(f'max value is {maxvl}')

# remove all vowels

otext = "Python programming is fun"
wotext =''
i =0
while i < len(otext):
    if otext[i] not in 'aeiouAEIOU':
        wotext = wotext + otext[i]
    i +=1
print(f'after removing owels : {wotext}')    

# count words 

sentence ="Learning Python is really exciting"
wcount = 0
i = 0
while i < len(sentence):
    wcount += 1
    i +=1
print(f'count of words are: {wcount}')

# print fibonacci sequence

a = 0
b = 1
fcont = 0
while fcont < 10:
    print(a)
    next_num = a + b
    a = b
    b = next_num
    fcont+=1 

# factorial of a given number

fanum = 5
fact = 1
fcount = 1
while fcount <=fanum:
    fact*=fcount
    fcount+=1
print(fact)

# neon number

nenum = 9
sequar = nenum**2
temp = sequar
sum_s = 0
while temp>0:
    sum_s+=temp%10
    temp = temp//10
if sum_s == nenum:
    print('its neno number')
else:
    print('its not neno number')

# amstrom number

anum=153
count = 3
temp = anum
sum_cub = 0
while temp>0:
    digit = temp%10
    sum_cub = sum_cub+digit**3
    temp=temp//10
if sum_cub==anum:
    print('amstrom')
