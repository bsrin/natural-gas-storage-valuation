import pandas as pd
import matplotlib.pyplot as plt

from src.seasonal_model import SeasonalPriceModel
from src.ou_calibration import OUCalibration
from src.storage_contract import price_storage_contract_multi


def load_data():
    df = pd.read_csv("data/gas_prices.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").reset_index(drop=True)
    return df


def main():
    df = load_data()

    seasonal_model = SeasonalPriceModel()
    df = seasonal_model.fit(df)

    ou_model = OUCalibration()
    ou_params = ou_model.fit(df["residual"])

    print("OU Parameters:", ou_params)

    # Plot fit
    plt.figure(figsize=(10, 5))
    plt.plot(df["Date"], df["Price"], label="Actual")
    plt.plot(df["Date"], df["fitted"], label="Fitted")
    plt.legend()
    plt.title("Natural Gas Seasonal Model Fit")
    plt.show()

    # Example storage pricing
    contract_value = price_storage_contract_multi(
        injection_dates=["2025-01-31", "2025-02-28"],
        withdrawal_dates=["2025-06-30", "2025-07-31"],
        quantity_per_injection=100,
        quantity_per_withdrawal=100,
        injection_rate=100,
        withdrawal_rate=100,
        max_storage=500,
        storage_cost_per_month=50,
        price_function=seasonal_model.estimate_price
    )

    print("Estimated Contract Value:", contract_value)


if __name__ == "__main__":
    main()