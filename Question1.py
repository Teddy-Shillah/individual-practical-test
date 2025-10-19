# q1_bank.py
"""BankAccount class with private balance and methods deposit, withdraw, get_balance.
Tested with two account objects.
"""

class BankAccount:
    def __init__(self, initial=0.0):
        # _balance is intended as a private attribute
        self._balance = float(initial)

    def deposit(self, amount: float) -> None:
        """Deposit a positive amount into the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount: float) -> bool:
        """Withdraw amount if sufficient balance. Returns True on success."""
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if self._balance >= amount:
            self._balance -= amount
            return True
        return False

    def get_balance(self) -> float:
        """Return the current balance."""
        return self._balance


# --- Quick test/demo ---
if __name__ == "__main__":
    # Create two accounts and perform operations
    a1 = BankAccount(100)
    a2 = BankAccount(50)

    print("Initial balances:")
    print("Account1:", a1.get_balance())
    print("Account2:", a2.get_balance())

    a1.deposit(25)
    print("Account1 after depositing 25:", a1.get_balance())

    ok = a2.withdraw(30)
    print("Account2 withdraw 30 successful?", ok, "Balance:", a2.get_balance())

    ok = a2.withdraw(50)
    print("Account2 withdraw 50 successful?", ok, "Balance:", a2.get_balance())




# q1_students.py
"""Student class and utilities to hold students and compute averages."""
from typing import List


class Student:
    def __init__(self, name: str, marks: float):
        self.name = name
        self.marks = float(marks)

    def display(self) -> None:
        print(f"{self.name} => {self.marks}")


def compute_average(students: List[Student]) -> float:
    """Compute the average marks of a list of Student objects."""
    if not students:
        return 0.0
    total = sum(s.marks for s in students)
    return total / len(students)


if __name__ == "__main__":
    students = [Student("Alice", 80), Student("Bob", 90), Student("Chris", 75)]
    
    for s in students:
        s.display()

    avg = compute_average(students)
    print(f"Average marks: {avg:.2f}")
