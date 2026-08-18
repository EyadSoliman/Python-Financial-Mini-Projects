class Wallet:
    def __init__(self, owner):
        self.owner = owner
        self.balances = {
            "USD": 0,
            "EUR": 0,
            "GBP": 0,
            "MYR": 0,
            "CHF": 0
        }
        self.history = []

    def add_funds(self, currency, amount):
        if currency not in self.balances:
            print(f"Currency '{currency}' not supported.")
            return
        self.balances[currency] += amount
        log = f"Added {amount:.2f} {currency}"
        self.history.append(log)
        print(log)

    def convert_currency(self, from_currency, to_currency, amount, fx_rate):
        if from_currency not in self.balances or to_currency not in self.balances:
            print("Unsupported currency.")
            return
        if self.balances[from_currency] < amount:
            print(f"Not enough balance in {from_currency}.")
            return
        converted = amount * fx_rate
        self.balances[from_currency] -= amount
        self.balances[to_currency] += converted
        log = (
            f"Converted {amount:.2f} {from_currency} to {converted:.2f} "
            f"{to_currency} (Rate: {fx_rate})"
        )
        self.history.append(log)
        print(log)

    def transfer(self, to_wallet, currency, amount):
        if currency not in self.balances:
            print("Unsupported currency.")
            return
        if self.balances[currency] < amount:
            print("Insufficient balance.")
            return
        self.balances[currency] -= amount
        to_wallet.balances[currency] += amount
        log_sender = f"Transferred {amount:.2f} {currency} to {to_wallet.owner}"
        log_receiver = f"Received {amount:.2f} {currency} from {self.owner}"
        self.history.append(log_sender)
        to_wallet.history.append(log_receiver)
        print(log_sender)

    def show_history(self):
        print(f"\n--- Transaction History for {self.owner} ---")
        if not self.history:
            print("No transactions yet.")
        else:
            for entry in self.history:
                print(f"- {entry}")
        print("------------------------------")

    def show_balances(self):
        print(f"\n--- {self.owner}'s Balances ---")
        for currency, amount in self.balances.items():
            print(f"{currency}: {amount:.2f}")
        print("------------------------------")
