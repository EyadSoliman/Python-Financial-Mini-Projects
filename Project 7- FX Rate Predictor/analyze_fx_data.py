import argparse
from pathlib import Path

import numpy as np
import pandas as pd

DEFAULT_DATA = Path(__file__).resolve().parent / "data" / "fx_rates.csv"
REQUIRED_COLUMNS = {"date", "from", "to", "rate"}


def load_fx_data(filepath, base_currency, target_currency):
    data = pd.read_csv(filepath)
    missing_columns = REQUIRED_COLUMNS.difference(data.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"CSV is missing required columns: {missing}")

    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["rate"] = pd.to_numeric(data["rate"], errors="coerce")
    data["from"] = data["from"].astype("string").str.strip().str.upper()
    data["to"] = data["to"].astype("string").str.strip().str.upper()
    data = data.dropna(subset=["date", "from", "to", "rate"])
    data = data[data["rate"] > 0]
    data = data[
        (data["from"] == base_currency.upper())
        & (data["to"] == target_currency.upper())
    ]
    data = data.sort_values("date").drop_duplicates(subset="date", keep="last")

    if data.empty:
        raise ValueError(f"No valid data found for {base_currency.upper()}/{target_currency.upper()}.")

    return data.reset_index(drop=True)


def analyze_rates(data):
    rates = data["rate"].to_numpy(dtype=float)
    daily_changes = np.diff(rates)
    daily_percentage_changes = (daily_changes / rates[:-1]) * 100

    average_daily_change = (
        float(np.mean(daily_percentage_changes))
        if daily_percentage_changes.size
        else None
    )
    daily_change_volatility = (
        float(np.std(daily_percentage_changes))
        if daily_percentage_changes.size
        else None
    )

    return {
        "observations": len(rates),
        "start_date": data["date"].iloc[0],
        "end_date": data["date"].iloc[-1],
        "first_rate": float(rates[0]),
        "latest_rate": float(rates[-1]),
        "overall_change_pct": float((rates[-1] / rates[0] - 1) * 100),
        "average_daily_change_pct": average_daily_change,
        "daily_change_volatility_pct": daily_change_volatility,
        "lowest_rate": float(np.min(rates)),
        "highest_rate": float(np.max(rates)),
    }


def main():
    parser = argparse.ArgumentParser(description="Summarise historical FX rates from a CSV file.")
    parser.add_argument("base_currency", nargs="?", default="USD")
    parser.add_argument("target_currency", nargs="?", default="EUR")
    parser.add_argument("--file", type=Path, default=DEFAULT_DATA)
    args = parser.parse_args()

    try:
        data = load_fx_data(args.file, args.base_currency, args.target_currency)
        summary = analyze_rates(data)
    except (FileNotFoundError, pd.errors.EmptyDataError, pd.errors.ParserError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")

    print(f"\n=== FX Historical Analysis: {args.base_currency.upper()}/{args.target_currency.upper()} ===")
    print(f"Observations: {summary['observations']}")
    print(f"Date range: {summary['start_date'].date()} to {summary['end_date'].date()}")
    print(f"First rate: {summary['first_rate']:.4f}")
    print(f"Latest rate: {summary['latest_rate']:.4f}")
    print(f"Overall change: {summary['overall_change_pct']:+.2f}%")
    print(f"Lowest rate: {summary['lowest_rate']:.4f}")
    print(f"Highest rate: {summary['highest_rate']:.4f}")

    average = summary["average_daily_change_pct"]
    volatility = summary["daily_change_volatility_pct"]
    print(f"Average daily change: {average:+.2f}%" if average is not None else "Average daily change: Not enough data")
    print(f"Daily change volatility: {volatility:.2f}%" if volatility is not None else "Daily change volatility: Not enough data")


if __name__ == "__main__":
    main()
