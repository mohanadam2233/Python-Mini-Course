
# odd even number
# num=input("Enter a number: ")

# if num.lstrip('-').isdigit():
#     num=int(num)
#     if num%2==0:
#         print(f"{num} This is an even number")     

#     else:
#         print(f"{num}This is an odd number")    


# else:
#     print("This is not a number Enter a valid number")

# num=input("Enter a number to check if it is positive negative or zero: ")

# if num.lstrip('-').isdigit():
#     num=int(num)
#     if num>0:
#         print(f"{num} is a positive number")
#     elif num==0:
#         print(f"{num} is zero")
#     else:
#         print(f"{num} is a negative number")
# else:
#     print("This is not a number Enter a valid number")

# check the largest number among three numbers
num1=input("Enter first number: ")  
num2=input("Enter second number: ")
num3=input("Enter third number: ")

numbers=[num1,num2,num3]     

# print(f"The largest number is {max(numbers)}")

if num1>num2 and num1>num3:
    print(f"{num1} is the largest number")  
elif num2>num1 and num2>num3:
    print(f"{num2} is the largest number")
else:
    print(f"{num3} is the largest number")