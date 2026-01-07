# number analyzer cli

enlist =eval(input('enter the list of numbers:'))
count =0
sum = 0
maxi = 0
mini = None

for i in enlist:
    sum+=i
    count += 1
    if i>maxi:
        maxi = i
    elif mini==None or i<mini:
        mini = i
print(count)
print(sum)
print(f'avg={sum/count}')
print(maxi)
print(mini)
