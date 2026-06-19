# class BankAccoubt:
#     def __init__(self,name,account_no,balance=0):
#         self.name=name
#         self.account_na=account_no
#         self.balance=balance
#     def withdrow(self,withdrow_ammount):
#         self.balance -= withdrow_ammount
#         return (f"Update balance={self.balance}")
#     def deposit(self,deposite_ammount):
#         self.balance -= deposite_ammount
#         return (f"Update balance={self.balance}")
# class Saving_Account(BankAccoubt):
#     def withdrow(self,withdrow_ammount):t
#         intrest_rate=self.balance - 6*.01
#         if self.withdrow_ammount <=30000:
#             self.balance -= withdrow_ammount
#             print("Cannot withdrow more then 30k=",intrest_rate,self.balance)
#         print("Can only withdrow 30k")
# class Current_Account(BankAccoubt):
#     def deposite(self,deposite_ammount):
#         print("Cannot withdrow any ammount")
#         intrest_rate=self.amount-2*.01
#         if self.amount <= 300000:
#             self.balance -= deposite_ammount
#             print("interest rate",intrest_rate,self.balance)
#         print("not deposite noer than 300k=",intrest_rate)
# class loan_Account(BankAccoubt):
#     def loan(self,ammount):
#         print("not withdrow")
# def show(label, func):
#     try:
#         func()
#     except Exception as e:      
#         print(f"{label:<20} -> {type(e).__name__}: {e}")
# show("NameError",         lambda: print(undefined_variable))       # never defined
# show("TypeError",         lambda: "3" + 5)                          # str + int
# show("ValueError",        lambda: int("abc"))                       # right type, bad value
# show("IndexError",        lambda: [1, 2, 3][10])                    # out of range
# show("KeyError",          lambda: {"a": 1}["b"])                    # missing dict key
# show("ZeroDivisionError", lambda: 1 / 0)                            # divide by zero
# show("AttributeError",    lambda: "hello".push("!"))                # strings have no push()
# show("FileNotFoundError", lambda: open("does_not_exist_12345.txt")) # missing file

# def to_init(text):
#     try:
#         return int(text)
#     except ValueError:
#         return None
# print(to_init(42))
# print(to_init("ABC")) 

def safe_divide(a,b):
    try:
        result = a / b
    except ZeroDivisionError:
        print(f"{a}/{b}:cannot divide by zero")
    else:
        print(f"{a}/{b}={result}")
    finally:
        print("ITS Done")
print(safe_divide(10,2))      
print(safe_divide(10,0))      

