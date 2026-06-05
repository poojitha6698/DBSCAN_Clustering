from sklearn.preprocessing import StandardScaler

class DataTransformation:

    def transform_data(self,df):

        X = df[['Age',
                'Annual Income (k$)',
                'Spending Score (1-100)']]

        scaler = StandardScaler()

        X_scaled = scaler.fit_transform(X)

        return X_scaled, scaler