#break on condition
#Write a program that takes numbers from the user until the user enters a negative number. Use break to exit the loop.

while True:
    num = -2
    if num<0:
        print('negative number entered.exiting loop')
        break
    print(f'you entered: {num}')

#Skip Even Numbers
#Print all odd numbers from 1 to 20 using a for loop and continue.

for i in range(1,21):
    if i % 2 == 1:
        continue
    print(i)

# Pass in Loop
#Write a loop that checks numbers from 1 to 10. If the number is 5, use pass. Print all numbers and indicate when pass is used.

for i in range(1,11):
    if i == 5:
        pass
    print(i)

# First Multiple Finder
#Take a number from the user and find the first multiple of 7 greater than it using a while loop and break.

num = 2
next_num = num+1

while True:
    if next_num%7 == 0:
        print(f'the first multiple of 7 greater than {num} is {next_num}')
        break
    next_num+=1

#skip vowels
#Take a word as input and print each character except vowels using continue.

sentenes = 'i love python '
for ch in sentenes:
    if ch.lower() in 'aeiou':
        continue
    print(ch,end=' ')

#nested loop with break
#Print a multiplication table from 1 to 5, but break the inner loop if the product exceeds 10.

for i in range(1,6):
    for j in range(1,11):
        product = i*j
        if product>10:
            break
        print(f'{i}x{j}={product}')
    print('-'*20)

#pass in function
#Write a function todo() that you plan to implement later. Use pass to avoid errors.

def todo():
    pass

# Break on Keyword
#Keep asking the user for input. If the user types "exit", break the loop.

while True:
    enter = 'exit'
    if enter == 'exit':
        print('you enter the exit.exiting the loop')
        break
    print(f'you entered {enter}')

#continue on invalid input
#Ask the user to enter numbers. If the input is not a number, use continue to skip and ask again.

while True:
    user_input = '44'
    if user_input.lower() == 'q':
        print('exiting the loop.')
        break
    if not user_input.isdigit():
        print('invalid input .pleae enter the a number')
        continue
    number = int(user_input)
    print(f'you entered: {number}')