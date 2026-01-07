
# n = 5
# for i in range(n):
#     for j in range(n):
#         if i == 0 or i == n-1 or j ==0 or j == n-1:
#          print('*', end='')
#         else:
#             print(' ', end='')
#     print()
# anum=3435
# count = 0
# temp = anum
# sum_cub = 0
# temp2 = anum
# while temp > 0:
#     count += 1
#     temp=temp//10
    
# print(count)   
# exit() 
# while temp2>0:
#     digit = temp2%10
#     sum_cub = sum_cub+digit**count
#     temp2=temp2//10
# if sum_cub==anum:
#     print('amstrom')
# else:
#     print('not amstrom')
row = 5
for i in range(1,row+1):
    for j in range(1,i+1):
        print(j,end=' ')
    print()

a = 'hello'+'world'
print(a)

a = 'hi'
b = 'hi'
print(a is b)
# b.append(20)
# a.append(30)
# print(b)
# print(id(b))
# print(id(a))