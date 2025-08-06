from account import BankAccount, SavingsAccount, CurrentAccount

def main():
    # Create a Savings Account
    print("=== SAVINGS ACCOUNT TEST ===")
    savings = SavingsAccount("Alice", "SA123", 5000)
    savings.display()
    savings.deposit(2000)
    savings.withdraw(1000)
    savings.apply_interest(5)
    savings.display()

    print("\n=== CURRENT ACCOUNT TEST ===")
    # Create a Current Account
    current = CurrentAccount("Bob", "CA456", 3000)
    current.display()
    current.deposit(1000)
    current.withdraw(5000)  # Within overdraft
    current.withdraw(7000)  # Exceeds overdraft limit
    current.display()

if __name__ == "__main__":
    main()
