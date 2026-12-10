from abc import ABC, abstractmethod


class TransactionJournal(ABC):
    @abstractmethod
    def record(self, accountNumber, operation, amount):
        pass


class BankService:
    def __init__(self, journal):
        self.__journal = journal

    def deposit(self, account, amount):
        account.deposit(amount)
        self.__journal.record(account.getAccountNumber(), "deposit", amount)

    def withdraw(self, account, amount):
        account.withdraw(amount)
        self.__journal.record(account.getAccountNumber(), "withdraw", amount)
