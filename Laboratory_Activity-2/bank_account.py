class BankAccount:
    def __init__(self, owner, balance=0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Deposit amount must be positive.")
            self.balance += amount
            print(f" {self.owner}, you successfully deposited ${amount:.2f}.")
        except ValueError as e:
            print(f" Invalid input: {e}")

    def withdraw(self, amount):
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Withdrawal amount must be positive.")
            if amount > self.balance:
                raise ValueError("Insufficient funds.")
            self.balance -= amount
            print(f" {self.owner}, you successfully withdrew ${amount:.2f}.")
        except ValueError as e:
            print(f" Error: {e}")

    def display_balance(self):
        print(f" {self.owner}'s current balance: ${self.balance:.2f}")

def main():
    print(" Welcome to the Simple Bank System")

    owner = input("Enter your name: ")

    while True:
        try:
            initial_balance = float(input("Enter your initial balance: "))
            if initial_balance < 0:
                raise ValueError("Initial balance cannot be negative.")
            break
        except ValueError as e:
            print(f" Invalid input: {e}")

    account = BankAccount(owner, initial_balance)

    while True:
        print("\n=== MENU ===")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            amount = input("Enter amount to deposit: ")
            account.deposit(amount)
        elif choice == "2":
            amount = input("Enter amount to withdraw: ")
            account.withdraw(amount)
        elif choice == "3":
            account.display_balance()
        elif choice == "4":
            print(" Thank you for using our system!")
            break
        else:
            print(" Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
