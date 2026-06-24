# SecureBank ATM Simulator

balance = 10000
pin = "1234"

def check_balance():
    print("Current Balance: ₹", balance)

def deposit():
    global balance
    amount = float(input("Enter Deposit Amount: ₹"))
    balance += amount
    print("Amount Deposited Successfully!")
    print("Updated Balance: ₹", balance)

def withdraw():
    global balance
    amount = float(input("Enter Withdraw Amount: ₹"))

    if amount <= balance:
        balance -= amount
        print("Withdrawal Successful!")
        print("Remaining Balance: ₹", balance)
    else:
        print("Insufficient Balance!")

print("===== SECUREBANK ATM SIMULATOR =====")

entered_pin = input("Enter PIN: ")

if entered_pin == pin:

    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("Thank You for Using SecureBank ATM!")
            break

        else:
            print("Invalid Choice! Please Try Again.")

else:
    print("Incorrect PIN! Access Denied.")
