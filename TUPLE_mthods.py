#tuple
#count

t1 = (2,3,5,6,'hi',5,5,3)
print(t1.count(5))

#index
t2 = (34,4,6,9,98,'hello')
print(t1.index(5))

#other methods
tu1 = (1,23,3,4,5,22)
print(len(tu1))
print(max(tu1))
print(min(tu1))
print(sum(tu1))
print(sorted(tu1,reverse=True))

#any method
t1 =(1,0,00.0)
print(any(t1))

t2 =(1,9,6,'hi')
print(any(t2))

t3 = ('hi','')
print(any(t3))

t4 = ('')
print(any(t4))

t5 =(0,0,0)
print(any(t5))

t6 =(0,False)
print(any(t6))

t7 =()
print(any(t7))

#all method
t1 =('')
print(all(t1))

t2 =()
print(all(t2))

t3 = (0,0,0)
print(all(t3))

t4 =('hi','')
print(all(t4))

t5 = (1,2,3)
print(all(t5))

t6=('hi','hello')
print(all(t6))

t7 =(1,3,0,44)
print(all(t7))


