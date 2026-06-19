tags = {"python","AI","python","ml"}
print(tags)
print("AI" in tags)
tags.add("rag")
tags.add("AI")
print(tags)
tags.discard("ml")
# empty = {}  --declares an empty dict not set
empty = set()
sigup = ["a@x.com","b@x.com","a@x.com"]
unique_signups = set (sigup)
print(unique_signups)
krish_skill = {"python","ai","ml","devlpos"}
kaj_skill = {"python","ml","git"}
print("BOth knoun=",krish_skill & kaj_skill)
print("Either knous=",krish_skill | kaj_skill)
print("Only krish=",krish_skill - kaj_skill)
print("Exacetly one=",krish_skill ^ kaj_skill)


# point =(3,4,5)
# print("point = ",point)
# print("point  =",point[0])
# print("point  =",len(point))
# # point[0] =0 will not work
# person = ("krish",34,"AI Consultant")
# name , age ,job =person
# print(f"Name:{name},Age : {age}, job : {job}")

# prices={
#     "coffee":120,
#     "juice":100,
#     "sandwich":150
# }
# order=["coffee","juice"]
# total=0
# for i in order:
#     total =total+prices[i]
# print("Bill=",total)    

# student = {
#     "name":"Rohit",
#     "age":20,
#     "vill":"gopalganj",
#     "marks":[88,87,98]
# }
# print("Name: ",student["name"])
# print("How many items in disk=",len(student))
# print(" 'age' in student=","age" in student)
# #print("missing value:",student["college"])
# print("missing value:",student.get("college"))


# queue =[]
# queue.append("Report.pdf")
# queue.append("invoice.pdf")
# queue.append("photo.pdf")
# print(f"{len(queue)} jobs waiting")
# for i in list[queue]:
#     print(queue.pop(0))
#     print(f"{len(queue)} job remening")    


# cart = ["milk","bread","water"]
# print("cart :",cart)
# print("first item of cart=", cart[0])
# print("first item of cart=", cart[-1])
# print("item of cart length=", len(cart))
# print("slice",cart[0:2])
# print("Milk in cart:","milk" in cart)
# cart[0]="coffee"
# print(cart)
# cart.append("rice")
# cart.insert(0,"tea")
# shoping_list = ["jam","oil"]
# cart.extend(shoping_list)
# print("After the mearse=",cart)
# demo=[1,2,3,4]
# demo.append([5,6,7,"Hello"])
# print(demo)
# demo=[1,2,3,4]
# demo.extend([6,7,8,"Hello",4.4])
# print(demo)
# print(demo.pop())
# print(demo)
# print(demo.remove(1))
# print(demo)
# del demo[0]
# print(demo)