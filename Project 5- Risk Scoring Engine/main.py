from risk_engine import get_risk_score
from data_loader import load_csv
import os

def log_risk_results(results):
    """
    Save risk scores to a file.

    Args:
        results (list): List of tuples (transaction_id, score).
    """
    os.makedirs("data", exist_ok=True)
    with open("data/risk_scores.log", "w") as file:
        for tx_id, score in results:
            file.write(f"Transaction ID: {tx_id}, Risk Score: {score}\n")


def main():
    print("\n=== Risk Scoring Engine ===\n")

    transactions = load_csv()
    results = []

    for tx in transactions:
        score = get_risk_score(tx)
        tx_id = tx.get("id", "N/A")
        results.append((tx_id, score))
        print(f"Transaction ID: {tx_id} → Risk Score: {score}")

    log_risk_results(results)

if __name__ == "__main__":
    main()