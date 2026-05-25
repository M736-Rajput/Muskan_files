
usersname=['m','n','l','s','h']
pin=['122','34','56','78','76']
balance=12000000
while True:
    print("\nATM")
    print("1. check balance")
    print("2. deposit money")
    print("3. withdraw money")
    print("4. Exit")
    usersname=input("enter usersname:")
    user_pin = input("Enter your PIN:")
    if user_pin in pin:
        print("correct PIN!, welcome.")
        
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