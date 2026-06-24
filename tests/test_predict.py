import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / 'src'))

from predict import predict_salary


def test_predict_salary_returns_number():
    salary = predict_salary(4, 'Bachelor', 'Chicago')
    assert isinstance(salary, float)
    assert salary > 0
