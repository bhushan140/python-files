#strings
#take a string 

#print first character

string = 'python is easy to learn and easy write'
print(string[0])

print(string[-1]) #print last character

middel = len(string)/2
print(middel)
print(string[int(middel)])#to print middle character

#slice the string 

print(string[:3]) # to print first 3 character

print(string[-3:]) # to print least 3 character

print(string[::2])# to print every 2nd character

print(string[::-1]) # to reverse the string

# check if a string is palindrome

if string == string[::-1]:
    print('palindrome')
else:
    print('not palindrome')

# replace the middle character of a string with * 

middel = int(len(string)/2)
print(string[:middel]+"*"+string[middel+1:])

# extract the domain from a email like 'user@example.com

email = 'user@example.com'
print(email[-4:])

#list 
#create a list of 10 numbers and
# print the 2nd to 5th elements

number_list = [1,2,3,4,5,6,7,8,9,10]
print(number_list[1:5])

#print every alternate element

print(number_list[::2])

#reverse the list using slicing

print(number_list[::-1])

#replace the middle element with 0

middle = int(len(number_list)/2)
number_list[middle] = 0
print(number_list)

# swap the first and last elements using indexing

number_list[0],number_list[-1] = number_list[-1], number_list[0]
print(number_list)

#slice a list to get only even- indexed elements
print(number_list[1::2])

# remove the last 3 elements using slicing
number_list = number_list[:-3]
print(number_list)

#tuples
#create a tuple of 5 elements :
# access the 2nd and 4th elemnts

tup = (1,2,3,4,5)
print(tup[1])
print(tup[3])

#slice the tuple from index 1 to 3
print(tup[1:3])

#convert the tuple to a list,modifr it and convert back

tup = list(tup)
tup.append(6)
tup = tuple(tup)
print(tup)

# nested structures
data = ['abc',[1,2,3],(4,5)]

# to acces the character be from a,b,c
print(data[0][1])

# the number 2 from the list
print(data[1][1])

# the number 5 from the tuple
print(data[2][1])

#slice the inner list [1,2,3] to get [2,3]
print(data[1][1:])

#from a list of strings,extract the last character of each 
#and join them into a new string

string1 = 'i like python'
string_list = string1.split()
new_string = ''
for sen in string_list:
    chr = sen[-1]
    new_string+=chr
print(new_string)

#given a list of strings,return a new list with only the 
#first 2 characters of each string

list_ = ['hello','world']
new_list =[]
for word in list_:
    new_list+=([word[:2]])
print(new_list)

#given a string,split it into 3 equal parts using slicing

gstr = 'python'
n =(len(gstr)//3)
part1 = gstr[:n]
part2 = gstr[n:2*n]
part3 = gstr[2*n:]
print(part1,part2,part3)
print(True and False or True)