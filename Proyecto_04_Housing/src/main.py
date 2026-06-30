from cleaning import clean_data,load_data

from training import train, train_test_split
from evaluation import evaluate, mean_absolute_error, r2_score

from visualization import actual_vs_pred

import joblib


PATH = (
"data/raw/train.csv"
)

print(
"Cargando..."
)

df = load_data(PATH)

df = clean_data(df)


print(
"Entrenando..."
)

model, X_test, y_test = (
train(df)
)


mae, r2, pred = (
evaluate(
model,
X_test,
y_test
)
)


joblib.dump(
model,
"models/model.pkl"
)


actual_vs_pred(
y_test,
pred
)


print(
f"MAE: {mae}"
)

print(
f"R2: {r2}"
)

print(
"Terminado"
)