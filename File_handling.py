file = open('notes.txt','w')
file.write('hello bhushan,welcome to file handling!')
file.close()

with open('notes.txt','a+') as file:
    con = file.read(20)
    print(con)
    file.write('\n file handling is easy')
    file.seek(0)
    print(file.read())

#- Create a file data.txt and write multiple lines into it using a loo

with open('data.txt','w') as file:

    for i in range(1,6):
        file.write(f'line {i}: this is line number {i}\n')

#use 'r+' mode to overwrite only the first line of a file without deleting the rest

with open('data.txt','r+') as file:
    file.write('this is modified line')
    file.seek(0)
    print(file.read())

#use "W+" mode to create a new file and write 'fresh start" into it,then read it back

file = open('fresh.txt','w+') 
file.write('fresh start')
print(file.tell())
file.seek(0)
print(file.read())

#write a program that reads the first 10 characters, then uses seek() to reset the pointer and reads them again

with open('data.txt') as file:
    print(file.read(20))
    print(file.tell())
    file.seek(0)
    print(file.read(20))

with open('fresh.txt','r+') as file:
    file.seek(0,2)
    file.write('\n end marker')
    file.seek(0)
    print(file.read())

#write raw bytes (b'hello') into a file named raw.bin

with open('raw.bin','wb') as file:
    file.write(b'hello')
