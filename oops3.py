#inheritance
#single level inheritance
#simple example

class employe:   #parent class
    def display(self):
        print('this is parent child')
class developer(employe): #child class
    def show(self):
        print('this is child class')
e1 = developer() #callin child class
e1.display() #assing both parent and child method
e1.show()

# bank example

class bank:
    @property
    def account_balance(self):
        print('account balance')
class saving_account(bank):
    @property
    def interest(self):
        print('saving_account')
b = saving_account()
b.account_balance
b.interest

#bank example 2

class bank:
    
    def __init__(self,acctno,balance):
        
        self.acctno = acctno
        self.balance = balance
    @property
    def details(self):
        print(f'account number:{self.acctno},account balance : {self.balance}')
class saving_account(bank):
    
    def deposite(self,ammount):
        if ammount>0:
            self.balance+=ammount
            print(f'deposited ammount:{ammount}')
            print(f'update balance:{self.balance}')
        else:
            print('no ammount as detacted')
        
b = saving_account(1234567890,10000)
print(b.acctno)
print(b.balance)
b.deposite(1000)

b2 = bank(123,1)
b2.details

#bank example 3
class bank:
    def __init__(self,acctno,balance):
        self.acctno = acctno
        self.balance = balance
    def account_details(self):
        print(f'account number:{self.acctno()},balance:{self.balance}')
class saving_account(bank):
    def withdraw(self,ammount):
        if ammount<=self.balance:
            self.balance -= ammount
            print(f'ammount:{ammount}\nupdated balance:{self.balance}')

        else:
            print('insaficient fund')

u = saving_account(1242,10000)
u.withdraw(10000)

#employee - manager example

class employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
class manager(employee):
    def __init__(self, emp_id, name,dep):
        super().__init__(emp_id,name)
        self.department = dep


m = manager(1,'name','sales')
print(m.department,m.emp_id,m.name)



#vehicle -car example

class vehicle:
    def start(self):
        print('car is started')
class car(vehicle):
    def drive(self):
        print('car is moving')
car1 = car()
car1.start()
car1.drive()

#bank Account example

class Bankaccount:
    def __init__(self,balance):
        self.balance = balance
    def deposit(self,ammount):
        self.balance+=ammount
    def withdraw(self,ammount):
        self.balance-= ammount
class savingaccount(Bankaccount):
    def add_interest(self,per):
        self.balance+=self.balance*per/100
    def get(self):
        return self.balance
b1=savingaccount(1000)
b1.add_interest(30)
b1.deposit(1000)
b1.withdraw(500)
print(b1.get())

#student - grade example

class student:
    def __init__(self,name,roll_no):
        self.name = name 
        self.roll_no = roll_no
class gradestudent(student):
    def __init__(self, name, roll_no,degree):
        super().__init__(name, roll_no)
        self.degree =degree
    def sdetails(self):
        print(f'student : {self.name}\n roll_no : {self.roll_no} \n degree : {self.degree}')

st = gradestudent('bhushan',29,'be')
st.sdetails()

#animal-dog
class animal :
    def __init__(self,name):
        self.name = name
        print('hi',self.name)
    def sound(self):
        print('some generix sound')
class dog(animal):
    def __init__(self, name,bread):
        super().__init__(name)
        self.brad = bread
      
        
    def sound(self):
        print(f'{self.name} barks')
a = dog('jercy','siw')
a.sound()

#multiple inheritance in python
#example 1

class father:
    def skills(self):
        print('fater: driving, reparing')
class mother:
    def skills(self):
        print('mother: cooking, teaching')
class child(mother, father):
    def my_skills(self):
        print('child: coding')

c = child()
c.skills()

c.my_skills()

#example 2

class Engine:
    def start_enging(self):
        print('engine started')

class musicsystem:
    def play_music(self):
        print('playing music')

class car(Engine,musicsystem):
    pass
c = car()
c.start_enging()
c.play_music()

#example 3

class person:
    def details(self):
        print('hi person')
class employee:
    def work(self):
        print('work in cyber')
class manager(person,employee):
    def show_all(self):
        self.details()
        self.work()
        print('manager:manges team')

m = manager()
m.show_all()    

#multi level inheritance

class GrandParent:
    def house(self):
        print('grandParent: owns a big house')

class parent(GrandParent):
    def car(self):
        print('parent: owns a car')

class child(parent):
    def bike(self):
        print('child own a bike')

c = child()
c.house()
c.car()
c.bike()

#example 1

class animal:
    def eat(self):
        print('eats meat')
class mammal(animal):
    def walk(self):
        print('mammal walk')
class dog(mammal):
    def bark(self):
        print('dog barkes')

d = dog()
d.eat()
d.walk()
d.bark()

#hirachical
#ecxample

class Animal:
    def eat(self):
        print('animal eats food')

class dog(Animal):
    def bark(self):
        print('dog barks')
class cat(Animal):
    def meow(self):
        print('cat meows')
class cow(Animal):
    def moo(self):
        print('cow moos')

d = dog()
c = cat()
cw = cow()

d.eat()
d.bark()

c.eat()
c.meow()

cw.eat()
cw.moo

#example 2

class vechile:
    def start(self):
        print('drive')
class car(vechile):
    def drive(self):
        print('driving a car')

class bike(vechile):
    def ride(self):
        print('bike rides')

class Truck(vechile):
    def load(self):
        print('we should load a truck')

c = car()
c.start()
c.drive()

b = bike()
b.ride()
b.start()

t = Truck()
t.load()
t.start()

#bytes 
b = bytes([64,65,67])
print(b)

b = bytearray([64,65,67])
print(b)



fs = list({1,2,3,4})
print(type(fs))
print(fs)

a = (i for i in range(1000))
print(a)
print(type(a))
print(type(print))
print(type(t))