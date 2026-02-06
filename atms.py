# ATM Simulation
class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        try:
            if amount > self.balance:
                raise ValueError("Insufficient Balance")
            self.balance -= amount
            print("Withdrawn:", amount)
        except ValueError as e:
            print(e)

    def check_balance(self):
        print("Current Balance:", self.balance)

# Example usage
atm = ATM(5000)
atm.deposit(2000)
atm.withdraw(3000)
atm.check_balance()
