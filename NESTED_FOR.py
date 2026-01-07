# to print gride 4x4 of * 

for i in range(4):
    for j in range(4):
        print('*',end='')
    print()  

# to print rigth angel tringle of numbers

row = 5
for i in range(1,row):
    for j in range(1,i+1):
        print(f'{j:2}',end="")
    print()

# to print a pattern of letters:

row = 5
for i in range(1,row):
    for j in range(1,i+1):
        print(chr(96+j), end=' ')
    print()       

# to print a squre of numbers where each rows is 1 to 5

row = 5
for i in range(1,row+1):
    for j in range(1,row+1):
        print(f'{j**2}', end=' ')
    print()

# to print a 5x5 grid where each cell countains the sum of its row and column

row = 5
col = 5
for i in range(row):
    for j in range(col):
        print(f'{i+j}',end=' ')
    print()    

#- Generate all (i, j) pairs where 1 ≤ i, j ≤ 4 and i ≠ j.

for i in range(1,5):
    for j in range(1,5):
        if i != j:
            print(f'({i},{j})')
       

#- Print all unique pairs from a list of names (no repeats or reversals).

name =["Alice", "Bob", "Charlie", "Diana"]

for i in range(len(name)):
    for j in range(i+1,len(name)):
        print(f'({name[i]},{name[j]})')

# - Print all 2-digit numbers using two nested loops (first digit ×10 + second digit).

for i in range(1,5):
    for i in range(0,5):
        print(f'{i*10+j}', end=' ')
    print()
    print()
# - Print a checkerboard pattern using # and .

rows = 8
cols = 8
 
for i in range(8):
    for j in range(8):
        if (i+j)%2 == 0:
            print('#',end ='')
        else:
            print('.',end = '')
    print()            

#- Write a program to print a 4x4 grid of * symbols.

for i in range(4):
    for i in range(4):
        print('*',end=' ')
    print()

# - Print a right-angled triangle of stars with 5 rows.

for i in range(5):
    for j in range(i+1):
        print(j,end='')
    print()

#- Generate a number triangle

for i in range(1,4):
    for j in range(1,i+1):
        print(j,end=' ')
    print()

#- Print a multiplication table from 1 to 5.

for i in range(1,6):
    for j in range(1,11):
        print(f'{i}x{j}={i*j}')
    print('-'*15)

#- Create a checkerboard pattern of # and . for a 6x6 grid.

for i in range(1,6):
    for j in range(1,7):
        if j%2==0:
            print('#',end='')
        else:
            print('.',end='')
    print()    

#- Generate a pattern of alphabets 

for i in range(1,5):
    for j in range(1,i+1):
        print(64+j,end=' ')
    print()    

#- Print a triangle of stars aligned to the right.

rows = 5
for i in range(1,rows+1):
    for space in range(rows-i):
        print(' ',end='')
    for star in range(i):
        print('*',end='')

    print()

# - Create a pattern where each row contains the same number repeated:

for i in range(1,5):
    for j in range(i):
        print(i,end='')
    print()

#- Print a grid where each cell shows its row and column index.

for i in range(6):
    for j in range(6):
        print(i+j,end=' ')
    print()

#- Print a square of size n with a hollow center.

n = 5
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j ==0 or j == n-1:
         print('*', end='')
        else:
            print(' ', end='')
    print()

#- Print a grid where each cell shows its row and column index

for i in range(5):
    for j in range(5):
        print(f'({i},{j})' ,end='')
    print()
