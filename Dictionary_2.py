#creat and access
#creat a dictionary to store a student's name,age,and course.
#print the course

student = {
    'name': "bhushan",
    "age" : 22,
    "course": "python"
}
print(student["course"])

# add and update 
# add a new key "location" with value "bengaluru" to the dictionary,then update "age" to 23

student["loction"] = "bengaluru"
student["age"] = 23
print(student)

#delete a key
#remove the "cours" key from the dictionary

del student["course"] 
print(student)

#iterate over keys and value
#write a loop to print all keys and values in the dictionary

for key , value in student.items():
    print(key, ":", value)

#safe access
#use .get() to access a non-existing key "grade" with default "N/A"

print(student.get('grade',"N/A"))

# count words in a sentence
#write a program that takes a sentence and returns a dictionary with word counts

words = "python is easy and python is powerful"
d={}
for word in words.split():
    d[word] = words.count(word)
print(d)

#swap keys and values
#given a dictionary ,write code to swap key and values.assume values are unique
data = {"a":1, "b":2,"c":3}
d = {}
for key,value in data.items():
    d[value] = key
print(d)

#find max value

data = {"alice":85,"bob":92,"cherlie":78}
maxi = max(data, key=data.get)
print(maxi)

#create a dictionary of squares from 1 to 5

d = {}
for i in range(1,6):
    d[i] = i**2
print(d)

# remove keys with none values
data = {"a":1,"b":None,"c":3}
for key in list(data.keys()):

    if data[key] is None:
        data.pop(key)
print(data)

#merge dictionaries withe condintion
#merge two dictionaries.if a key exists in both ,keep the larger value

dict1 = {"apple":2,"banana":5}
dict2 = {'banana':3,"orange":4}

result = dict1.copy()
for key,value in dict2.items():
    if key in result:
        if value>result[key]:
            result[key] = value
    else:
        result[key] = value

print(result)

# group by first letter
# given a list of words , group then into a dictionary by their first letter

words = ["apple","banana","apricot","blueberry"]
d = {}
for word in words:
    first_letter = word[0]
    if first_letter in d:
        d[first_letter].append(word)
    else:
        d[first_letter] = [word]
print(d)

#. Invert Nested Dictionary
# Given a dictionary of students and subjects, invert it to map subjects to students.
students = {
    "Alice": ["Math", "Science"],
    "Bob": ["Science", "English"],
    "Charlie": ["Math"]
}
result ={}
for student , subjects in students.items():
    for subject in subjects:
        if subject in result:
            result[subject].append(student)
        else:
            result[subject] =[student]
print(result)