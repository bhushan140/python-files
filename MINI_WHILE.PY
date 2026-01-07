# NUMBER ANALZER

ncount = 0
sum = 0
avg = 0
largest = 0
smallest = None
while True:
    enum = eval(input('enter the number: '))
    if enum == 0:
        break

    ncount = ncount + 1
    sum = sum + enum
    avg = sum / ncount
    if enum > largest:
        largest = enum
    if smallest is None or enum < smallest:
        smallest = enum    
if ncount > 0:
    print(f'count: {ncount}')
    print(f'sum : {sum}')
    print(f'avg : {avg}')
    print(f'largest: {largest}')
    print(f'smallest: {smallest}')
else :
    print('no number were entered')    

# simple atm simulator

pin = 1234
balc = 1000
count = 0
while count<3:
    epass = eval(input('enter the password: '))
    if epass == pin:
         
        print('accuse granted')
        break  
        
    else:
        print('try agin')
    count= count+1 

else:    
   print('too many fail attempt')
   exit()

while True:
    print('\n1.balance,\n2.deposit\n3.withdraw\n4.exit')
    choise = eval(input('enter the choise: '))

    if choise == 1:
        print(f'balance : {balc}')
    elif choise == 2:
        amt = eval(input('enter the amount to deposit: '))
        balc = balc+amt
        print('deposit is succesfull')
        print(f'balance after depoist{balc}')
    elif choise == 3:
        amt = eval(input('enter the amount to withdraw: '))
        if amt > balc:
            balc= balc - amt
            print('withdraw succesfull')
            print(f'balance after withdraw: {balc}')
        else:
            print('invalid balance')
    elif choise == 4:
        print('thank you for using atm')
        break        
    else:
        print('invalid choise')

# login system with retry

username = 'python'
password = 1234
rcount = 0
while rcount<3:
    euser = eval(input ('enter the user name: '))
    enpass = eval(input('enter the passord: '))
   
    if enpass == password and euser == username:
        print('login succsfull')
        break
    elif euser == username and enpass != password:
        print ('invalid password')
    else:
        print('invaid user')
    rcount+=1
else:
    print('your locked')

# to -do list cli

task = []

while True:
    print('\n1.add\n2.vier\n3.delete\n4.exit')
    tchoise = eval(input('enter the choise: '))
    if tchoise == 1:
        atask = eval(input('enter the task to add: '))
        task = task+ [atask]
    elif tchoise == 2:
        print(f'the task to do are : {task}')
    elif tchoise == 3:
        dtask = eval(input('enter the task to delet: '))
        if dtask < len(task):
            task = task - task[dtask]
    elif tchoise ==4:
        print('exit')
        break
    else:
        print('invaild choise')    
        exit()    


# word counter

text = eval(input('enter the text: '))
words = text.split()
vowel = 0
wordcount = 0
longest = ''

i = 0
while i < len(words):
    wordcount+=1
    if len(words[i])> len(longest):
        longest = words[i]
    i += 1

j =0 
while j < len(text):
    if text[j] in 'aeiouAEIOU':
        vowel+=1
    j += 1        

print('total words',wordcount)
print('total vowel', vowel)
print('longest word', longest)



    

    









  