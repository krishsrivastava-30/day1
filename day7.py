# # second=3661
# # print("hour=",second%60)
# # print("minute=",second%60)
# # print("Second=",second%60)
# def bim(weight_kg,height_m):
#     # print(height_m ** 2)
#     print(f"bim_value=",weight_kg/(height_m ** 2))
# bim(72,1.75) 
# bim(50,1.60)

# def initials(Full_name):
#     print(Full_name.split())
#     x=Full_name.upper()
#     for i in x:
#         print(i)
#         break
# initials("krish sjdjk")

# def is_pelindrome(text):
#     text.split()
#     text.lower()
#     i=text.replace(" ","")
#     # for i in text[::-1]:
#     if i == text[::-1]:
#         print("pelindrome")
#     else:
#         print("Not palindrom")        
# is_pelindrome("hello")

# def clean_title(messy):
#     messy.split()
#     messy.capitalize()
#     " ".join(messy)  
#     print("messy=",messy)
# clean_title("hELLo wORLD    ")
# clean_title("the TODO list")

# def grade(marks):
#     if marks>=90 and marks<=100:
#         print("A")
#     elif marks>=75 and marks<=90:
#         print("B") 
#     elif marks>=60 and marks<=75:
#         print("C")
#     elif marks>=40 and marks<=60:
#         print("D")
#     elif marks>=0 and marks<=40:
#         print("F") 
#     else:
#         print("invalid")     
# grade(95)
# grade(72)
# grade(150)      

# def is_leap(year):
#     if year % 4==0 and year % 100 !=0:
#         print("leap year")
#     elif year % 400 ==0 :
#         print("leap year")
#     else:
#         print("not leap year")
    
# is_leap(2024)
# is_leap(1900)
# is_leap(2000)     

# # def digit_sum(num):
# #     sum=0
# #     for i in num:
# #         sum += i
# #     print(sum,i)
# # digit_sum(4096)
# # digit_sum(0)                 
# def triangle(n):
#     for i in range(1,n):
#         for j in range(i):
#             print("*",)
#         print(" ") 
# triangle(5)   

# def fibo(n):
#     fo=0
#     f1=1
#     for i in range(n):
#         fn=fo+f1
#         print(fo)
#         fo=f1
#         f1=fn
# print(fibo(10)) 
# print(fibo(1))
   
# def  conv(temp,to="C"):
#     if to == "F":
#         print(f"{temp*9/5 +32}")    
#     elif to == "C":
#         print(f"{(temp-32)*5/9}")  
#     else:
#         print("unknown target")  
# print(conv(100,to="F"))
# print(conv(98.6))  

def  start(num):
    return min(num),max(num),sum(num)/len(num)

scope =[4,8,2,6]
print(start(scope))
min,max,avg=start(scope)
print(f"min: {min},high {max},avg {avg}")                  
# def digit_sum(num):
#     sum=0
#     for i in range(num):
#         sum += i
#     print(sum)
# digit_sum(4096)
# digit_sum(0)   