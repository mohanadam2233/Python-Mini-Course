# for i in range(1,11):
# for  i in range(1,11):
#     print(i)


# for charecter in "Python":
# name="Python"
# for charecter in name:
#     print(charecter)
# for i in range(1, 10, 2):  # odd numbers
#     print(i)


# nasted loop 

# colors1=["red","green","blue"]
# colors2=["yellow","black","white"]

# for color1 in colors1:
#     print("Lopping through the first list")
#     print(color1)
#     for color2 in colors2:
#         print(color1,color2)


# while loop
# i=0 

# while i<10:
#     print(i)
#     i+=1




print("welcome to the distance convert!!!")

while True:
    choice=input("Enter (km) to calculate killometers and (mi) to calculate Millies and press (q) to End program: ").lower()
    if choice=="q":
        print("program is End!.")
        break
    elif choice=="mi":
        km= int(input("Enter KM: "))
        mi=km/1.609
        print(f"{km} killomeles is {mi}miles")
    elif choice=="km":
        mi= int(input("Enter mi: "))
        km=mi*1.609
        print(f"{mi} miles is {km} killomers")
