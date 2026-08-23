from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import pandas as pd

def create_feature_engineering_pipeline(numerical_features, categorical_features):
    numerical_transformer = StandardScaler()
    categorical_transformer = OneHotEncoder(handle_unknown='ignore')

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_features),
            ('cat', categorical_transformer, categorical_features)
        ]
    )

    return Pipeline(steps=[('preprocessor', preprocessor)])

def prepare_data(df):
    # Example feature engineering steps
    df['maintenance_duration'] = (df['end_time'] - df['start_time']).dt.total_seconds() / 3600
    df['is_urgent'] = df['priority'].apply(lambda x: 1 if x == 'high' else 0)
    
    # Select features and target
    features = df[['maintenance_duration', 'is_urgent', 'department']]
    target = df['status']  # Assuming 'status' is the target variable

    return features, target

def main():
    # Example usage
    data = pd.read_csv('maintenance_data.csv')  # Load your data here
    features, target = prepare_data(data)
    
    numerical_features = ['maintenance_duration', 'is_urgent']
    categorical_features = ['department']
    
    pipeline = create_feature_engineering_pipeline(numerical_features, categorical_features)
    X_transformed = pipeline.fit_transform(features)

    return X_transformed, target

if __name__ == "__main__":
    main()