import unittest
from accounts import Account, get_share_price

class TestAccount(unittest.TestCase):

    def test_init(self):
        account = Account(1000.0)
        self.assertEqual(account.balance, 1000.0)
        self.assertEqual(account.initial_deposit, 1000.0)
        self.assertEqual(account.holdings, {})
        self.assertEqual(account.transactions, [])

    def test_deposit(self):
        account = Account(1000.0)
        account.deposit(500.0)
        self.assertEqual(account.balance, 1500.0)
        self.assertEqual(account.transactions, ["Deposited 500.0"])

    def test_withdraw(self):
        account = Account(1000.0)
        account.withdraw(500.0)
        self.assertEqual(account.balance, 500.0)
        self.assertEqual(account.transactions, ["Withdrew 500.0"])

    def test_withdraw_insufficient_balance(self):
        account = Account(1000.0)
        with self.assertRaises(ValueError):
            account.withdraw(1500.0)

    def test_buy(self):
        account = Account(1000.0)
        account.buy('AAPL', 5)
        self.assertEqual(account.holdings, {'AAPL': 5})
        self.assertEqual(account.balance, 1000.0 - get_share_price('AAPL') * 5)
        self.assertEqual(account.transactions, [f"Bought 5 shares of AAPL"])

    def test_buy_insufficient_balance(self):
        account = Account(1000.0)
        with self.assertRaises(ValueError):
            account.buy('GOOGL', 1000)

    def test_sell(self):
        account = Account(1000.0)
        account.buy('AAPL', 10)
        account.sell('AAPL', 5)
        self.assertEqual(account.holdings, {'AAPL': 5})
        self.assertEqual(account.balance, 1000.0 - get_share_price('AAPL') * 10 + get_share_price('AAPL') * 5)
        self.assertEqual(account.transactions, [f"Bought 10 shares of AAPL", f"Sold 5 shares of AAPL"])

    def test_sell_insufficient_shares(self):
        account = Account(1000.0)
        account.buy('AAPL', 10)
        with self.assertRaises(ValueError):
            account.sell('AAPL', 15)

    def test_get_holdings(self):
        account = Account(1000.0)
        account.buy('AAPL', 10)
        account.buy('TSLA', 5)
        self.assertEqual(account.get_holdings(), {'AAPL': 10, 'TSLA': 5})

    def test_get_profit_loss(self):
        account = Account(1000.0)
        account.deposit(500.0)
        account.buy('AAPL', 10)
        account.sell('AAPL', 5)
        self.assertEqual(account.get_profit_loss(), account.balance - account.initial_deposit)

    def test_get_balance(self):
        account = Account(1000.0)
        account.deposit(500.0)
        self.assertEqual(account.get_balance(), 1500.0)

    def test_get_transactions(self):
        account = Account(1000.0)
        account.deposit(500.0)
        account.buy('AAPL', 10)
        account.sell('AAPL', 5)
        self.assertEqual(account.get_transactions(), ["Deposited 500.0", f"Bought 10 shares of AAPL", f"Sold 5 shares of AAPL"])


if __name__ == '__main__':
    unittest.main()