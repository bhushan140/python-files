# print numbers from 1 to 10 using for loop:

for i in range(1,11):
    print(i, end=" ")

#print even number from 1 to 10 usitn for loop:

for i in range(2 , 11, 2):
    print(i , end=" ")

# print odd numbers from 1 to 10 using for loop:

for i in range(1,11,2):
    print(i)

# print each charecter in the given string:

for ch in 'python':
    print(ch)

# print sum of frist 10 numbers :
 
total = 0
for i in range(1,11):
    total=total+i
print(total)    

# print muiltiplication table of 5

mnum = 5
for i in range (1,11):
    print(f'{mnum}x{i} = {mnum*i}')

# print a square of number from 1 to 10

for i in range(1,11):
    print(f'square of {i} is {i**2}')

# print number of vowels in given string

string= 'i love python programm'
vcount = 0
for i in string:
    if i.lower() in 'aeiou':
        vcount+=1
print(f'number of vowel is {vcount}')     

# to print 0,1,2,3 and loop finished

for i in range(0,4):
    print(i , end=' ')
print('loop finished')

# to print number from 1 to 100 with the step of 10:

for i in range(0,100,10):
    print(i)

# to print number from 1 to 8 are even or odd

for i in range(1,9):
    if i %2 == 0:
        print(f'{i} is even')
    else:
        print(f'{i} is odd')    

# to print sum of even number from an given list

lnum =[1,33,24,36,8,22,99]
lcount = 0
for i in lnum:
    if i % 2 ==0:
        lcount+=i
print(f'sum of even number: {lcount}')

# to print factorial of given number:

fnum = 5
fac =1
for i in range(1,fnum+1):
    fac = fac * i
print(f'factorial of {fnum} is {fac}')

# to print number in reverse from 10 to 1

for i in range(10,0,-1):
    print(i)

# to print only +ve numbers from given linst:

glist = [2,-343,34,-3,34,-343,-645,36]
psum = 0
for i in glist:
    if i >0:
        psum+=i
print(f'sum of +ve: {psum}')

# to print character in reverse in givn string

gstr = 'python'

for i in range(len(gstr)-1,-1,-1):
    print(gstr[i])

# to print number from 1 to 30 but skip multiple of 5

for i in range(1,31):
    if i % 5 != 0:
        print(i)

# to print number from 1 to 20 but to stop if the number divide by 7

for i in range(1,21):
    if i%7 != 0:
        print(i)
    else:
        break
# print all prime number from 1 to 50

for i in range(1,51):
    if i %2 == 0:
        print(i)

# print number from 1 to 100 that are divided by both 3 and 7

for i in range(1,101):
    if i %3 == 0 and i % 7 ==0:
        print(i)

# to create a list of cubes from 1 to 10

clist =[]
for i in range(1,11):
    clist=clist+[i**3]
print(clist)    

# to count how many 3 in the list

nlist = [1,3,4,3,6,6,5,3,4,54,3,33]
tcount =0
for num in nlist:
    if num == 3:
        tcount+=1
print(f'number of times 3 present is {tcount}')

# to print the index and values of each elements in the list

elist =[1,334,'alsdk',34,'hi','sdfd',34,55,432,]
for i in range(0,len(elist)):
    print(f'index {i}: {elist[i]}')

# to print the sum of all numbers in the list

nulist = [1,34,4,6,9,7,8,0.34]
slist = 0
for i in range(0,len(nulist)):
    slist =slist + nulist[i]
print(f'sum of list is {slist}')     

# to print a multiplication table from 1 to 5

for num in range(1,6):
  for i in range(1,11):
      print(f'{num}x{i}= {num*i}')

# print a pattern of stars

for i in range(1,5):
    print('*' * i)

# print all pair of (i,j) where i and j range from 1 to 3

for i in range(1,4):
    for j in range(1,4):
        print(f'({i}:{j})')

# print factorial of the number using for loop

fcnum = 6
fact = 1
for i in range(1,fcnum+1):
    fact*=i
print(fact)

# print nenon number

nenum =9
nem_sq = str(nenum**2)
sum_num=0
for i in nem_sq:
    sum_num+=int(i)
if sum_num == nenum:
    print('its neno number')

else:
    print('its not neno number')

# amstrom

amnum = 153
sum_cub = 0
for i in str(amnum):
    sum_cub += int(i)**len(str(amnum))
if sum_cub==amnum:
    print('its amstrom')
else:
    print('not amstrom')

# check prime number from 1 to n

n = 20

for num in range(2,n+1):
    count = 0
    for i in range(1,num+1):
        if num%i == 0:
            count += 1
    if count == 2:
        print(num,end='')
# - Print numbers from 1 to 10 using a for loop.

for i in range(1,10):
    print(i)

# - Print the sum of numbers from 1 to N.

N = 10
sum = 0
for i in range(1,10):
    sum = sum + i
print(sum)

# - Print all even numbers between 1 and N.
N = 10
for i in range(1,N):
    if i%2==0:
        print(i,end=' ')

#- Print the squares of numbers from 1 to N.

for i in range(1,11):
    print(f'{i}={i**2}')

#- Print each character of a string on a new line.

string1= 'ad sdjk'
for i in string1:
    print(i)

#- Count how many times a specific character appears in a string

string2 = 'haha am in atom atmosphere amstrom'
for i in string2:
    count = 0
    if i == 'a':
        count+=1
print(count)

#- Reverse a string using a for loop

sting3 ='bhushan'
revs = ''
for i in range(len(sting3)-1,0,-1):
    revs+=sting3[i]
print(revs)

#- Print only vowels from a given string.

string4 = 'i am human were trying interacting with machine'
count = 0
for i in string4:
    if i.lower() in 'aeiou':
        count+=1
print(count)

#- Print all elements of a list using a for loop.

flist = [1,3,5,45,('hi'),'hi']
for i in flist:
    print(i)

# - Find the maximum number in a list using a for loop.

slist = [1,34,67,23,911,1000]
maxnum = 0
for i in slist:
    if i>maxnum:
        maxnum=i
print(maxnum)

#- Count how many numbers in a list are greater than 10.

tlist =[1,4,6,10,13,16,43,6,2,15]
count =0
for i in tlist:
    if i>10:
        count+=1
print(count)

#- Print only odd numbers from a list.

folist = [1,4,3,6,34,44,33,63,75,99]
for i in folist:
    if i % 2!=0:
        print(i,end=' ')

#- Print a line of 5 stars: *****

for i in [5]:
    print('*'*i)

# Print a triangle of stars:

for i in range(1,5):
    print('*'*i)
# - Print numbers in a pyramid:

row = 5
for i in range(1,row+1):
    for j in range(1,i+1):
        print(j,end=' ')

