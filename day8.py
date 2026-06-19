class BankAccount:
    bank_name="SBI"
    def __init__(self,owner,balance=0):
        self.owner =owner
        self.balance=balance
    def deposite(self,amount):
        self.balance += amount
        return self.balance
tom=BankAccount("Tom",1000)   
ketan=BankAccount("ketan")
tom.deposite(5000)
print(tom.balance)
print(ketan.balance)
 
class BankAccount:
    bank_name="SBI"
    def __init__(self,owner,balance=0):
        self.owner =owner
        self.balance=balance
    def withdrow(self,amount):
        self.balance -= amount
        return self.balance
tom=BankAccount("Tom",1000)   
ketan=BankAccount("ketan")
tom.withdrow(5000)
print(tom.balance)
print(ketan.balance)

""" Inheritance - Reus a base class """
class Animal:
    def __init__(self,name):
        self.name=name
    def speak(self):
        return "..."
class Dog(Animal):
    def speak(self):
        return "Woof"
    
class cat(Animal): 
    def speak(self):
        return "meow"
rex=Dog("Rex")
print(rex.speak())
luna = cat("Luna")
print(luna.speak())
mystery=Animal("mystery")
print(mystery.speak())
    
  
 


# """
# class and object - Blueprint(class) -> instand (object)
# """
# class Dog:
#     def __init__(self,name,breed):
#         self.name=name
#         self.breed = breed
# rex =Dog("Rex","Labeador")
# kallu=Dog("Kallu","Desi")  
# kallu.name="Dogesh"   
# print(rex.name,rex.breed)
# print(kallu.name,kallu.breed)   

# # create a class student -name ,Rollno,Email
# wrong
# class student:
#     def __init__(self,Name,Roll,Email):
#         self.Name=Name
#         self.ROll=Roll
#         self.Email=Ellipsis
# name=student("Name","Krish")
# roll=student("Roll=","60")
# email=student("Email=","Krish@123.com")
# print(name.Name,roll.ROll,email.Email)

# """
# modules = pull in python standard libraries
# """
# import math
# from random import randint, choice,seed
# import datetime as dt
# import json


# print(math.pi)
# print(math.sqrt(144))
# print(math.ceil(4.1))
# print(randint(1,6))
# print(choice(["ROCK","PAPER","SCISSORS"]))
# today= dt.date.today()
# print(today)
# print(today.month)
# print(dt.date(2000,12,12))
# print(dt.time.today())
# new_year=dt.date(today.year,12,32)
# print(new_year)
# print(dt.date(2012,12,12))
# user={"name":"krish","skills":["c","c++"]}
# text=json.dumps(user)
# print("usser",user)
# print("user json=",text)
# back=json.loads(text)
# print(back)

# nums=[1,2,32,4,5] # map = apply to function a every item
# double=list(map(lambda n:n*2,nums))
# print(double)
# evens=list(filter(lambda n: n%2==0 ,nums))
# print(evens)

#  #lembda_function - throwaway functon you write inline(no def no name)
# def sequre_def(n):
#     return n*n
# sequare_lambda = lambda n : n*n
# print(sequre_def(10))
# print(sequare_lambda(10))


# add = lambda a,b:a+b
# print(add(2,3))
