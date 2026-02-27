import numpy as np
from sklearn.linear_model import LinearRegression


class OUCalibration:
    def __init__(self):
        self.kappa = None
        self.theta = None
        self.sigma = None

    def fit(self, residuals):
        residuals = np.array(residuals)

        delta_res = residuals[1:] - residuals[:-1]
        lag_res = residuals[:-1]

        model = LinearRegression()
        model.fit(lag_res.reshape(-1, 1), delta_res)

        self.kappa = -model.coef_[0]
        self.theta = model.intercept_ / self.kappa if self.kappa != 0 else 0
        self.sigma = np.std(
            delta_res - model.predict(lag_res.reshape(-1, 1))
        )

        return {
            "kappa": self.kappa,
            "theta": self.theta,
            "sigma": self.sigma
        }