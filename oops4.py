#abstraction in python

from abc import ABC, abstractmethod

class Vechicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vechicle):
    def start(self):
         print('car engine starts with a key')

class Bike(Vechicle):
    def start(self):
        print('bike starts with a self-start button')

#usage

v = Car()
v.start()

#payment system

class Payment(ABC):

    @abstractmethod
    def pay(self,amount):
        pass

class UPI(Payment):
    def pay(self,amount):
        print(f'paid {amount} using Credit/Debit Card')

class Card(Payment):
    def pay(self, amount):
        print(f'paid {amount} using credit/Debit card')

class Wallet(Payment):
    def pay(self,amount):
        print(f'paid {amount} using wallet')

p = UPI()
p.pay(500)

#file reader

class filereader(ABC):

    @abstractmethod
    def read(self):
        pass

class pdfreader(filereader):
    def read(self):
        print('reading rdf file')

class csvreader(filereader):
    def read(self):
        print('reading csv file')

class imagereader(filereader):
    def read(self):
        print('reading image file')

reader = csvreader()
reader.read()

#database connection

class database(ABC):

    @abstractmethod
    def connect(self):
        pass

class Mysql(database):
    def connect(self):
        print('connecting to mysql database..')

class mongodb(database):
    def connect(self):
        print('connecting to mongodb database')
    
s = mongodb()
s.connect()

        