import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from src.data_generator import generate_data
from src.preprocess import preprocess
from src.train_model import train
from src.evaluate import evaluate

import seaborn as sns
import matplotlib.pyplot as plt
import os

# Generate data
df = generate_data()

# Preprocess
X, y = preprocess(df)

# Train model
model, X_test, y_test = train(X, y)

# Evaluate
evaluate(model, X_test, y_test)

# Visualization
os.makedirs("outputs", exist_ok=True)

sns.countplot(x='Performance', data=df)
plt.title("Performance Distribution")
plt.savefig("outputs/performance_distribution.png")
plt.show()
# Create folders if not exist
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# 1. Create Synthetic Dataset
# -----------------------------
np.random.seed(42)
n = 500

data = pd.DataFrame({
    'Age': np.random.randint(21, 60, n),
    'Experience': np.random.randint(1, 20, n),
    'Salary': np.random.randint(20000, 150000, n),
    'Training_Hours': np.random.randint(10, 100, n),
    'Department': np.random.choice(['HR', 'IT', 'Sales'], n),
})

# Performance logic
data['Performance'] = np.where(
    (data['Experience'] > 10) & (data['Training_Hours'] > 50),
    'High',
    np.where(data['Training_Hours'] > 30, 'Medium', 'Low')
)

# Save dataset
data.to_csv('data/dataset.csv', index=False)

print("Dataset created successfully!\n")
print(data.head())

# -----------------------------
# 2. Preprocessing
# -----------------------------
df = data.copy()

le = LabelEncoder()
df['Department'] = le.fit_transform(df['Department'])
df['Performance'] = le.fit_transform(df['Performance'])

# -----------------------------
# 3. Split Data
# -----------------------------
X = df.drop('Performance', axis=1)
y = df['Performance']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# -----------------------------
# 4. Model Training
# -----------------------------
model = RandomForestClassifier()
model.fit(X_train, y_train)

# -----------------------------
# 5. Evaluation
# -----------------------------
y_pred = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, y_pred))

print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))

print("\nClassification Report:\n", classification_report(y_test, y_pred))

# -----------------------------
# 6. Visualization
# -----------------------------
sns.countplot(x='Performance', data=data)
plt.title("Performance Distribution")
plt.savefig("outputs/performance_distribution.png")
plt.show()