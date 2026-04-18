import pandas as pd
import numpy as np
import os

def generate_data():
    os.makedirs("data", exist_ok=True)

    np.random.seed(42)
    n = 500

    data = pd.DataFrame({
        'Age': np.random.randint(21, 60, n),
        'Experience': np.random.randint(1, 20, n),
        'Salary': np.random.randint(20000, 150000, n),
        'Training_Hours': np.random.randint(10, 100, n),
        'Department': np.random.choice(['HR', 'IT', 'Sales'], n),
    })

    data['Performance'] = np.where(
        (data['Experience'] > 10) & (data['Training_Hours'] > 50),
        'High',
        np.where(data['Training_Hours'] > 30, 'Medium', 'Low')
    )

    data.to_csv('data/dataset.csv', index=False)
    return data