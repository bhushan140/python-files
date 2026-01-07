#file handling cli

a = 1
b = 2
try:
 c = int(a)/int(b)
except ZeroDivisionError:
 print('enter the diviser which is not eqal to zero')
except (TypeError,ValueError):
 print('enter the integer ples')
else:
 print(c)
finally:
 print('complet')

#value conersion

try:
   a = int(3)
   b = int('e')
except ValueError:
    print('invalid sysntax')
finally:
  c = a/b
  print(c)

#file handling

try:
  with open('note.txt') as file:
    print(file.read())
except FileNotFoundError:
  print('file does not exit')
finally:
  print('program ended')

#custom exception
def withdraw(amount):
  bal =1000
  if amount>0:
      bal-=amount
      print(bal)
  else:
      raise ValueError('amout cannot be negative')  
try: 
   withdraw(2)
except ValueError:
  print('enter the correct value')

finally:
   print('we made a withdraw')

#multiple exception

nu = (input('enter the nuber:'))
try:
  n = 100/int(nu)
except (ZeroDivisionError,ValueError):
  print('invalid value')
else:
  print(n)
finally:
  print('finish')