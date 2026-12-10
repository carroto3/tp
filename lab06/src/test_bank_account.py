import unittest
from unittest.mock import MagicMock

from bank_account import BankAccount
from bank_service import BankService, TransactionJournal


class TestBankAccount(unittest.TestCase):
    def test_creation_with_positive_balance(self):
        account = BankAccount("40817", 100.0)
        self.assertEqual(account.getAccountNumber(), "40817")
        self.assertEqual(account.getBalance(), 100.0)

    def test_creation_with_default_balance(self):
        account = BankAccount("40817")
        self.assertEqual(account.getBalance(), 0.0)

    def test_creation_with_negative_balance(self):
        with self.assertRaises(ValueError):
            BankAccount("40817", -1.0)

    def test_deposit_increases_balance(self):
        account = BankAccount("40817", 100.0)
        account.deposit(50.0)
        self.assertEqual(account.getBalance(), 150.0)

    def test_deposit_zero_raises(self):
        account = BankAccount("40817", 100.0)
        with self.assertRaises(ValueError):
            account.deposit(0.0)
        self.assertEqual(account.getBalance(), 100.0)

    def test_deposit_negative_raises(self):
        account = BankAccount("40817", 100.0)
        with self.assertRaises(ValueError):
            account.deposit(-10.0)
        self.assertEqual(account.getBalance(), 100.0)

    def test_withdraw_decreases_balance(self):
        account = BankAccount("40817", 100.0)
        account.withdraw(40.0)
        self.assertEqual(account.getBalance(), 60.0)

    def test_withdraw_all_money(self):
        account = BankAccount("40817", 100.0)
        account.withdraw(100.0)
        self.assertEqual(account.getBalance(), 0.0)

    def test_withdraw_more_than_balance_raises(self):
        account = BankAccount("40817", 100.0)
        with self.assertRaises(ValueError) as context:
            account.withdraw(150.0)
        self.assertEqual(str(context.exception), "Insufficient funds")
        self.assertEqual(account.getBalance(), 100.0)

    def test_withdraw_zero_raises(self):
        account = BankAccount("40817", 100.0)
        with self.assertRaises(ValueError):
            account.withdraw(0.0)
        self.assertEqual(account.getBalance(), 100.0)

    def test_withdraw_negative_raises(self):
        account = BankAccount("40817", 100.0)
        with self.assertRaises(ValueError):
            account.withdraw(-10.0)
        self.assertEqual(account.getBalance(), 100.0)

    def test_balance_after_several_operations(self):
        account = BankAccount("40817", 100.0)
        account.deposit(50.0)
        account.withdraw(30.0)
        account.deposit(10.0)
        self.assertEqual(account.getBalance(), 130.0)


class TestBankService(unittest.TestCase):
    def setUp(self):
        self.journal = MagicMock(spec=TransactionJournal)
        self.service = BankService(self.journal)
        self.account = BankAccount("40817", 100.0)

    def test_deposit_records_transaction(self):
        self.service.deposit(self.account, 50.0)
        self.assertEqual(self.account.getBalance(), 150.0)
        self.journal.record.assert_called_once_with("40817", "deposit", 50.0)

    def test_withdraw_records_transaction(self):
        self.service.withdraw(self.account, 40.0)
        self.assertEqual(self.account.getBalance(), 60.0)
        self.journal.record.assert_called_once_with("40817", "withdraw", 40.0)

    def test_failed_deposit_does_not_record(self):
        with self.assertRaises(ValueError):
            self.service.deposit(self.account, -10.0)
        self.assertEqual(self.account.getBalance(), 100.0)
        self.journal.record.assert_not_called()

    def test_failed_withdraw_does_not_record(self):
        with self.assertRaises(ValueError):
            self.service.withdraw(self.account, 500.0)
        self.assertEqual(self.account.getBalance(), 100.0)
        self.journal.record.assert_not_called()


if __name__ == "__main__":
    unittest.main()
