pin = 1234
balance = 1000.0 

user_pin = int(input("Enter your PIN: "))
if user_pin != pin:
    print("Incorrect PIN! Access denied.")
else:
    while True:
        print("\nATM Menu:")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print(f"Your current balance is: ${balance}")
        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                balance += amount
                print(f"${amount} deposited successfully. New balance: ${balance}")
            else:
                print("Invalid amount!")
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if amount > balance:
                print("Insufficient funds!")
            elif amount <= 0:
                print("Invalid amount!")
            else:
                balance -= amount
                print(f"${amount} withdrawn successfully. New balance: ${balance}")
        elif choice == "4":
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid option! Please try again.")
