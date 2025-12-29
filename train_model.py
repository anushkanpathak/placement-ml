import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression

# Dummy training data (replace with your real dataset if available)
X = np.array([
    [8.1, 1, 82, 1,1,0,1,1,0,1, 3,1,0, 5,3,2],
    [6.5, 3, 65, 0,0,0,0,1,0,0, 1,0,0, 1,1,0],
    [7.8, 0, 90, 1,1,1,1,1,1,1, 4,1,1, 7,3,2],
])

y = np.array([1, 0, 1])  # 1 = placed, 0 = not placed

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "placement_model.pkl")

print("✅ Placement model retrained and saved successfully")
