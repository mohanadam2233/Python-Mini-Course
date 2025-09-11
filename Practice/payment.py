balance = 0.0

# Deposit
def deposit(amount):
    global balance
    balance += amount
    print(f"Deposit of ${amount} successful. Current Balance: {balance}")


# Withdrawal
def withdraw(amount):
    global balance
    if balance >= amount:
        balance -= amount
        print(f"Withdrawal of ${amount} successful. Remaining Balance: ${balance}")
    else:
        print("Insufficient funds. Withdrawal unsuccessful.")


# Get Balance
def get_balance():
    print(f"Your Balance is ${balance}")


# Perform Payment
def perform_payment():
    while True:
        customer = int(input("Choose: Deposit(1), Withdrawal(2), MyBalance(3), Exit(4): "))

        if customer == 1:
            amount = float(input("Enter deposit amount: "))
            deposit(amount)
        elif customer == 2:
            amount = float(input("Enter withdrawal amount: "))
            withdraw(amount)
        elif customer == 3:
            get_balance()
        elif customer == 4:
            print("Exiting... Thank you!")
            print(f"Your final balance is: ${balance}")
            break
        else:
            print("Invalid choice. Try again.")


# Run the program
perform_payment()
