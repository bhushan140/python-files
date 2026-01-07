class BankAccount:
    bank_name = 'IDFC'
    def __init__(self,balance):
        self.balance = balance
    def deposit(self,ammount):
        if ammount>0:
            self.balance+=ammount
        else :
            print('invalid ammount')
    def withdraw(self,ammount):
        if ammount<self.balance:
            self.balance-=ammount
        else:
            print('insaficent ammount')
    def details(self):
        print(f'Bank Name is {self.bank_name} and balance is {self.balance}')
ac1 = BankAccount(1000)
ac1.deposit(200)
ac1.details()
ac1.withdraw(100)
ac1.details()

#getting and setting marks
class Student:
    def __init__(self,name,marks=0):
        self.name = name
        self.__marks = marks
    def set_marks(self,m):
        if 0<=m<=100:
            self.__marks = m
        else:
            print('marks should be between 0 and 100')
    def get_marks(self):
        return self.__marks
s1 = Student('bhushan',65)
print(s1.name,s1.get_marks())
s1.set_marks(94)
print(s1.name,s1.get_marks())

#gettin and setting balance 

class BankAccount:
    def __init__(self,name,balance=0):
        self.name = name
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def set_balance(self,new):
        if new>0:
            self.__balance = new
        else:
            print('invalid')  

u1 = BankAccount('bhushan')
print(u1.name,u1.get_balance())
u1.set_balance(29999)
print(u1.get_balance())

#getting and setting using decreator

class Bankaccount:
    def __init__(self,name,balance=0):
        self.name= name
        self.__balance = balance
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, value):
        self.__balance = value

s1 = Bankaccount('bhushan')
print(s1.balance)
s1.balance = 1000
print(s1.balance)

#using classmethod

class Bank_Account:
    bank = 'IDFC'
    def __init__(self,balance=0):
        self.__balance = balance 

    def deposit(self,ammount):
        self.__balance+=ammount
    @property
    def balance(self):
        return self.__balance
    @classmethod
    def change_bname(cls,new):
        cls.bank = new

u1 = Bank_Account()
u2 = Bank_Account(20)
u1.deposit(1000)
u2.deposit(2000)
print(u1.balance)
print(u1.bank)
u1.change_bname('HDFC')
print(u2.bank)
print(u2.balance)    

#mathtools using static ,class and instance method

class MathTools:
    def square(self,x):
        return x*x
    @classmethod
    def description(cls):
        print('This is MathTools class')
    @staticmethod
    def is_even(num):
        if num%2 ==0:
            return True
        else:
            return False
    
num = MathTools()
print(num.square(3))
num.description()
print(num.is_even(3))        

#book class
class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
    @property
    def details(self):
        print(f'title: {self.title},Author: {self.author}')

b1 = Book('linux for biggener','willam')
b1.details
b2 = Book('python for biggener','aliee')
b2.details

#Student class
class student:
    def __init__(self,name,roll):
        self.name = name
        self.roll_number = roll
    @property
    def introduce(self):
        print(f'hi,i am {self.name}, roll number {self.roll_number}')
    
s1 = student('bhushan',29)
s2 = student('xyz',30)
s1.introduce
s2.introduce

#Bank Account
class BankAccount:
    def __init__(self,balance):
        self.__balance = balance
    def deposit(self,ammount):
        if ammount>0:
            self.__balance+=ammount
        else:
            raise ValueError
    def withdraw(self,ammout):
        if ammout<self.__balance:
            self.__balance-=ammout
        else:
            raise ValueError
    @property
    def showBalance(self):
        return self.__balance
    
    def setBalance(self,new):
        self.__balance = new
    
user1 = BankAccount(20)
user1.setBalance(1000)
user1.deposit(3000)
try:
   user1.withdraw(300)
except ValueError:
    print('insaficent balance')
 
print(user1.showBalance)

#calculator class
class calculator:
    def __init__(self,x,y):
        self.num1 = x
        self.num2 = y
    @property
    def add(self):
        return (self.num1+self.num2)
    @classmethod
    def show_Type(cls):
        print('this is a calculator class')
    @staticmethod
    def square(x):
        return x*x
cal = calculator(2,5)
print(cal.add)
cal.show_Type()
print(cal.square(2))

              
        