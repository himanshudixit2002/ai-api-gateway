import pandas as pd
from sklearn.ensemble import IsolationForest
import numpy as np

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(n_estimators=100, contamination=0.01, random_state=42)
        self.is_fitted = False
        self._warmup()

    def _warmup(self):
        synthetic_data = np.array([
            [100, 20], [150, 25], [200, 30], [50, 15], [300, 45],
            [120, 22], [180, 28], [250, 35], [80, 18], [220, 32]
        ])
        self.model.fit(synthetic_data)
        self.is_fitted = True

    def predict(self, body_size: int, duration_ms: int):
        X = np.array([[body_size, duration_ms]])
        score = self.model.decision_function(X)[0]
        prediction = self.model.predict(X)[0]
        is_anomaly = prediction == -1
        return score, is_anomaly
