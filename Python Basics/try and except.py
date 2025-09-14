
# exeception handling
try:
    def divide(a, b):
        return a / b    
    print(divide(5, 0))
     
except ZeroDivisionError:
    print("You can't divide a number by zero")      



# control flow exeception handling
while True:
    try:
        num = int(input("Enter a number: "))
        print(f"You entered: {num}")
        break  # Exit the loop if input is valid
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
