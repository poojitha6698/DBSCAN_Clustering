from sklearn.cluster import DBSCAN
from sklearn.metrics import silhouette_score
import pandas as pd

class ModelTrainer:

    def train_model(self,X):

        model = DBSCAN(
            eps=0.7,
            min_samples=5
        )

        clusters = model.fit_predict(X)

        score = silhouette_score(X, clusters)

        return model, clusters, score