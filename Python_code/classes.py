# A class is like a blueprint for creating objects. An object has properties and methods (functions) associated with it. Almost everything in Python is an object


#Create class
class User:
    #Constructor
    def __init__(self,name,age, phone):
        self.name =name
        self.phone =phone 
        self.age=age


    def greeting(self):
        return f'My name is {self.name}. I am {self.age}.'
    
    def has_birthday(self):
        self.age+=1

#Extend class
class Customer(User):
    def __init__(self,name,age, phone):
        self.name =name
        self.phone =phone 
        self.age=age
        self.balance=0

    def set_balance(self,balance):
        self.balance=balance

    def greeting(self):
        return f'My name is {self.name}. I am {self.age}. My balance is {self.balance}'


#  Init user object
brad = User('Chhavi Singh',22,'9999999999')

kam= Customer('Pooja','9999999999',21)
kam.set_balance(500)
print(kam.greeting())

brad.has_birthday()
print(brad.greeting())
