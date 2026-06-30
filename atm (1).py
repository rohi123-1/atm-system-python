# Initial Data        # Deposit Money        
elif choice == "2":
            amount = float(input("Enter Deposit Amount: Rs."))
            if amount > 0:
                balance += amount
                print(f"Rs.{amount} Deposited Successfully")
                print(f"Updated Balance: Rs.{balance}")
                mini_statement.append(f"Deposited: Rs.{amount}")
            else:
                print("Invalid Amount")

        # Withdraw Money
        elif choice == "3":
            amount = float(input("Enter Withdraw Amount: Rs."))
            if amount <= balance:
                if amount > 0:
                    balance -= amount
                    print(f"Rs.{amount} Withdrawn Successfully")
                    print(f"Remaining Balance: Rs.{balance}")
                    mini_statement.append(f"Withdrawn: Rs.{amount}")
                else:
                    print("Invalid Amount")
            else:
                print("Insufficient Balance")

        # Change PIN
        elif choice == "4":
            old_pin = input("Enter Old PIN: ")
            if old_pin == pin:
                new_pin = input("Enter New PIN: ")
                confirm_pin = input("Confirm New PIN: ")
                if new_pin == confirm_pin:
                    pin = new_pin
                    print("PIN Changed Successfully")
                    mini_statement.append("PIN Changed")
                else:
                    print("PIN Mismatch")
            else:
                print("Wrong Old PIN")

        # Mini Statement
        elif choice == "5":
            print("\n---- MINI STATEMENT ----")
            if len(mini_statement) == 0:
                print("No Transactions Yet")
            else:
                for transaction in mini_statement:
                    print("->", transaction)

        # Exit
        elif choice == "6":
            print("Thank You For Using ATM")
            break

        else:
            print("Invalid Choice")

# Start Program
if authenticate():
    atm_system()
