import joblib
from pathlib import Path
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parents[1] / 'model.joblib'


def predict_salary(experience, education, location):
    model = joblib.load(MODEL_PATH)
    input_df = pd.DataFrame(
        [[experience, education, location]],
        columns=['experience', 'education', 'location'],
    )
    prediction = model.predict(input_df)
    return round(float(prediction[0]), 2)


if __name__ == '__main__':
    sample = [
        (4, 'Bachelor', 'Chicago'),
        (6, 'Master', 'New York'),
    ]
    for entry in sample:
        experience, education, location = entry
        salary = predict_salary(experience, education, location)
        print(f'Experience={experience}, Education={education}, Location={location} -> Predicted Salary=${salary:,.2f}')
