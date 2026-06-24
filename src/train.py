import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
import joblib
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / 'data' / 'employee_salary.csv'
MODEL_PATH = Path(__file__).resolve().parents[1] / 'model.joblib'


def train_model():
    df = pd.read_csv(DATA_PATH)
    X = df[['experience', 'education', 'location']]
    y = df['salary']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    categorical_features = ['education', 'location']
    numeric_features = ['experience']

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', 'passthrough', numeric_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features),
        ]
    )

    model = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', LinearRegression())
    ])

    model.fit(X_train, y_train)
    score = model.score(X_test, y_test)
    joblib.dump(model, MODEL_PATH)
    print(f'Training complete. R-squared: {score:.2f}')
    print(f'Model saved to {MODEL_PATH}')


if __name__ == '__main__':
    train_model()
