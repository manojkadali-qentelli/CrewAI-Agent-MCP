import gradio as gr
from accounts import Account

account = None

def create_account(username, initial_deposit):
    global account
    account = Account(username, float(initial_deposit))
    return f"Account created for {username} with an initial deposit of ${initial_deposit:.2f}."

def deposit_funds(amount):
    if account is None:
        return "Please create an account first."
    account.deposit(float(amount))
    return f"Deposited: ${amount:.2f}. Current Balance: ${account.balance:.2f}"

def withdraw_funds(amount):
    if account is None:
        return "Please create an account first."
    try:
        account.withdraw(float(amount))
        return f"Withdrew: ${amount:.2f}. Current Balance: ${account.balance:.2f}"
    except ValueError as e:
        return str(e)

def buy_shares(symbol, quantity):
    if account is None:
        return "Please create an account first."
    try:
        account.buy_shares(symbol, int(quantity))
        return f"Bought {quantity} shares of {symbol}."
    except ValueError as e:
        return str(e)

def sell_shares(symbol, quantity):
    if account is None:
        return "Please create an account first."
    try:
        account.sell_shares(symbol, int(quantity))
        return f"Sold {quantity} shares of {symbol}."
    except ValueError as e:
        return str(e)

def portfolio_value():
    if account is None:
        return "Please create an account first."
    return f"Total Portfolio Value: ${account.get_portfolio_value():.2f}"

def profit_or_loss():
    if account is None:
        return "Please create an account first."
    return f"Profit/Loss: ${account.get_profit_or_loss():.2f}"

def holdings():
    if account is None:
        return "Please create an account first."
    return account.get_holdings()

def transactions():
    if account is None:
        return "Please create an account first."
    return account.get_transactions()

iface = gr.Interface(
    fn=create_account,
    inputs=["text", "text"],
    outputs="text",
    title="Trading Account Management",
    description="Create a trading account and manage funds and shares."
).add_component(
    gr.Interface(fn=deposit_funds, inputs="text", outputs="text"),
).add_component(
    gr.Interface(fn=withdraw_funds, inputs="text", outputs="text"),
).add_component(
    gr.Interface(fn=buy_shares, inputs=["text", "text"], outputs="text"),
).add_component(
    gr.Interface(fn=sell_shares, inputs=["text", "text"], outputs="text"),
).add_component(
    gr.Interface(fn=portfolio_value, inputs=None, outputs="text"),
).add_component(
    gr.Interface(fn=profit_or_loss, inputs=None, outputs="text"),
).add_component(
    gr.Interface(fn=holdings, inputs=None, outputs="json"),
).add_component(
    gr.Interface(fn=transactions, inputs=None, outputs="json"),
)

iface.launch()