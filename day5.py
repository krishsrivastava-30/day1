def mark_user(**kwargs):
    print("kwargs is a disk=",kwargs)
    return kwargs
mark_user(name="krish",age=20, city="Gopalganj")
mark_user(name="Ben")

# """arfs (extra pisitionals -> tuples)

# """
# def total(*args):
#     print("args is a tuples=",args)
#     return sum (args)
# print("Total sum is=",total(10,20,30,40)) # return in tuple
# print("Total sum is=",total(10,20,30,40,50,60))
# print("Total sum is=",total(10,20,30,))


# def mark_multiplier(factor):
#     def multiply(n):
#         return n*factor
#     return multiply
# triple=mark_multiplier(3)
# print(triple(10))
# tenfold=mark_multiplier(10)
# print(tenfold(90))

# app_name="welcom"
# def show_total():
#     total=999
#     print("we;come to :",app_name)
#     print("inside:",total)
#     show_total()


# def add_cart(item ,cart =[]):
#     cart.append(item)
#     return cart
# print(" ", add_cart("Apple"))
# print(" ", add_cart("Banana"))
# print(" ", add_cart("Bread"))


# def add_cart_item(item ,cart=None):
#     if cart is None:
#         cart.append(item)
#         return cart
# print(" ",add_cart_item("Apple"))
# print(" ",add_cart_item("milk"))
# print(" ",add_cart_item("suger")) 
   
# def greet (name,greeting = "Hi"):
#     print(f"{greeting},{name}")
# greet("Arjit")
# greet("Arjit","Welcome")
    
# def book_ticket(name,seat,prices):
#     """Print abooking line"""
#     print(f"{name} ->Seat : {seat} (RS {prices})")
# book_ticket(name="Krish ",prices=7389473,seat="3b")


# def  min_max_avg(num):
#     return min(num),max(num),sum(num)/len(num)
# scope =[60,43,65,87,35]
# print(min_max_avg(scope))
# low,high,avg=min_max_avg(scope)
# print(f"lower: {low},high {high},avg {avg}")

# def safe_divide(a,b):
#     if b==0:
#         return "Cannot divide by zero"
#     return a/b
# print("Divide=",safe_divide(10,0))

# def add(a,b):
#     return a+b
# print("Add two number=",add(4,5))


# order =[101,102,103]
# def confirm_order(order_id):
#     print(f"order # {order_id} conformed.out for delevery")
# for oid in order:
#     confirm_order(oid)
    


# def book_ticket(name,seat,prices):
#     """Print abooking line"""
#     print(f"{name} ->Seat : {seat} (RS {prices})")
# book_ticket("Krish ",30,5000)



# def greet(name):
#     print(f"Hello {name}")
# greet("Arjit")  
# raw= "    arjit    "
# greet(raw.strip().title())  

# def say_bay():
#     """sign off"""
#     print("see you tomorrow")
# say_bay    

# def greet():
#     """print a frinds greeting"""
#     print("Hello , welcome to your course !!!1") #docstring one line discription
# greet()
# # print(greet)
# print(greet.__doc__)
