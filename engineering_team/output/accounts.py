class Account:
    def __init__(self, initial_balance):
        self.balance = initial_balance
        self.initial_deposit = initial_balance
        self.holdings = {}
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(f"Deposited {amount}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self.transactions.append(f"Withdrew {amount}")

    def buy(self, symbol, quantity):
        price = get_share_price(symbol)
        cost = price * quantity
        if cost > self.balance:
            raise ValueError("Insufficient balance to buy shares")
        if symbol in self.holdings:
            self.holdings[symbol] += quantity
        else:
            self.holdings[symbol] = quantity
        self.balance -= cost
        self.transactions.append(f"Bought {quantity} shares of {symbol}")

    def sell(self, symbol, quantity):
        if symbol not in self.holdings or self.holdings[symbol] < quantity:
            raise ValueError("Insufficient shares to sell")
        price = get_share_price(symbol)
        revenue = price * quantity
        self.holdings[symbol] -= quantity
        if self.holdings[symbol] == 0:
            del self.holdings[symbol]
        self.balance += revenue
        self.transactions.append(f"Sold {quantity} shares of {symbol}")

    def get_holdings(self):
        return self.holdings

    def get_profit_loss(self):
        return self.balance - self.initial_deposit

    def get_balance(self):
        return self.balance

    def get_transactions(self):
        return self.transactions


def get_share_price(symbol: str) -> float:
    prices = {
        'AAPL': 150.0,
        'TSLA': 200.0,
        'GOOGL': 3000.0
    }
    return prices.get(symbol, 0.0)


account = Account(1000.0)
account.deposit(500.0)
account.buy('AAPL', 10)
account.sell('AAPL', 5)
print(account.get_holdings())
print(account.get_profit_loss())
print(account.get_balance())
print(account.get_transactions())