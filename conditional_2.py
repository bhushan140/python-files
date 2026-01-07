num = 62
if num %2 == 0:
    if 20<=num<=60:
        print(chr(num))
    else:
       a = str(num)
       print(int(a[::-1]))

string = 'c'
if string.isupper():
    a = str(ord(string))
    b = a[::-1]
    print(int(b))
elif string.islower():
    a = ord(string)
    b = a + 1
    print(chr(b))

string = 'a '
if string[0].isalpha() and string[1] == ' ':
    print(string)
else:
    print(string * 3)

