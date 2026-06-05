import os

from src.components.data_ingestion import DataIngestion
from src.components.data_transformation import DataTransformation
from src.components.model_trainer import ModelTrainer

from src.utils import save_object

class TrainPipeline:

    def run_pipeline(self):

        ingestion = DataIngestion()

        df = ingestion.initiate_data_ingestion()

        transformer = DataTransformation()

        X_scaled, scaler = transformer.transform_data(df)

        trainer = ModelTrainer()

        model, clusters, score = trainer.train_model(X_scaled)

        df["Cluster"] = clusters

        os.makedirs("artifacts",exist_ok=True)

        save_object("artifacts/model.pkl",model)
        save_object("artifacts/scaler.pkl",scaler)

        df.to_csv(
            "artifacts/clustered_data.csv",
            index=False
        )

        print(f"Silhouette Score : {score}")