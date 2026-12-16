from detector import load_csv, evaluate_all, log_result


def main():
    print("\n=== Rule-Based Transaction Flagging Demo ===\n")

    transactions = load_csv()
    if not transactions:
        print("No transactions loaded. Please check the sample CSV file.")
        return

    results = evaluate_all(transactions)
    log_result(results)

    print("\n--- Evaluation Summary ---")
    for tx, (tx_id, status) in zip(transactions, results):
        actual = tx.get("is_fraud", "Unknown")
        print(f"Transaction ID: {tx_id} -> Flag: {status} | Sample label: {actual}")


if __name__ == "__main__":
    main()
