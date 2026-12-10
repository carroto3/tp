class BankAccount:
    def __init__(self, accountNumber, balance=0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.__accountNumber = accountNumber
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount

    def getBalance(self):
        return self.__balance

    def getAccountNumber(self):
        return self.__accountNumber
