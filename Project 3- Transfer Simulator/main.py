from transfer import simulate_transfer

sender = input("Enter sender's name: ").strip()
receiver = input("Enter receiver's name: ").strip()
amount = float(input("Enter amount to transfer: "))
currency = input("Enter currency (default is USD): ").strip().upper() or "USD"

transfer_data = {
    "sender": sender,
    "receiver": receiver,
    "amount": amount,
    "currency": currency
}

simulate_transfer(transfer_data)