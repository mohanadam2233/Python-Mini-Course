from datetime import datetime
def age_teller():
    current_year =datetime.now().year  
    birth_year = int(input("Enter your Birth Year: "))
    age = current_year - birth_year

    if age < 0:
        print("Invalid..")
    elif age >= 100:
        print(f"Too old! You are {age} years.")
    else:
        print(f"You are {age} years old.")

# Call the function
age_teller()
