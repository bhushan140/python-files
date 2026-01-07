#opeaning a file
file = open('example.txt','w')

file.write('hello bhushan! this is my first file write in python')
file.close()

file = open('nefile.txt','w')
file.write('this new text overwrites the old one.')
file.close()

#writing file by using with statement
with open('test.txt','w') as file:
    file.write('safe and clean way to write!')

# reading file by using with statement

with open('example.txt','r') as file:
    content = file.read()
    print(content)

file = open('example.txt') 
content = file.read()
print(content)
file.close()

#read line by line

file = open('example.txt','r')
for line in file:
    print(line)
file.close()

# read specific characters

file = open('example.txt','r')
print(file.read(10)) #reades first 10 characters

file.close()

with open('example.txt','r') as file:
    for line in file:
        print(line)

#read entire file

with open('pracice.txt','w') as file:
    file.write('line 1: hello bhuahan!\n' \
    'line 2: welcomne to file handling practice.\n' \
    'line 3: python makes it easy.\n')

with open('pracice.txt','r') as file:
    content = file.read()
    print(content)

with open('pracice.txt','r') as file:
    for line in file:
        print('line read:',line.strip())

with open('pracice.txt','r') as file:
    first_15 = file.read(15)
    print(first_15)

with open('pracice.txt','r') as file:
    line1 = file.readlines()[2]
    print(line1)

#append new line 
with open('pracice.txt','a') as file:
    file.write('line 4: This line was appended.\n')

#multiple appends

with open('pracice.txt','a') as file:
    file.write('line 5: another appended line.\n')
    file.write('line 6: yet another one.\n')

with open('pracice.txt','r') as file:
    print(file.read())
    
#mode (read+write)(r+)
#opens the file for both reading and writing

with open('pracice.txt','r+') as file:
    print('before write:',file.read())
    file.seek(0)
    file.write('modified line 1\n')
    file.seek(0)
    print(file.read())

#mode (write+read)
#opens the file for both writing and reading

with open('newfile.txt','w+') as file:
    file.write('fresh start with w+ mode.\n')
    file.seek(0)

    print('after write:',file.read())
    file.seek(4)
    file.write('hi')
    print(file.tell())
    file.seek(0)
    print(file.read())

#write a python program to create a file named notes.txt and write 'hello bhushan,welcome to file handling!' into it

file = open('notes.txt','w')
file.write('hello bhushan,welcome to file handling!')
file.close()