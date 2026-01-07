#string functions
#use str.upper() and str.lower() to transform a string
print(len('hello'))

string1 = 'hi welcom to python'
string2 = 'PYTHON IS VERSOTIAL LANGUAGE'
print(string1.upper())
print(string2.lower())
print(string1.title())

#write a program to count how many times 'a' appers in "banna" using .count()

string = 'banana'
print(string.count('a'))

# use .replace() to change 'hello world' to 'hello python'

sen = 'hello world'
print(sen.replace('world','python'))

#list functions
#what does len([1,3,2]) return

list_ = [1,2,3]
print(len(list_))

#use .append() to add an item to a list.

list_1 = [3,2,5,3]
list_1.append(6)
print(list_1)

#use .remove() to delete an item from a list

list_1.remove(6)
print(list_1)

# sort a list of numbers using .sort() and reverse it using .reverse()

list_2 = [35,29,33,32,99]
list_2.sort()
print(list_2)
list_2.reverse()
print(list_2)

#type conversion
#convert "123" to an integer using int()

chr = '123'
print(int(chr))

#convert 45 to a string using str()
num = 45
print(type(str(num)))

# convert [1,2,3] to a tuple using tuple()

e_list = [1,2,3]
print(tuple(e_list))

#math functions
#use max() and min() to find the largest and smallest in a list

m_list = [3,22,35,64,66]
print(max(m_list))
print(min(m_list))

#use sum() to calculate the total of [10,20,30]

sum_list = [10,20,30]
print(sum(sum_list))

# use abs() to get the absolute value of -7

print(abs(-7))

#other useful built -in
#use type() to check the type of a variable

print(type({1:'hello'}))

#use range() to print number from 1 to 5
num = range(1,6)
print(num)
for i in range(1,6):
    print(i)

#use enumerate() to loop through a list with indes

fruits = ['apple','banna','cherry','date']

for index, fruit in enumerate(fruits):
    print(f'Index {index}:{fruit}')

#use sorted() to return a new sorted list without modifying the original

slist = [1,33,5,66,7,85,55,856]
print(sorted(slist,reverse=True))

print(0<10 == True)