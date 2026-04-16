import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

print("🚀 Training model...")

# dataset
X = [
    [10, 0, 1],
    [25, 1, 3],
    [30, 1, 4],
    [12, 0, 1]
]

y = [0, 1, 1, 0]

model = LogisticRegression()
model.fit(X, y)

# ✅ SAVE MODEL
pickle.dump(model, open("backend/model.pkl", "wb"))

print("✅ model.pkl created successfully!")