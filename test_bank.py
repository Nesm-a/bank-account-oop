import unittest
from bank import Account, Savings, InsufficientFunds, transfer

class T(unittest.TestCase):
    def test_deposit_withdraw(self):
        a = Account("sara", 100); a.deposit(50); a.withdraw(30)
        self.assertEqual(a.balance, 120)
    def test_overdraw(self):
        with self.assertRaises(InsufficientFunds): Account("x", 5).withdraw(10)
    def test_bad_amount(self):
        with self.assertRaises(ValueError): Account("x").deposit(-1)
    def test_interest(self):
        s = Savings("x", 1000, 0.05); s.add_interest()
        self.assertEqual(s.balance, 1050)
    def test_transfer(self):
        a, b = Account("a", 100), Account("b")
        transfer(a, b, 40)
        self.assertEqual((a.balance, b.balance), (60, 40))
if __name__ == "__main__": unittest.main()
