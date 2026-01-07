#dictonary
#get
data ={
    'banglore':25,
    'goa':35,
    'chinnai':44
}
print(data.get('goa'))
print(data.get('hyd'))
print(data.keys())
print(data.items())
print(data.values())
data.pop('goa')
print(data)
data.popitem()
print(data)
data.clear()
print(data)

#- Use .update() to merge two dictionaries. What happens if they share keys?

d1 = {'a':1,'b':2}
d2 ={'b':99,'c':3}
d1.update(d2)
print(d1)
print(d2.update(d1))

#- Use .pop() to remove a key from a dictionary and return its value.

student_scores = {
    'alice':85,
    'bob':92,
    'charlie':78

}
removed_score = student_scores.pop('bob')
print('removed score:',removed_score)
print('updated dictionary:',student_scores)

#- Use .popitem() on a dictionary. What does it remove?

fruits = {
    'apple':10,
    'banana':20,
    'cherry':30
}
removed_item = fruits.popitem()

print('removed item:',removed_item)
print('updated dictionary',fruits)

#- Write a function that takes a dictionary and returns a list of keys whose values are greater than 10.

def keys_above_10(d):
    result = []
    for key in d:
        if d[key]>10:
            result.append(key)
    return result
sample_dict = {
    'a':29,
    'b':40,
    'c':2
}
result = keys_above_10(sample_dict)
print(result)

#- Use .setdefault() to insert a key with a default value only if it doesn’t exist.

person = {'name':'alice'}
person.setdefault('age',25)
print(person)

#- Create a dictionary from a list of tuples using dict() and then clear it using .clear().

data = [('x',1),('y',2),('z',3)]
my_dict = dict(data)
print('origianl dic:',my_dict)

my_dict.clear()
print('after clear:', my_dict)

#- Use a loop to count the frequency of each character in a string using a dictionary.

text = 'hello'
freq = {}
for char in text:
    if char in freq:
        freq[char]+=1
    else:
        freq[char]=1
print(freq)

#- Use .fromkeys() to initialize a dictionary with keys from a list and all values set to 0.

keys =['aq','b',1]
my_dict = dict.fromkeys(keys,22)

print(my_dict)

#Given a dictionary of student names and scores, write a function to return the name of the student with the highest score.

def top_student(scores):
    return max(scores,key=scores.get)
student ={'alice':85,'bob':92,'charlie':76}
print(top_student(student))

#- Use .copy() to duplicate a dictionary. Modify the copy and show that the original remains unchanged.

original = {'a':1,'b':2}
duplicate = original.copy()

duplicate['b']=99
duplicate['c']=3

print('original:', original)
print('copy:', duplicate)

#- Create a dictionary of word counts from a paragraph. Use .get() to handle missing words.

paragraph =  "this is a test this is only a test"
word_counts = {}

for word in paragraph.split():
    word_counts[word] = word_counts.get(word,0)+1
print(word_counts)

a = int('85')
b = int ('42')
print(a == b)

a = 2
b = 4
c = 2
d = 4
e = 2
f = 4
print(a==b)
print(a is e is c)
print(d is b is f)
print(d == f == b)