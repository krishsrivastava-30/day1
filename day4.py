n=5
while n>0:
    print(n)
    n=n-1
total=0
big_payment=0
for i in (120,750,300,500,90,1200):
    total +=i
    if i>=500:
        big_payment +=1
print("Total : RS=",total)
print("Big Payments=",big_payment)        

    

# import random
# count = 0
# six=0
# roll =int(input("Enter the number="))
# for i in range(roll):
#     i=random.randint(1,6)
#     print("Rolled=",i)
#     count +=i
#     if i == 6:
#         six +=1
# print("Total of all rolls=",count)
# print("Total no of six=",six)        
    
    
# secrat =42
# attempt =0

# while True:
#     num=int(input("Enter the guess number="))
#     attempt +=1
#     if secrat < num:
#         print("Your guess number is high")
#     elif secrat > num:
#         print("Your guess nummber is low")
#     else:
#         print("Your guess nummber is correct")   
#         break
# print("you get the answer in attempt=",attempt)         

# count=1
# while count <=5:
#     print(f"rep {count} of 5")
#     count +=1
# print("Done counting\n")    
# revcount=5
# while revcount>=1:
#     print(f"rep {revcount} of 1")
#     revcount -=1
# print("Done revcounting\n")    

# pending_order = ["ORD-101","ORG-102","ORD+103"]
# while pending_order:
#     order =pending_order.pop(0)
#     print(f"Processing {order}..shipping")
# print("All order processed\n")    

# print("TIny menu -type 'aquit' to leave")
# while True:
#     choice =input("Pick (status /help/quit)").strip().lower()
#     if choice == "quit":
#         print("bay bay")
#         break
#     elif choice == "status":
#         print("All system ups")
#     elif choice == "help":
#         print("commands :status,helps.quit")
#     else:
#         print(f"unknown command : {choice}")    
        
# for i in "AI":
#     print("Letter",i)
    
# students =["Asha","Rohan","Catan","diya"]
# for i in students:
#     print("List of student=",i)    
# total=0
# cart_price=[300,499,88,2000]
# for i in cart_price:
#     total +=i
# print(f"Total cart_price ={total}")    

# for rank,name in enumerate(students,start=1):
#     print(f"#{rank} : {name}")
    
    
# cart_price=[300,499,88,2000]
# for i in cart_price:
#     total =i *0.1
#     discount=i-total
#     print(f"Total cart_price ={discount}") 
    
# for i in range(1,11):
#     print(f"Table of 7* {i}={7*i}")
    
# order=[100,200,300,1200,43,55]
# for i in order:
#     if i>1000:
#         print(f"Big order:Rs {i}stoping")
#         break 
#     else:
#         print(f"small order:RS {i}")
# transaction =[300,500,303,-54,-664]
# income =0
# for i in transaction:
#     if i<0:
#         print(f"SKipp Refund:{i}")
#         continue
#     income +=i
# print(f"Total INcom :{income}")

# pin="123"
# x=int(input("Enetr the pin"))
# for i in range(1,4):
#   while True  
#     if i<=3:
#          print("Your attempts ")
#         if pin == x:
#             print("Correct pin")
#             break 
#         else:
#            print("Not correct pin")
#            break
#     else:
#         print("Your attempt is fail")  
    
# pin="123"
# attempt_left =0
# while attempt_left>0:
#     enter_pin=int(input("Enetr the pin="))
#     if pin==enter_pin:
#         print("Access grant")
#     attempt_left -=1
#     print("wrong pin")
# else:
#     print("your card blocked")

# for row in range(3):
#     for col in range(4):
#         print(row,col ,end="")
#     print("")    

# color=["Red","Blue"]
# sizes = ["s","m","l"]
# print("generating variants")
# for color in colors:
#     for sizes in sizes:
#         print(f"{color /}{sizes}")


# for i in range(1,101):
#     if i%3==0 and i%5==0:
#         print("Fizzbuzz",i)
#     elif i%5==0:
#         print("Buzz",i)
#     elif i%3==0:
#         print("fizz",i)
        
    