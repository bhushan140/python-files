#basic for loop
# print numbers from 1 to 10 using a for loop

for i in range(1,11):
    print(i)

# print all even numbers between 1 and 50

for i in range(1,10):
    if i%2 ==0:
        print(i)
# print the square for each number from 1 to 5

for i in range(1,6):
    print(i*i)

# loop through a string and print each character on a new line

strin = 'i love python'
for chr in strin:
    print(chr)

# loop through a list and print elements with their index

list_ = [1,20,3,4,50]
for i in range(0,len(list_)):
    print(i,":",list_[i])

#basic while loop
#print numbers from 10 down to 1 using a while loop

num = 10
while num>0:
    print(num)
    num-=1

#take input until the user enters 'exit'

enstr = 'exit'
while enstr!='exit':
    enstr = input('enter the string:')
print('entered exit')

# print the sum of digits of a number using a while loop

# en_num = 1
# sum = 0
# while en_num != 0:
#     sum =sum+en_num
#     en_num = eval(input('enter the number:'))
# print(sum)

# count how many times a digit appears in a number

cnum = '123453'
i = 0
count1 =0
while i<len(cnum):
    if cnum[i] == '3':
        count1+=1
    i+=1
print(count1)

#nested loop
#print a multiplication table from 1 to 5

for i in range(1,3):
    for j in range(1,11):
        print(f'{i}x{j}={i*j}')

#print a pattern

for i in range(1,5):
    for j in range(1,i):
        print('*',end='')
    print()

# loop with break and continue
#- Print numbers from 1 to 10, but skip 5 using continue.

for i in range(1,11):
    if i == 5:
        continue
    print(i)

i =1
while i <=10:
    if i ==5:
        i+=1
        continue
    print(i)
    i+=1

#print numbers util 7 is reached,then stop using break

for i in range(1,10):
    if i ==7:
        break
    print(i)

i=1
while i <=10:
    if i ==7:
        break
    print(i)
    i+=1

#loop through a list and print only non - negtive numbers

loop_list = [26,46,0,-3,5,-22]
for i in loop_list:
    if i>0:
        print(i)
i=0
while i<len(loop_list):
    if loop_list[i]>0:
        print(loop_list[i])
    i+=1

#- Count vowels in a string using a loop.

v_string = 'i love python'
count = 0
for ch in v_string:
    if ch in 'aeiou':
        count+=1
print(count)

i=0
count1 =0
while i<len(v_string):
    if v_string[i] in 'aeiou':
        count1+=1
    i+=1
print(count1)

#reverse a list using a loop

r_list = [3,4,5,6,7,8]
n_list = []
for i in range(len(r_list)-1,0,-1):
    n_list.append(r_list[i])
print(n_list)

n_list = []
i = len(r_list)-1
while i>0:
    n_list.append(r_list[i])
    i-=1
print(n_list)

# check for largest nunber in list

l_num = [33,44,55,222]
largest = l_num[0]
for i in range(0,len(l_num)):
    if l_num[i]>largest:
        largest = l_num[i]
print(largest)

largest = l_num[0]
i = 0
while i < len(l_num):
    if l_num[i]>largest:
        largest = l_num[i]
    i+=1
print(largest)

# check is prim number or not
num = 30
is_prime = True

if num<=1:
    is_prime = False
else:
    for i in range(2,num):
        if num%i == 0:
            is_prime = False
            break
if is_prime:
    print(f'{num} is a prime number')
else:
    print(f'{num} is not prime number')

#print fibonacci series up to n terms

a = 0
b = 1
for i in range(10):
    print(a,end=' ')
    c =a
    a =b
    b= c+a
print()
a = 0
b =1
i = 0
while i <10:
    print(a,end=" ")
    c = a
    a =b
    b = a +c
    i+=1