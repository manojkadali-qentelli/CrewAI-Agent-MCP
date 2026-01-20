import gradio as gr
from accounts import Account, get_share_price

demo = Account(1000.0)

def create_account(initial_balance):
    global demo
    demo = Account(initial_balance)
    return f"Account created with initial balance {initial_balance}"

def deposit(amount):
    demo.deposit(amount)
    return f"Deposited {amount}"

def withdraw(amount):
    try:
        demo.withdraw(amount)
        return f"Withdrew {amount}"
    except ValueError as e:
        return str(e)

def buy(symbol, quantity):
    try:
        demo.buy(symbol, quantity)
        return f"Bought {quantity} shares of {symbol}"
    except ValueError as e:
        return str(e)

def sell(symbol, quantity):
    try:
        demo.sell(symbol, quantity)
        return f"Sold {quantity} shares of {symbol}"
    except ValueError as e:
        return str(e)

def get_holdings():
    return str(demo.get_holdings())

def get_profit_loss():
    return str(demo.get_profit_loss())

def get_balance():
    return str(demo.get_balance())

def get_transactions():
    return "\n".join(demo.get_transactions())

demo = gr.Blocks()

with demo:
    gr.Header("Trading Simulation Platform")
    
    initial_balance = gr.Number(label="Initial Balance")
    create_account_button = gr.Button("Create Account")
    create_account_button.click(create_account, inputs=[initial_balance], outputs=[gr.Textbox(label="Account Creation Status")])
    
    deposit_amount = gr.Number(label="Deposit Amount")
    deposit_button = gr.Button("Deposit")
    deposit_button.click(deposit, inputs=[deposit_amount], outputs=[gr.Textbox(label="Deposit Status")])
    
    withdraw_amount = gr.Number(label="Withdraw Amount")
    withdraw_button = gr.Button("Withdraw")
    withdraw_button.click(withdraw, inputs=[withdraw_amount], outputs=[gr.Textbox(label="Withdraw Status")])
    
    symbol = gr.Textbox(label="Symbol")
    quantity = gr.Number(label="Quantity")
    buy_button = gr.Button("Buy")
    buy_button.click(buy, inputs=[symbol, quantity], outputs=[gr.Textbox(label="Buy Status")])
    
    sell_button = gr.Button("Sell")
    sell_button.click(sell, inputs=[symbol, quantity], outputs=[gr.Textbox(label="Sell Status")])
    
    holdings_button = gr.Button("Get Holdings")
    holdings_button.click(get_holdings, inputs=[], outputs=[gr.Textbox(label="Holdings")])
    
    profit_loss_button = gr.Button("Get Profit/Loss")
    profit_loss_button.click(get_profit_loss, inputs=[], outputs=[gr.Textbox(label="Profit/Loss")])
    
    balance_button = gr.Button("Get Balance")
    balance_button.click(get_balance, inputs=[], outputs=[gr.Textbox(label="Balance")])
    
    transactions_button = gr.Button("Get Transactions")
    transactions_button.click(get_transactions, inputs=[], outputs=[gr.Textbox(label="Transactions")])

demo.launch()