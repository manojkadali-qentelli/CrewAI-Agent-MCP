class Account:
    def __init__(self, username: str, initial_deposit: float):
        """
        Initialize a new trading account for the user.

        :param username: The username of the account holder.
        :param initial_deposit: The initial amount to deposit into the account.
        """
        self.username = username
        self.balance = initial_deposit
        self.portfolio = {}  # Dictionary to hold stock holdings {symbol: quantity}
        self.transactions = []  # List to hold transaction records
        self.initial_deposit = initial_deposit

    def deposit(self, amount: float) -> None:
        """
        Deposit a specified amount to the account.

        :param amount: The amount to deposit.
        """
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        self.transactions.append(f"Deposit: ${amount:.2f}")

    def withdraw(self, amount: float) -> None:
        """
        Withdraw a specified amount from the account.

        :param amount: The amount to withdraw.
        """
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive.")
        if self.balance - amount < 0:
            raise ValueError("Insufficient funds for withdrawal.")
        self.balance -= amount
        self.transactions.append(f"Withdrawal: ${amount:.2f}")

    def buy_shares(self, symbol: str, quantity: int) -> None:
        """
        Buy shares of a specified stock, if affordable.

        :param symbol: The stock symbol to buy.
        :param quantity: The number of shares to buy.
        """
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
        """
        Sell shares of a specified stock, if available.

        :param symbol: The stock symbol to sell.
        :param quantity: The number of shares to sell.
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        
        if self.portfolio.get(symbol, 0) < quantity:
            raise ValueError("Not enough shares to sell.")
        
        share_price = get_share_price(symbol)
        total_revenue = share_price * quantity
        
        self.balance += total_revenue
        self.portfolio[symbol] -= quantity
        
        if self.portfolio[symbol] == 0:
            del self.portfolio[symbol]  # Remove the symbol if no shares left
            
        self.transactions.append(f"Sold: {quantity} shares of {symbol} at ${share_price:.2f} each")

    def get_portfolio_value(self) -> float:
        """
        Calculate the total current value of the user's portfolio.

        :return: Total value of the portfolio.
        """
        total_value = self.balance
        for symbol, quantity in self.portfolio.items():
            total_value += quantity * get_share_price(symbol)
        return total_value

    def get_profit_or_loss(self) -> float:
        """
        Calculate the profit or loss from the initial deposit.

        :return: Profit or loss value.
        """
        return self.get_portfolio_value() - self.initial_deposit

    def get_holdings(self) -> dict:
        """
        Report the current stock holdings of the user.

        :return: Dictionary of holdings {symbol: quantity}.
        """
        return self.portfolio

    def get_transactions(self) -> list:
        """
        List all transactions made by the user.

        :return: List of transaction records.
        """
        return self.transactions

def get_share_price(symbol: str) -> float:
    """
    Function to get the current share price for a given stock symbol.

    :param symbol: The stock symbol.
    :return: Current price of the stock.
    """
    prices = {
        "AAPL": 150.00,  # Example fixed price
        "TSLA": 800.00,  # Example fixed price
        "GOOGL": 2800.00  # Example fixed price
    }
    return prices.get(symbol, 0.0)  # Returns 0.0 if the symbol is not found