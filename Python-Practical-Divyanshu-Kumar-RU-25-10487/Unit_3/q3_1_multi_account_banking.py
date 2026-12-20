"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 3
Question Number: 3.1 - Multi-Account Banking Application
"""


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0  # percent

    def __init__(self, acc_no: str, holder: str, initial_balance: float = 0.0):
        if not self.validate_account_number(acc_no):
            raise ValueError("Account number must be 8-12 alphanumeric characters.")
        self._acc_no = acc_no
        self.holder = holder
        self.__balance = float(initial_balance)
        self.history = [f"Account opened with balance Rs.{self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        return acc_no.isalnum() and 8 <= len(acc_no) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        cls.interest_rate = float(new_rate)

    def get_balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited Rs.{amount:.2f} | Balance: Rs.{self.__balance:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance (overdraft protection triggered).")
        self.__balance -= amount
        self.history.append(f"Withdrew Rs.{amount:.2f} | Balance: Rs.{self.__balance:.2f}")

    def transfer(self, target: "BankAccount", amount: float) -> None:
        self.withdraw(amount)
        target.deposit(amount)
        self.history.append(f"Transferred Rs.{amount:.2f} to {target._acc_no}")
        target.history.append(f"Received Rs.{amount:.2f} from {self._acc_no}")

    def show_history(self) -> None:
        print(f"\n--- Statement for {self.holder} ({self._acc_no}) ---")
        for entry in self.history:
            print(f"  - {entry}")


def main() -> None:
    accounts = {}
    while True:
        print("\n1. Create Account  2. Deposit  3. Withdraw  4. Transfer  5. Statement  6. Update Rate  7. Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                acc_no = input("Account No (8-12 chars): ").strip()
                holder = input("Holder Name: ").strip()
                bal = float(input("Initial Balance: "))
                accounts[acc_no] = BankAccount(acc_no, holder, bal)
                print(f"Account created. Total accounts: {BankAccount.total_accounts}")
            elif choice == "2":
                acc_no = input("Account No: ").strip()
                amt = float(input("Amount: "))
                accounts[acc_no].deposit(amt)
                print(f"New Balance: Rs.{accounts[acc_no].get_balance():.2f}")
            elif choice == "3":
                acc_no = input("Account No: ").strip()
                amt = float(input("Amount: "))
                accounts[acc_no].withdraw(amt)
                print(f"New Balance: Rs.{accounts[acc_no].get_balance():.2f}")
            elif choice == "4":
                src = input("From Account No: ").strip()
                dst = input("To Account No: ").strip()
                amt = float(input("Amount: "))
                accounts[src].transfer(accounts[dst], amt)
                print("Transfer successful.")
            elif choice == "5":
                acc_no = input("Account No: ").strip()
                accounts[acc_no].show_history()
            elif choice == "6":
                rate = float(input("New Interest Rate (%): "))
                BankAccount.update_interest_rate(rate)
                print(f"Interest rate updated to {BankAccount.interest_rate:.2f}%")
            elif choice == "7":
                break
            else:
                print("Invalid choice.")
        except (KeyError, ValueError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
