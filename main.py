# Simple Banking System
# TEAM - CODE BROS
#RISHIK MANNA RA2511028020132
#SHAAN SINHA  RA2511028020111
#GOWTHAM.C    RA2511028020126

balance = 0

def display_balance():
    """Display the current balance"""
    print(f"\n💰 Current Balance: ${balance:.2f}")
    return balance

def deposit(amount):
    """Deposit money into the account"""
    global balance
    if amount <= 0:
        print("❌ Error: Deposit amount must be positive!")
        return balance
    
    balance += amount
    print(f"✅ Deposited: ${amount:.2f}")
    display_balance()
    return balance

def withdraw(amount):
    """Withdraw money from the account"""
    global balance
    if amount <= 0:
        print("❌ Error: Withdrawal amount must be positive!")
        return balance
    
    if amount > balance:
        print(f"❌ Error: Insufficient funds! Available balance: ${balance:.2f}")
        return balance
    
    balance -= amount
    print(f"✅ Withdrawn: ${amount:.2f}")
    display_balance()
    return balance

def main():
    """Main function to run the banking system"""
    print("=" * 40)
    print("   WELCOME TO SIMPLE BANKING SYSTEM")
    print("=" * 40)
    
    while True:
        print("\n--- Menu ---")
        print("1. Display Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            display_balance()
        
        elif choice == '2':
            try:
                amount = float(input("Enter amount to deposit: $"))
                deposit(amount)
            except ValueError:
                print("❌ Error: Please enter a valid number!")
        
        elif choice == '3':
            try:
                amount = float(input("Enter amount to withdraw: $"))
                withdraw(amount)
            except ValueError:
                print("❌ Error: Please enter a valid number!")
        
        elif choice == '4':
            print("\n👋 Thank you for using Simple Banking System!")
            print("=" * 40)
            break
        
        else:
            print("❌ Invalid choice! Please select 1-4.")

if __name__ == "__main__":
    main()