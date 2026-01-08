import unittest

class Account:
    def __init__(self, username: str, initial_deposit: float):
        self.username = username
        self.balance = initial_deposit
        self.portfolio = {}
        self.transactions = []
        self.initial_deposit = initial_deposit

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        self.transactions.append(f"Deposit: ${amount:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive.")
        if self.balance - amount < 0:
            raise ValueError("Insufficient funds for withdrawal.")
        self.balance -= amount
        self.transactions.append(f"Withdrawal: ${amount:.2f}")

    def buy_shares(self, symbol: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        share_price = get_share_price(symbol)
        total_cost = share_price * quantity
        if total_cost > self.balance:
            raise ValueError("Insufficient funds to buy shares.")
        self.balance -= total_cost
        self.portfolio[symbol] = self.portfolio.get(symbol, 0) + quantity
        self.transactions.append(f"Bought: {quantity} shares of {symbol} at ${share_price:.2f} each")

    def sell_shares(self, symbol: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if self.portfolio.get(symbol, 0) < quantity:
            raise ValueError("Not enough shares to sell.")
        share_price = get_share_price(symbol)
        total_revenue = share_price * quantity
        self.balance += total_revenue
        self.portfolio[symbol] -= quantity
        if self.portfolio[symbol] == 0:
            del self.portfolio[symbol]
        self.transactions.append(f"Sold: {quantity} shares of {symbol} at ${share_price:.2f} each")

    def get_portfolio_value(self) -> float:
        total_value = self.balance
        for symbol, quantity in self.portfolio.items():
            total_value += quantity * get_share_price(symbol)
        return total_value

    def get_profit_or_loss(self) -> float:
        return self.get_portfolio_value() - self.initial_deposit

    def get_holdings(self) -> dict:
        return self.portfolio

    def get_transactions(self) -> list:
        return self.transactions

def get_share_price(symbol: str) -> float:
    prices = {
        "AAPL": 150.00,
        "TSLA": 800.00,
        "GOOGL": 2800.00
    }
    return prices.get(symbol, 0.0)

class TestAccount(unittest.TestCase):
    def setUp(self):
        self.account = Account('test_user', 1000.00)

    def test_initial_balance(self):
        self.assertEqual(self.account.balance, 1000.00)

    def test_deposit(self):
        self.account.deposit(500.00)
        self.assertEqual(self.account.balance, 1500.00)

    def test_deposit_negative_amount(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-100.00)

    def test_withdraw(self):
        self.account.withdraw(300.00)
        self.assertEqual(self.account.balance, 700.00)

    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(2000.00)

    def test_buy_shares(self):
        self.account.buy_shares('AAPL', 2)
        self.assertEqual(self.account.portfolio['AAPL'], 2)
        self.assertEqual(self.account.balance, 700.00)

    def test_buy_shares_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.buy_shares('AAPL', 10)

    def test_sell_shares(self):
        self.account.buy_shares('AAPL', 2)
        self.account.sell_shares('AAPL', 1)
        self.assertEqual(self.account.portfolio['AAPL'], 1)
        self.assertEqual(self.account.balance, 850.00)

    def test_sell_shares_not_enough(self):
        with self.assertRaises(ValueError):
            self.account.sell_shares('AAPL', 1)

    def test_get_portfolio_value(self):
        self.account.buy_shares('AAPL', 2)
        self.assertEqual(self.account.get_portfolio_value(), 700.00 + 2 * 150.00)

    def test_get_profit_or_loss(self):
        self.account.buy_shares('AAPL', 2)
        self.assertEqual(self.account.get_profit_or_loss(), (700.00 + 2 * 150.00) - 1000.00)

    def test_get_holdings(self):
        self.account.buy_shares('AAPL', 2)
        self.assertEqual(self.account.get_holdings(), {'AAPL': 2})

    def test_get_transactions(self):
        self.account.deposit(500.00)
        self.account.withdraw(200.00)
        transactions = self.account.get_transactions()
        self.assertIn('Deposit: $500.00', transactions)
        self.assertIn('Withdrawal: $200.00', transactions)

if __name__ == '__main__':
    unittest.main()