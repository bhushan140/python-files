string = 'pyton is a programming language'
string2 = 'language'
res = string2 in string
print(res)

li = [100, 200, 'smith',3000]
li2 = 'smith'
res = li2 in li
print(res)

t1 = (100, ('anil', 299),'raj')
t2 = ('anil' , 299)
res=t2  in t1
print(res)

s1 = {2990, ('rohit', 2349),  'khoil'}
s2 = 'khoil'
res = s2 in s1
print(res)
print('khoil' in s1)


