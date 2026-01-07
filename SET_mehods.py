#set methods
#add mehod

s1 ={'apple','google'}
s1.add('microsoft')
print(s1)

s2 ={1,2,3,5,6}
s2.add('hi')
print(s2)

#update
s3 ={1,2,3}
s3.update([3,4],{2,33,4},('hi',3),'hello')
print(s3)

s4 = {1}
s4.update('pyhon','hllo')
print(s4)

#remove 
s5 = {10,39,40,34}
s5.remove(39)
print(s5)

s6 = {2,33,'hi',49}
s6.remove('hi')
print(s6)
s6.remove(49)
print(s6)

#discard
s7={'hello','hi',3,5,6,23,5}
s7.discard(3)
print(s7)

s7.discard('python')
print(s7)

#pop
s8 ={2,4,1,'hello'}
s8.pop()
print(s8)

s9 = {'hello','hi','python'}
s9.pop()
print(s9)

#clear 

s = {3,4,454,44,'jh',(3)}
s.pop()
print(s)
s.clear()
print(s)

#copy
s={3,4,5,3,('hi'),'hello'}
snew = s.copy()
print(snew)

#union
a = {3,4,5,'hi','hello',('h')}
b ={3,3,5,'hi',6,7,8}
print(a.union(b))

#intersection

a ={3,4,5,6,'hi',('hi')}
b={3,6,'hi',('hi'),7,9}
print(a.intersection(b))

# differenc

a = {3,4,5,6,7}
b = {5,4,9,99,00}
print(a.difference(b))

#symmetric difference

print(a.symmetric_difference(b))

#issubset

a={1,2,3,4,'hi'}
b={'hi',1,3,7,3,4,2,'hello'}
print(a.issubset(b))

#isdisjoint

a = {1,32,3,5,6,'hi'}
b ={22,44,55,66,'hi',33}
print(a.isdisjoint(b))

a ={2,4}
b ={33,44}
print(a.isdisjoint(b))