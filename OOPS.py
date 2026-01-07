class employee:
    name = 'smith'
    age = 30
    salary = 50000
    a = 5
#creating an object
emp1 = employee()
#accessing class atributes
emp1.name = 'arjun'#modifing the attributes

print(f'emplye name:{emp1.name}')
print(f'employe age:{emp1.age}')
print(f'employe salary:{emp1.salary}')
a = emp1.a
print(a)

class car:
    pass
car1 = car()
car1.name = 'range rover'
car1.price = 2
car1.brand = 'land rover'
print(f'to buy:{car1.name}\ncar belongs to :{car1.brand}')
print(f'car price in cr:{car1.price}')

class defult_car:
    cname = 'tata sierra'
    cbrand = 'tata'
    cprice = 12.5

car2 = defult_car()
car2.color = 'yellow'
# car2.cbrand = car2.color
name = car2.cname
print(f'car:{name}\nbrand:{car2.cbrand}\nprice:{car2.cprice}')
print(f'car_color:{car2.color}')

class laptop:
    brand = ""
laptop1 = laptop()
laptop1.brand = 'lenove'
modul=laptop1.modul='loq'
laptop.brand = 'dell'
print('class varibale',
      laptop.brand)
print(laptop1.brand)
print(laptop1.modul)

#calss varibale and object variable
class employee:
    company_name = 'jspindrs'
    office_loction = 'banglore'
#creating first employe object
emp1 = employee()
emp1.company = employee.company_name
emp1.name = 'alice'
emp1.job = 'sql developer'
print(f'company :{employee.company_name},\nthe{emp1.company_name} is well developed,\nits {emp1.company} is great')
print(f'name = {emp1.name} ,\nloctio = {employee.office_loction}')

#for class variable and object variable using function as object
class student:
    collage_name = 'reva'
    

    def details(self,sname='bhushan',marks='0'):
        self.name = sname
        self.mark = marks
        
    def dis(self):
        print(self.name)
        print(self.mark)
s1 = student()
print(s1.collage_name)
s1.details(marks=20)
s1.dis()
print(s1.mark)

#__init__ constructor method
class employee:
    company = 'tcs'
    def __init__(self,ename,age):
        self.ename = ename
        self.age = age

e1 = employee('albert',age = 30)
print(e1.ename)
print(e1.company)
print(e1.age)
e2 = employee('istan',age = 93)

class BankAccount:
    BankName = 'ICIC Bank'
    Bank_Ifcs = '0092HNM923'
    def __init__(self,name='xyz',acc_num='000000'):
        self.name = name
        self.acnum = acc_num
    def details(self):
        print(f'I am {self.name}, and I have an account in {self.BankName} and its ifse code is  {self.Bank_Ifcs} and my account number is {self.acnum}')
        
User1 = BankAccount('bhushan',990034239576)
# User1.name = 'dh'
print(User1.Bank_Ifcs,User1.BankName,User1.name)

user2 = BankAccount()
User1.details()
user2.details()

class Animal:
    kingdom = 'Animal Kingdom'
    def __init__(self,Aname,sound):
        self.name = Aname
        self.sound = sound
    def about(self,age = None):
        print(f'its {self.kingdom} in it we have {self.name} and it {self.sound}')
        self.age = age
        print(f'and its age is {self.age}')
animal1 = Animal('lino','ror')
animal1.about()
animal2 = Animal('big cat','meow')
animal2.about(10)

#default constructor

class car:
    def __init__(self):
        self.brand = "unknown"
        self.modul = 'unknown'
car1 = car()
print(car1.brand,car1.modul)


class car:
    def __init__(self):
        pass
    def detil(self):
        self.name = 'unknown'
        self.brand = 'unknown'
car1 = car()
car1.detil()
print(car1.name)

#parametrized constructor

class car:
    def __init__(self,brand,modul):
        self.brand = brand
        self.modul = modul
car1 = car('audi','2020')
print(car1.brand,car1.modul)

#types of varibel
# instance variable
class employe:
    def __init__(self,ename,sal):
        self.ename = ename #instance varibel
        self.sal = sal #instance varibel
    def display(self):
        print(self.ename,self.sal)

e1 = employe('elit',39900)
e2 = employe('dazi',3999)
print(e1.ename,e2.ename)
print(e1.sal,e2.sal)   
e1.display()
e2.display()     

# class varibel
class employe:
    company = 'blue dart'
    established = 1999
    def employ(self,name):
        self.name = name
    def display(self):
        print(f'company : {self.company}\nfounded : {self.established}',"they are class variable")
        print(f'employe name: {self.name} ','its object variable')
e1 = employe()
e1.employ('bhushan')
e1.display()
print(e1.company)  # class varibal

#modifing the members of object

class BankAccount:
    def __init__(self,accout_holder,balance):
        self.account_holder = accout_holder
        self.balance = balance
    def deposit(self,ammount):
        if ammount>0:
            self.balance +=ammount
            print(f'Deposit of {ammount} , is sucesfull \nthe new balance is {self.balance}')
        else:
            print('Deposit ammount should be positive')
acc1 = BankAccount('arjun',0)
print(acc1.balance) #befor deposit
acc1.deposit(3000)
print(acc1.account_holder,acc1.balance) # after deposit

#class method which is used to acces and modifing the members of an class

class employe:
    company = 'jspiders'

    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company
#befor changing the value
print(f'before change:{employe.company}')
#callin class method
employe.change_company('IBM')
#after change
print(f'after change:{employe.company}')        
    

class BankAccount:
    bankName = "Globel Bank"
    def __init__(self,auser,balance = 0):
        self.auser = auser
        self.balance = balance
    @classmethod
    def change_bankName(cls,new_name):
        cls.bankName = new_name
        print(f'bankName change to :{cls.bankName}')
b1 = BankAccount('bhushan',2000)
print(b1.bankName)
b1.change_bankName('IDFC')
print(b1.bankName,b1.auser)

b2 = BankAccount('bhuahan')
print(b2.bankName)

#static metho
class animal:
    group = 'linons group'
    def __init__(self):
        self.name = 'linos'
        self.leader = 'scar face'
    @classmethod
    def change_group(cls,new):
        cls.group = new
    @staticmethod
    def queen(name):
        return f'queen is {name}'

stack = animal()
print(stack.group,stack.leader)
stack.change_group('big cats')
print(stack.group,stack.name)
print(stack.queen('sira'))
        
#encapsulation 

class bankaccount:
    def __init__(self,name,balance=0):
        self.name = name
        self.__balance = balance
    def deposit(self,ammout):
        if ammout>0:
            self.__balance+=ammout
        else:
            print('ammout should be greater than 0')
    def withdrawal(self,ammout):
        if ammout<self.__balance:
            self.__balance-= ammout
        else:
            print('insaficient ammount')
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def set_balance(self,new):
        self.__balance = new
        

u1 = bankaccount('bhushan')
try:
    print(u1.__balance)
except AttributeError:
    print('its a private you cant acces it directly')
u1.deposit(10000)
u1.withdrawal(1000)
print(u1.balance)
u1.set_balance = 1000
print(u1.balance)





        



    
        