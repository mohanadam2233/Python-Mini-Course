# password=input("Enter your password: ")
# min_length=8

# def check_password_strength(password,min_length):
#     if len(password)>=min_length:
#         return True
#     else:
#         return False
    

# if check_password_strength(password,min_length):
#     print("Strong password")
# else:
#     print("Weak password, must be at least 8 characters long")    



# options for further enhancement


def check_password_strength(password,min_length):
    if len(password)<min_length:
        return "Weak password, must be at least 8 characters long"  
    if not any(char.isdigit() for char in password):
        return "Weak password, must include at least one digit" 
    if not any(char.isupper() for char in password):
        return "Weak password, must include at least one uppercase letter"
    if not any(char.islower() for char in password):
        return "Weak password, must include at least one lowercase letter"
    if not any(char in "!@#$%^&*()-_=+[]{};:,.<>?/" for char in password):
        return "Weak password, must include at least one special character"
    return "Strong password"
num = 3        # number of times to ask
min_length = 8  # minimum password length

for i in range(num):
    password = input("Enter your password: ")
    result = check_password_strength(password, min_length)
    print(result)

