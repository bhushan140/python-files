#write a function greet(name) that prints 'hello, <name>'!

def greet(name):
    print(f'hello,{name}!')
greet('bhushan')

#Create a function add_numbers(a,b) that returns the sum of two numbers

def add_numbers(a,b):
    return a+b
print(add_numbers(3,4))

#write a function is_even(n) that returns True if n is even,otherwise false

def is_even(n):
    if n%2 == 0:
        return True
    else:
        return False
    
print(is_even(3))

#define a function factorial(n) using recursion

def factorila(n):
    fact = 1
    for i in range(1,n+1):
        fact*=i
    return fact

print(factorila(5))

#write a function count_vowel(s) that returns the numbers of vowels in a string

def count_vowel(s):
    string = s
    vowel = 'aeiouAeiou'
    count = 0
    for ch in string:
        if ch in vowel:
            count+=1
    return count
print(count_vowel('aeioup'))

#create a function reverse_list(lst) that returns the reversed list without using slicing

def reverse_list(lst):
    l = lst
    rl = []
    i = len(l)-1
    while 0<= i < len(l):
        rl.append(l[i])
        i-=1
    return rl
a = [1,2,3,4,5]
print(reverse_list(a))

#write a function fibonacci(n) that returns the first n fibonacci numbers

def fibonacci(n):
    a=0
    b=1
    i = 0
    while i <n:
        print(a,end=' ')
        a,b = b,a+b
        i=i+1

fibonacci(10)
print()
#define a function unique_elements(lst) that returns a list of unique elements from lst.

def unique_elements(lst):
    return list(set(lst))
a = [2,3,22,3,2,3,4,3,12]
print(unique_elements(a))

#write a function is_palindrome(s)

def is_palindrome(s):
    s = s.replace(' ','')  
    s = s.replace(',','')
    s = s.lower()
    if s == s[::-1]:
        return True
    else:
        return False
print(is_palindrome('M, om'))

#Define a function apply_operation(lst, func) that applies a given function func to each element of lst.

def apply_operation(lst,func):
    result = []
    for i in lst:
        result.append(func(i))
    return result
def square(x):
    return x*x
def to_upper(s):
    return s.upper()
num = [1,2,3,4]
print(apply_operation(num,factorila))

#write a function safe_divide(a,b) that divides a by b but returns 'error:Division by Zero' if b == 0.

def safe_divide(a,b):
    try:
        c = a/b
    except ZeroDivisionError as e:
        print(f'error: {e}')

    else:
        print(c)
    finally:
        print('division complet')

safe_divide(3,1)

#create a function flatten_list(nested_list) that flattens a list of lists into a single list

def flatten_list(nested_list):
    ls = nested_list
    nls = []
    for i in ls:
        try:
           nls.extend(i)
        except TypeError:
            nls.append(i)
    return nls
a = [[1,2,3],[2,3,4],2]
print(flatten_list(a))

#write a function longest_word(sentence) that returns the longest word in a sentence

def longest_word(sentence):
    words = sentence.split()
    longest = max(words,key=len)
    return longest
a = 'i am you'
print(longest_word(a))

#define a function find_duplicates(lst) that return all elements that appear more than once

def find_duplicates(lst):
    count = []
    deplicates = set()
    for i in lst:
        if i in count:
            deplicates.add(i)
        else:
            count.append(i)
    return list(deplicates)
a = [1,1,2,3,3,3,76,33,1.,1]
print(find_duplicates(a))
    
#write a function multiply_list(lst) that returns the product of all numbers in list

def multiply_list(lst):
    pro = 1
    for i in lst:
        pro *= i
    return pro
a = [1,3,5,4]
print(multiply_list(a))

#define a function max_of_three(a,b,c) that returns the largest of three numbers

def max_of(a,b,c):
    if a>b and a>c:
        print(f'{a} is gretest')
    elif b>a and b>c:
        print(f'{b} is max')
    else:
        print(f'{c} is max')
max_of(10,4,3)

#write a function greet_user(name,age) that prints
def greet_user(name,age):
    print(f'hello {name}, you are{age} years old')
greet_user('bhushan',22)

#write a function word_count(sentence) that returns a dictionary of word frequencies

def word_count(sentence):
    words = sentence.split()
    dic = {}
    for word in words:
        s = words.count(word)
        dic[word] = s
    return dic
print(word_count('i am you i'))

#define a function sum_of_digits(n) that returns the sum of digits of a number

def sum_of_digits(n):
    sum = 0
    while n>0:
        sum +=n%10
        n = n//10
    return sum
print(sum_of_digits(123))

#create a function capitalize_word(sentence) that capitalizes the first letter of each word

def capitalize_word(sentence):
    return sentence.title()
print(capitalize_word('i am you'))

#write a function is_anagram(s1,s2) that checks if two strings are anagrams

def is_anagram(s1,s2):
    return sorted(s1.replace('',' ').lower()) == sorted(s2.replace('',' ').lower())
print(is_anagram('listen','silent'))

#create a function group_by_length(words) that groups words by their length inta a dictionary

def group_by_length(words):
    """
    Groups words by their length into a dictionary.
    """
    grouped = {}
    for word in words:
        length = len(word)
        if length not in grouped:
            grouped[length] = []
        grouped[length].append(word)
    return grouped

words = ['hi','hy','hello']
print(group_by_length(words))

#write a function safe_int(s) that converts a string to an integer,but returns 'invalid input' if conversion fail

def safe_int(s):
    try:
       c = int(s)
    except ValueError :
        return 'invalid'
    else:
        return c
print(safe_int('2'))

#define a function chunk_list(lst,size) that splits a list into chunks of given size

def chunk_list(lst,size):
    if size<= 0:
        return 'error: size must by greater than 0'
    chunks = []
    for i in range(0,len(lst),size):
        chunks.append(lst[i:i+size])
    return chunks
print(chunk_list([2,4,1,12,3,2,1],2))

#write a function rotate_list(lst,k) that rotates the list to the right by k positions

def rotate_list(lst,k):
    if  not lst:
        return []
    k = k % len(lst)
    return lst[-k:] +lst[:-k]
a = [1,2,3,4,5,6,7,8]
print(rotate_list(a,3))

#create a function nested_sum(lst) that sums all numbers in a nested list

def nested_sum(lst):
    total = 0
    for item in lst:
        if isinstance(item,list):
            total += nested_sum(item)
        else:
            total += item
    return total

a=[3,2,[3,3,4,6]]
print(nested_sum(a))
