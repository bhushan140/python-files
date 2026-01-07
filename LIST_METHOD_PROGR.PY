#Basic operations
#- Append "Cybersecurity" to the list topics = ["OS", "Python"].

topics =  ["OS", "Python"]
topics.append('cybersecurity')
print(topics)

#- Insert "Linux" at index 1 in systems = ["Windows", "Mac"].

systems = ['windows','mac']
systems.insert(1,'linux')
print(systems)

#- Remove "Python" from topics = ["OS", "Python", "Cybersecurity"].

topics.remove('Python')
print(topics)

#searching and indexing
#- Find the index of "Mac" in systems = ["Windows", "Linux", "Mac"].

print(systems.index('mac'))

#- Count how many times 42 appears in nums = [10, 42, 5, 42, 7].

nums = [10, 42, 5, 42, 7]
print(nums.count(42))

#- Check if "Python" is in topics = ["OS", "Cybersecurity"].
print('python'in ['os','cybersecurity'])

#sorting and reversing
#- Sort nums = [5, 2, 9, 1] in ascending order.

nums =[5,2,9,1]
nums.sort()
print(nums)

#- Reverse the list topics = ["OS", "Python", "Cybersecurity"].

topics = ["OS", "Python", "Cybersecurity"]
topics.reverse()
print(topics)

#- Sort names = ["bhushan", "Alice", "Zara"] ignoring case.

names = ["bhushan", "Alice", "Zara"] 
names.sort()
print(names)

#copy and clearing
#- Copy topics into a new list backup_topics.

backup_topics = topics.copy()
print(backup_topics)

#- Clear all elements from nums = [1, 2, 3].

nums = [1,2,3]
nums.clear()
print(nums)

#- Use slicing to copy the first 3 elements of nums = [10, 20, 30, 40, 50]

nums = [10, 20, 30, 40, 50]
print(nums[:3])

#extension and combination
#- Extend topics = ["OS"] with ["Python", "Cybersecurity"].

topics = ['os']
topics.extend(['python','cybersecurity'])
print(topics)

#- Combine a = [1, 2] and b = [3, 4] into one list.

a = [1,2]
b = [3,4]
a.extend(b)
print(a)

#- Use .extend() vs + operator — what’s the difference

a= [1,2,3]
b =[4,5,6]
print(a+b)   #create a new list
a.extend(b)  #update the given list
print(a)
print(a+b)

# filtering and comprehension
#- Create a new list with only even numbers from nums = [1, 2, 3, 4, 5, 6].

nums = [1,2,3,4,5,6]
nlist =[]
for i in nums:
    if i %2==0:
        nlist.append(i)
print(nlist)

#- Filter out all strings shorter than 4 characters from .

words = ["OS", "Linux", "RAM", "CPU", "Python"]
filword = []

for word in words:
    if len(word)>=4:
        filword.append(word)
print(filword)

#- Convert all elements in topics = ["os", "python", "security"] to uppercase using a loop.

topics = ["os", "python", "security"]
upper = []

for topic in topics:
    upper.append(topic.upper())
print(upper)

#- Access the second element of the second list in matrix = [[1, 2], [3, 4], [5, 6]].
matrix = [[1, 2], [3, 4], [5, 6]]
print(matrix[1][1])

#- Flatten matrix = [[1, 2], [3, 4], [5, 6]] into a single list.

matrix = [[1, 2], [3, 4], [5, 6]]
single = []

for i in matrix:
    for j in i:
        single.append(j)
print(single)

#- Count how many sublists contain the number 4.

matrix = [[1, 2], [3, 4], [4, 5, 6], [7, 8]]
count=0

for sublist in matrix:
    count=count+sublist.count(4)
print(count)

# advanced manipulation
# Remove duplicates from nums = [1, 2, 2, 3, 4, 4, 5] using a loop.

nums = [1, 2, 2, 3, 4, 4, 5]
rlist = []

for i in nums:
    if i not in rlist:
        rlist.append(i)
print(rlist)

#- Swap the first and last elements of data = [10, 20, 30, 40]

data = [10, 20, 30, 40]

data[0],data[-1] = data[0],data[-1]
print(data)

#- Rotate data = [1, 2, 3, 4] one step to the right → [4, 1, 2, 3]

data = [1,2,3,4]
last = data.pop()

data.insert(0,last)
print(data)

# rotating by n steps

data = [1,2,3,4]
n = 3
n = n % len(data)
rotated =data[-n:]+data[:-n]
print(rotated)

# rotate left by n steps

n = 3
n = n% len(data)
rotated = data[n:]+data[:n]
print(rotated)

value=data.pop(-2)
data.insert(0,value)
print(data)
    
#- Convert "Python is powerful" into a list of words.

string = "Python is powerful"
print(string.split())

#- Join ['OS', 'Python', 'Security'] into "OS-Python-Security" using .join().

topics = ['OS', 'Python', 'Security']
jtopics = '-'.join(topics)
print(jtopics)

#count how many vowels
count=0
vowels = 'aeiou'
for v in vowels:
    if v in jtopics:
        count+=1
print(count)

# sorting with custon logic
#- sort ["OS", "Python", "Security"] by length.

topic = ["OS", "Python", "Security"]
shorted = sorted(topic,key=len,reverse=True)
print(shorted)

#- Sort nums = [5, -1, 0, 3] in descending order.

nums = [5, -1, 0, 3]
nsort = sorted(nums,reverse=True)
print(nsort)

#- Sort ["apple", "Banana", "cherry"] ignoring case sensitivity.

flist = ["apple", "Banana", "cherry"] 
fsort = sorted(flist)
print(fsort)