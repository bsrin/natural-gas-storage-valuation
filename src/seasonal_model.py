import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression


class SeasonalPriceModel:
    def __init__(self):
        self.model = LinearRegression()
        self.alpha = None
        self.beta = None
        self.a1 = None
        self.b1 = None
        self.start_date = None

    def prepare_features(self, df):
        df = df.copy()
        df["t"] = np.arange(len(df))
        df["cos"] = np.cos(2 * np.pi * df["t"] / 12)
        df["sin"] = np.sin(2 * np.pi * df["t"] / 12)
        return df

    def fit(self, df):
        df = self.prepare_features(df)

        X = df[["t", "cos", "sin"]]
        y = df["Price"]

        self.model.fit(X, y)

        self.alpha = self.model.intercept_
        self.beta, self.a1, self.b1 = self.model.coef_
        self.start_date = df["Date"].min()

        df["fitted"] = self.model.predict(X)
        df["residual"] = df["Price"] - df["fitted"]

        return df

    def forecast(self, last_t, periods=12):
        future_t = np.arange(last_t + 1, last_t + 1 + periods)

        future_df = pd.DataFrame({
            "t": future_t
        })

        future_df["cos"] = np.cos(2 * np.pi * future_df["t"] / 12)
        future_df["sin"] = np.sin(2 * np.pi * future_df["t"] / 12)

        future_df["Predicted"] = self.model.predict(
            future_df[["t", "cos", "sin"]]
        )

        return future_df

    def estimate_price(self, input_date):
        input_date = pd.to_datetime(input_date)
        t = (input_date - self.start_date).days / 30.44

        price = (
            self.alpha
            + self.beta * t
            + self.a1 * np.cos(2 * np.pi * t / 12)
            + self.b1 * np.sin(2 * np.pi * t / 12)
        )

        return float(price)