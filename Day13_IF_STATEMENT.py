 #IF STATEMENT PRACTISE QUESTION

#- check if the char is upper case 

char = input('enter the chara:')
if ord('A')<=ord(char) and ord(char)<=ord('Z'):
    print('is upper')
 
#- Check if a number is positive

number = eval(input('enter a number:'))
if number > 0:
    print(f'{number} is positive')

#- Check if a number is divisible by 5

num = eval(input('enter a number:'))
if num%5 == 0:
    print('divisible by 5')

#- Check if a string contains the letter 'a'

string = eval(input('enter the string :'))
if 'a' in string:
    print('a in the string')

#- Check if a number is greater than 100

gr_num = eval(input('enter the number:'))
if gr_num > 100 :
    print('biger number')

#- Check if a person is eligible for a senior citizen discount

age = eval(input('enter your age:'))
if age >= 60:
    print('eligible')



#- Check if a password is too short

password = input('enter the password:')
if len(password) < 8:
    print('your password is short')

#- Check if a temperature is below freezing

temperature = float(input('enter the temperature in celsious:'))
if temperature <= 0:
    print('freezing point')

#- Check if a name starts with a capital letter

name = eval(input('enter the name:'))
if name[0].isupper:
    print('properly capitalize')

#- Check if a file name ends with .pdf

file_name = input('file name:')
if file_name.endswith('.pdf'):
    print('pdf detected')              

#- Check if a number is negative

numb = eval(input('enter the number:'))
if numb < 0:
    print('number is negative')

#- Check if a character is a vowel

charc = eval(input('enter the character:'))
string = 'aeiou'
if charc in string:
    print('vowel detected')

#- Check if a number is a multiple of 3

mnum = eval(input('enter the number:'))
if mnum%3 == 0:
    print('divisibal by 3')

#- Check if a string is longer than 10 characters

sting = eval(input('enter the string:'))
if len(sting) > 10:
    print('long string')

#- Check if a number is within the range 1–100

numbe = eval(input('enter the number:'))
if numbe in range(100):
    print('vaild range')

#- Check if a user entered something (non-empty input)

user_input = input('enter something:')
if user_input != '':
    print('recived input')

#- Check if a year is in the 21st century

year = int(input('enter the year:'))
if year >= 2001 and year <= 2100:
    print('its 21st century')

#- - Check if a string starts with 'hello'

greating = eval(input('enter the greating mess:'))
if greating.startswith('hello'):
    print('greating text')                                     


#- Check if a number is odd

value = eval(input('enter the number:'))
if value%2 ==1:
    print(f'{value} is odd number')

#- Check if a string contains a space

space_str = eval(input('enter the string:'))
if ' ' in space_str:
    print(f'{space_str} as space')

#- Check if a number is greater than 1000

gratnum = eval(input('enter the number:'))
if gratnum > 1000 :
    print('larger number')

#- Check if a string ends with a question mark

qstring = eval(input('enter the strin:'))
if qstring.endswith('?'):
    print('its a qustion')   

#- Check if a password contains the digit '1'  

digpass = (input('enter the password:'))
if '1' in digpass:
    print('1 in the password')       

#- Check if a number is divisible by both 2 and 3

dnum = eval(input('enter the number:'))
if dnum%2==0 and dnum%3==0:
    print(f'{dnum} is divisible by both 2 and 3')

#- Check if a string is all lowercase

lowstr = eval(input('enter the lowerstring:'))
if lowstr.islower():
    print('its lower str') 

#- Check if a number is a three-digit number

dig = (input('enter the number:'))
if len(dig) == 3:
    print(f'{dig} is three dig number')

#- Check if a character is uppercase

upchar = eval(input('enter the string:'))
if upchar.isupper():
    print('its upper case')
       
#- Check if a string contains only digits

digchar = eval(input('enter the numstring:'))
if digchar.isdigit():
    print('its digit string') 

#- Check if a number is zero

znum = eval(input('enter the number:'))
if znum == 0 :
    print('its zero')

#- Check if a string contains only lowercase letters

lowstr = eval(input('enter the string:'))
if lowstr.islower() :
    print ('its lower string')

#- Check if a number is divisible by 10

dnum = eval(input('enter the number:'))
if dnum%10 == 0 :
    print('its div by 10')   

#- Check if a string contains the word 'python'

pstr = eval(input('enter the string:'))
if 'python' in pstr :
    print('python found')

#- Check if a number is less than 10 or greater than 90

lesnum = eval(input('enter the number:'))
if lesnum<10 or lesnum>90:
    print('outlier')

#- Check if a character is a digit

dig_char = eval(input('enter the character:'))
if dig_char.isdigit :
    print('its the digit')

#- Check if a string is a palindrome

text = eval(input('enter the palindrome string:'))
if text == text[::-1] :
    print('its palindrome')

#- Check if a number is a multiple of 7 but not 14

mnum = eval(input('enter the number:'))
if mnum%7 ==0 and mnum%14 != 0 :
    print('special multiple')

#- Check if a string starts and ends with the same character

estring = eval(input('enter the string:'))
if estring[0] == estring[-1] :
    print('symmertic')

#- Check if a number is between two other numbers

a = eval(input('enter the firstnum(a):'))
b = eval(input('enter the secoundnum(b):'))
c = eval(input('enter the thirdnum(c):'))
if a<b<c or c<b<a :
    print(f'{b} is between {a} and {c}')  

#- Check if a number is even

evnum = eval(input('enter the number:'))
if evnum%2 ==0 :
    print(f'{evnum} is even')

#- Check if a string contains the letter 'x'

xchar = eval(input('enter the string:'))
if 'x' in xchar:
    print('x is present:')

#- Check if a number is a two-digit number

num2 = input('enter the number:')
if len(num2) == 2:
    print('its a 2 digit number')

etext = eval(input('enter the domin:'))
if etext.endswith('.com'):
    print('its web domin')

#- Check if a number is positive and odd

pnum = eval(input('enter the number:'))
if pnum >0 and pnum%2==1:
    print('its positive num')

#- Check if a string contains only alphabetic characters

alchar = eval(input('enter the string:'))
if alchar.isalpha() :
    print('string is alpha')    

#- Check if a number is a leap year (basic rule)

year = eval(input('enter the year:'))
if year%4==0:
    print('year is leap year')

#- Check if a string has more than one word

word = eval(input('enter the string:'))
if ' ' in word:
    print('it a muiltiple word')

#- Check if a string contains both 'a' and 'b'

asting = eval(input('enter the string:'))
if 'a' in asting and 'b' in asting:
    print('string a and b') 

data = {10,20,40}
if data.iscollection:
    print('its collection')

# to chect if num between 630 and 730

num = eval(input('enter the number:'))
if num>630 and num<730 :
    print('its between the number')














 

 





    


