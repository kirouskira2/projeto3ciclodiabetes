import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
import joblib
import os
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Carregar dataset
df = pd.read_csv("scripts/diabetes.csv")

# 2. Limpeza de dados
# Converter colunas para numero e tratar valores nulos
df = df.apply(pd.to_numeric, errors="coerce")
df = df.dropna()

# 3. Separar X (dados) e y (alvo)
X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# 4. Dividir em treino e teste (80% treino, 20% teste)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Criar e treinar o modelo Random Forest
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    random_state=42
)

model.fit(X_train, y_train)

# 6. Avaliação do modelo
pred = model.predict(X_test)

acc = accuracy_score(y_test, pred)
f1 = f1_score(y_test, pred)

print(f"Acurácia: {acc:.2f}")
print(f"F1 Score: {f1:.2f}")

# Gerar Matriz de Confusão (para o relatório)
cm = confusion_matrix(y_test, pred)
plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title("Matriz de Confusão")
plt.ylabel("Real")
plt.xlabel("Previsto")
plt.savefig("scripts/matriz_confusao.png")
print("Gráfico da matriz de confusão salvo em scripts/matriz_confusao.png")

# 7. Salvar o modelo treinado
os.makedirs("app_backend/model", exist_ok=True)
joblib.dump(model, "app_backend/model/diabetes_model.pkl")
print("Modelo salvo em app_backend/model/diabetes_model.pkl")
