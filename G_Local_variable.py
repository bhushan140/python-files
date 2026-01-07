#Basic scope
x = 10
def func():
    x = 5
    print('inside function:',x)
func()
print('outside function:',x)

#using global

count = 0
def increment():
    global count
    count += 1
increment()
increment()
print(count)

#shadowing

x = 100

def test():
    x = 50
    print('local x:', x)
test()
print('global x:',x)

#local only

def demo():
    y = 20
    print('inside demo:',y)
demo()
try:
   print('outside demo:', y)
except NameError as e:
    print('erro:',e)

#function call

x = 1

def outer():
    x = 2
    print('outer sees:',x)
    def inner():
        x = 3
        print('inner sees:',x)
    inner()
outer()
print('global x:',x)

#edge case: mixing global and local

x = 10

def tricky():
    print('before:',x)
    x = 20
    print('after:',x)
try:
   tricky()
except UnboundLocalError as e:
    print('error:',e)

#practice challenge
#write a function counter() that:

count = 0
count+= 1
print(count)
def counter():
    global count
    count += 1
    print('counter has been called',count,'times.')
# test calls
counter()
counter()
counter()
print(count)

#resetting the counter
count = 0
max_count = 0

def counter():
    global count, max_count
    #increment the counter

    count += 1

    #update maximum if needed
    if count>max_count:
        max_count = count
    #print current status
    print('counter has been called:', count, 'items.')
    print('maximum calls so for:',max_count)

    #reset after 5 calls

    if count == 5:
        print('resetting counter after 5 calls..')
        count = 0
# test calls
for i in range(12):
    counter()

#global read,local write

x = 10

def test():
    print('reading glodal:', x)
    
test()

#proper global modification

x = 10
def test():
    global x
    x = x+1
    print('modified global', x)
test()
print(x)

#nested functions(closure)

def outer():
    x = 'outer local'
    def inner():
        print('inner sees:',x)
    inner()
outer()

#using nonlocal

def outer():
    x = 0
    print(x)
    def inner():
        nonlocal x
        x += 1
        print('inner count:',x)
    inner()
    inner()
outer()

#global + local together

x = 100
def test():
    global x
    y = 50
    x += y
    print('inside:',x)
test()
print('outseide:',x)

#rest counter with global

count = 0
def counter():
    global count
    count += 1
    if count > 5:
        print('resettin...')
        count = 1
    print('counte:', count)

for i in range(7):
    counter()        
        

