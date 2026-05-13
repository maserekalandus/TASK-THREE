while True:
    print("\nSelect conversion:")
    print("[1] UGX → USD")
    print("[2] UGX → EUR")
    print("[3] UGX → GBP")
    
    choice = input("Enter your choice (1-3): ")
    
    if choice == "1":
        rate = 3700
        currency = "USD"
    elif choice == "2":
        rate = 4000
        currency = "EUR"
    elif choice == "3":
        rate = 4800
        currency = "GBP"
    else:
        print("Invalid choice! Please select 1, 2 or 3.")
        continue
    
    amount = float(input("Enter amount in UGX: "))
    
    if amount <= 0:
        print("Error: Amount must be a positive number.")
        continue
    
    converted = amount / rate
    print(f"{amount:.2f} UGX = {converted:.2f} {currency}")
    
    again = input("Do you want to perform another conversion? (yes/no): ").lower()
    if again != "yes":
        print("Thank you for using the currency converter.")
        break