





#  27.WAP to print sum of all the numbers present in a list.
list = [22, 54, 76, 87]
i = 0
result = 0
while i<len(list):
    result = result +list[i]
    i+=1
print(result) 












# 28.WAP to extract vowels and digits from the given string.
s = "python123"
i = 0
while i < len(s):
    if s[i] in 'aeiouAEIOU' or (s[i] >= '0' and s[i] <= '9'):
        print(s[i], end='')
    i += 1










# 29.write a program to count the number of digit in a given number 

a=345
count=0
while a>0:
    a=a//10
    count=count+1
print(count)    









# 30.WAPT get following o/p
#output = {'hai':3,'program':7,'python':6,'bye':3}

a = ['hai','program','python','bye'] 
i = 0
d = {}  
while i<len(a):
    d[a[i]] = len(a[i])
    i+=1
print(d) 


# note : d is initialized as an empty dictionary {}.









#31. write a program to get following output 

#output = {'hai':'iah','program':'margorp'}



a = ['hai','program']
out = {}
i = 0
while i < len(a):
    out[a[i]]= a[i][::-1]
    i += 1
print(out)  









#32. WAPT find factorial of given number
# 4! = 4*3*2*1 = 24 

num=4
i =1
fact = 1
while i<=num:
    fact=i*fact
    i=i+1
print(fact)  







#33. write a program to reverse the given number 
num=123
r=0
while num!=0:
    rem=num%10  
    r=r*10+rem
    num=num//10
print(r)




#34. Write a program to reverse given string    

s='python'
r=''
i=len(s)-1    # Start from the last index
while i>=0:
    r=r+s[i]  # append 
    i-=1
print(r)









#35. write a program to check given number is palindrome or not 

a=171
r=0
temp=a
while a!=0:
    rem=a%10
    r=r*10+rem
    a=a//10
if temp==r:
    print('number is palindrome')
else:
    print('number is not palindrome')       



# 36.print even numbers from 1 to 20 

i=2
while i<=20:
    print(i)
    i=i+2

# 37.print odd numbers from 1 to 20

i=1
while i <= 20:
    print(i)
    i=i+2

# 38.print first 10 natural numbers and their squares

i=1
while i<=10:
    print(i , 'square is:' , i*i)
    i=i+1

# 39.print sum of first 5 natural numbers

i=1
total=0
while i <=5:
    total=total+i
    i=i+1
print('sum =', total)

# 40.print sum of digits of a number

num=981
sum=0
while num >0:
    sum = sum + num%10
    num = num // 10
print('sum of digits: ',sum)



# 41.count number of digits in a number 

num=981
count=0
while num >0:
    count=count+1
    num = num //10
print('no of digits: ' , count)

# 42.find largest digit in a number 

num=987
largest=0
while num > 0:
    digit = num % 10
    if digit > largest:
        largest=digit
    num = num//10
print('largest digit :' , largest)


# 43. find smallest digit in a number

num=985
smallest=9
while num >0:
    digit = num %10
    if digit < smallest:
        smallest=digit
    num = num //10
print('smallest digit :' , smallest)


# 44.print sum of even numbers from 1 to n 

n=10
i=1
sum=0
while i <= n:
    if i %2==0:
        sum = sum + i
    i=i+1
print('sum of even numbers :' , sum)


# 45.count even and odd digits in number 

num=98564
even=odd=0
while num >0:
    digit = num%10
    if digit%2==0:
        even = even +1 
    else:
        odd = odd + 1
    num = num //10
print('even digits :' , even)
print('odd digits :' , odd)


# 46.print product of digits in a number

num=23
product=1
while num >0:
    product = product *num%10
    num = num //10
print('product of number is : ' , product)


# 47. find the difference between sum of even and odd digits

num = 97841
even_sum = 0 
odd_sum =0
while num >0:
    digit = num %10
    if digit % 2 == 0:
        even_sum = even_sum + digit
    else:
        odd_sum = odd_sum + digit
    num = num // 10 
print('difference is :' , abs(even_sum - odd_sum))


# 48.find sum of cubes of digits 

num = 45
sum = 0
while num >0 :
    digit =num%10
    sum = sum + digit **3
    num = num //10
print('sum of cubes :' , sum)



# 51.simple logic system 

username='scott'
password='tiger'
i=0
while i <=3:
    u=input('enter username:')
    p=input('enter password:')
    if u==username and p==password:
        print('Login successful')
    else:
        print('Invalid credentials')
    i=i+1
else:
    print('Account Locked')


#  note : You're allowing 4 attempts (i <= 3)


# 52.ATM project

pin = "1234"
balance = 1000.0
attempts = 0

# PIN authentication using while
while attempts < 3:
    entered = input("Enter PIN: ")
    if entered == pin:
        break
    else:
        print("Wrong PIN.")
        attempts += 1
else:
    print("Account locked.")
    exit()

# Main menu using while
while True:
    print("\n1. Balance\n2. Deposit\n3. Withdraw\n4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        print(f"Balance: {balance:.2f}")
    elif choice == "2":
        amt = float(input("Deposit: "))
        balance += amt
    elif choice == "3":
        amt = float(input("Withdraw: "))
        if amt <= balance:
            balance -= amt
        else:
            print("Insufficient funds.")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option.")





