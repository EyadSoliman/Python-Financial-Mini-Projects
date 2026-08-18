from detector import load_csv, evaluate_all, log_result

def main() :
    print("\n=== AI-Based Fraud Detector ===\n")
     
    # Load the transactions
    transactions = load_csv()
    if not transactions:
        print("No transactions loaded. Please check your CSV file.")
        return
    
    # Evaluate the transactions
    results = evaluate_all(transactions)

    # Log the results to a file
    log_result(results)
    
    # Show results to the user
    print("\n--- Evaluation Summary ---")
    for tx, (tx_id, status) in zip(transactions, results):
        actual = tx.get("is_fraud", "Unknown")
        print(f"Transaction ID: {tx_id} → Predicted: {status} | Actual: {actual}")


if __name__ == "__main__":
    main()