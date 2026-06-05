import pandas as pd

from src.utils import load_object

class PredictPipeline:

    def predict(
            self,
            age,
            income,
            spending_score
    ):

        scaler = load_object(
            "artifacts/scaler.pkl"
        )

        model = load_object(
            "artifacts/model.pkl"
        )

        data = pd.DataFrame(
            [[age,income,spending_score]],
            columns=[
                'Age',
                'Annual Income (k$)',
                'Spending Score (1-100)'
            ]
        )

        scaled = scaler.transform(data)

        cluster = model.fit_predict(scaled)

        return cluster[0]