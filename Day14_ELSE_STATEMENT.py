#- Even or Odd

num = eval(input('enter the number:'))
if num%2==0 :
    print(f'{num} is even')
else:
    print(f'{num} is odd')

#- Positive or Negative

pnum = eval(input('enter the number:'))
if pnum>0:
    print('is positive')
else:
    print('is negative')

#- Leap Year or Not (basic rule)

lyear = eval(input('enter the year:'))
if lyear%4 == 0:
    print('its a leap year')
else:
    print('its not a leap year')

#- Password Strength (basic)

spass = eval(input('enter the password:'))
if '@' in spass:
    print('strong password')    
else:
    print('week password')

#- Starts with 'A' or Not

string = eval(input('enter the string:'))
if string[0]=='A':
    print('starts with "A"')
else:
    print('does not start with "A"')

#- Multiple of 3 or Not

mnum = eval(input('enter the number:'))
if mnum%3==0:
    print('its divisible by 3')
else:
    print('its not divisible by 3')    

#- Uppercase or Lowercase Character

upcase = eval(input('enter the character:'))
if upcase.isupper:
    print('is upper character')
else:
    print('is lower character')

#- Length Check

lstring = eval(input('enter the string:'))
if len(lstring)>10:
    print(
        'long string'
    )
else:
    print('short string')

#- Contains Space or Not

space = eval(input('enter the string:'))
if ' ' in space:
    print('string as space')
else:
    print('string does not space')

#- Palindrome or Not

palstring = eval(input('enter the strign:'))
if palstring[::-1] == palstring:
    print('its palindrome')
else :
    print('its not palindrome')

#- Check if a number is divisible by 3

dnum = eval(input('enter the number:'))
if dnum%3 == 0:
    print('its divisible by 3')
else:
    print('its not divisible by 3')

#- Check if a string ends with a period

estring = eval(input('enter the string:'))
if estring[-1] == '.':
    print('ends with period')
else:
    print('does not ends with period')

#- Check if a number is greater than 100

gnum = eval(input('enter the number:'))
if gnum>100:
    print('greater number')
else:
    print('small number') 

#- Check if a string contains the letter 'z'

zstring = eval(input('enter the string:'))
if 'z' in zstring:
    print('z is in the string')
else:
    print('z is not in the string')

#- Check if a string is all lowercase

lowstring = eval(input('enter the string:'))
if lowstring.islower:
    print('is lower string')
else:
    print('is not lower string')

#- Check if a number is within the range 1–50

rnum = eval(input('enter the number:'))
if rnum in range(50):
    print('in the range')
else:
    print('is out of range')

#- Check if a string contains only digits

dstring = eval(input('enter the string:'))
if dstring.isdigit:
    print('its a digit string')
else :
    print('its a not digit string')

#- Check if a number ends with 5

enum = eval(input('enter the number:'))
if enum % 10 == 5:
    print('last number is 5')
else :
    print('last number is not 5')

#- Check if a string starts and ends with the same letter

rstring = eval(input('enter the strign:'))
if rstring[0] ==rstring[-1]:
    print('same end and start')
else :
    print('different end and start')

#- Check if a number is divisible by both 2 and 3

bnum = eval(input('enter the number:'))
if bnum%2 == 0 and bnum%3==0 :
    print('divisible by both')
else:
    print('not divisible by both')

#- Check if a string is a valid hashtag

hastring = eval(input('enter the hastag:'))
if hastring[0] == '#' and len(hastring)>1:
    print('its a hastring')
else:
    print('its not a hastring')
    
#- Check if a string contains only letters

text = eval(input('enter the text:'))
if text.isalpha():
    print('its contain only alpha')
else:
    print('its contain not only alpha')

#- Check if a number is odd and less than 50

onum = eval(input('enter the number:'))
if onum % 2 == 1 and onum<50:
    print('odd and small')
else:
    print('even and large')

#- Check if a string is all uppercase

ustring = eval(input('enter the string:'))
if ustring.isupper():
    print('is upperstring')
else:
    print('is not upperstrign')

#- Check if a number is a multiple of 10 but not 100

tnum = eval(input('enter the number:'))
if tnum%10 == 0 and tnum%100 != 0 :
    print('muiltiple of 10 only')
else:
    print('not muiltple of 10 only')

#- Check if a number is less than 0 or greater than 100

bound = eval(input('enter the number:'))
if bound<0 or bound>100:
    print('its out of bound')
else :
    print('its in the bound')

#- Check if a string contains at least one vowel
'''
vowel = eval(input('enter the number'))
vstring = 'aeiouAEIOU'

if vstring in vowel :
    print('string as vowel')
else :
    print('string does not as vowel') '''

# check the given number is collection dataype

data = eval(input('enter the data:'))
if type(data) in [str,list,tuple,dict,set]:
    print('its collection data type')
else:
    print('its not collection datatype')

# to remove deplicates if its collection datatype

value = eval(input('enter the value:'))
if type(value) in [str,list,tuple,dict,set]:
    print(set(value))
else:
    print(value)

# check if the square of the given number is even or not

snum = eval(input('enter the number:'))

if (snum**2)%2 == 0 :
    print('square is even')
else:
    print('square is odd')

# programm to perform deposit opperation

balance = 98000
deposit = 1000
if deposit>0:
    balance = balance + deposit
    print(f'amount {deposit} as been deposited')
    print(f'total balance is :{balance}')
else:
    print(
        'eneter amount more than 0'
    )

# programm to perform withdrawel opperation

balance = eval(input('enter your balance amount:'))
withdrawel = eval(input('enter the ammount to witdrawel:'))

if withdrawel<balance:
    balance-=withdrawel
    print(f'{withdrawel} as been withdrawed')
    print(f'your total balance : {balance}')

else:
    print('your balance is low')

# vote eligibelity

age = eval(input('enter your age:'))

if age >= 18:
    print(
        'eligibel to vote'
    )
else:
    print('not eligibel to vote')           

# check username is similer to password

username = eval(input('enter the usernam:'))
passward = eval(input('enter the password:'))

if username == passward:
    print('user name and password are same')
else:
    print('they are not same')







        
















































