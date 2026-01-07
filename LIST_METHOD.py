#list methods in python
#append()

nlist = [1,3,5,6]
nlist.append({'hi',3,5,34})
print(nlist)

nlist.append(2)
print(nlist)

nlist.append('hello')
print(nlist)

nlist.append([8,98,6])
print(nlist)

nlist.append(('hi',34,4))

#extend method

elist = [2,4,5,6]
elist.extend({34,45,6})
print(elist)

elist.extend(('hi','hello',3,5,2))
print(elist)

#insert

inlist = [23,53,'hello',34,343]

inlist.insert(3,{'hi',3,345, })
print(inlist)
inlist.insert(3,[3,'python world'])
print(inlist)

#remove

relist = [1,34,64,['hi'],34]
relist.remove(['hi'])
print(relist)
relist.remove(34)
print(relist)
relist.remove(34)
print(relist)

# pop 

plist = [2,34,53,3]
plist.pop()
print(plist)

plist.pop(2)
print(plist)
plist.pop(1)
print(plist)

#clear

cllist = [['jio'],'hi',3,{'3',3},('hi',8)]
cllist.clear()
print(cllist)

#index

ilist =[1,23,1,34,5]
print(ilist.index(1))
print(ilist.index(34))

#count

colist = [1,3,1,1,1,1,' ',' ',' ']
print(colist.count(1))
print(colist.count(' '))
print(colist.count('i'))

# sort

slist = [23,53,53,13,6,64,100]
slist.sort()
print(slist)
slist.sort(reverse=True)
print(slist)
slist.sort(reverse=False)
print(slist)

string = 'Hello World and python 1'
stlist = string.split()
stlist.sort()
print(stlist)
stlist.sort(reverse=True)
print(stlist)

# reverse

rlist = [2,{34,34},53,1,34,'hi']
rlist.reverse()
print(rlist)

#copy

cplist = [2,34,5,67,7,8,9,6,0]
nelist =cplist.copy()
print(nelist)

#other methods

print(len(cplist))
print(max(cplist))
print(min(cplist))
print(sum(cplist))
print(sorted(cplist))
print(all(cplist))
print(any(cplist))

exlist = [1,34]
exlist.extend('29')
print(exlist)