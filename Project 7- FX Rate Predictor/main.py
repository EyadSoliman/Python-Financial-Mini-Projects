from fx_data import load_fx_rates
from regression import predict_next_rate

def main():
    
    print("=== FX Rate Predictor ===")
    base = input("Enter base currency (e.g. USD): ").strip().upper()
    target = input("Enter target currency (e.g. EUR): ").strip().upper()

    data = load_fx_rates(base, target)

    if not data:
        print("No data found for this currency pair.")
        return

    try:
        predicted = predict_next_rate(data)
        print(f"\nPredicted next rate for {base} → {target}: {predicted}")
        
    except Exception as e:
        print(f"Error during prediction: {e}")

if __name__ == "__main__":
    main()