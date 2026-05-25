#nt(" ")
alance = 100000
pin = "9999" 
while True:
    print("\nATM")
    print("1. check balance")
    print("2. deposit money")
    print("3. withdraw money")
    print("4. Exit")
    user_pin = input("Enter your PIN:")
    if user_pin != pin:
        print("Incorrect PIN! Try again.")
        continue
    choice = input("Enter your choice:")
    if choice == "1":
        print("Your Balance is:", balance)
    elif choice == "2":
        amount = float(input("Enter amount to deposit:"))
        balance += amount
        print("Amount deposited Successfully")
    elif choice == "3":
        amount = float(input("Enter amount to withdraw:"))
        if amount > balance:
            print("Insufficient balance!")
        else:
            balance -= amount
            print("Please collect your cash")
    elif choice == "4":
        print("Thank you for using ATM")
        break
    else:
        print("Invalid choice! Try again...")