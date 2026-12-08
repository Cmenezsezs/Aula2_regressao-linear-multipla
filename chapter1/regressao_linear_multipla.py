import numpy as np
import pandas as pd

# Gerar dados Sintéticos
rng= np.random.default_rng(42)

# número de amostras
n = 200

# Gerar variáveis independentes
X1 = rng.uniform(35, 180, n) #área
X2 = rng.integers(1, 6, n) # quarto
X3 = rng.normal(1, 25, n) #distância do centro

# Gerar variável dependente com ruído
error= rng.normal(0, 25, n)

# Modelo de regressão linear escolhido para gerar a variável dependente SINTÉTICAS
preco = (
    80
    + 3.2 * X1
    + 18 * X2
    - 4.5 * X3
    + error
)

# Criar DataFrame
dados = pd.DataFrame(
    {
        "area": X1, #area
        "quarto": X2, #quarto
        "distancia_centro": X3, #distância do centro
        "preco": preco, #variável dependente Y
    }
)

# Criar modelos preditovo

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# Separar variáveis independentes e dependentes
X = dados[["area", "quarto", "distancia_centro"]]
y = dados["preco"]

# Dividir os dados em conjuntos de treino e teste
X_train, X_test, y_train, y_test = train_test_split(X,y, test_size = 0.2, random_state=42)

# Criar o modelo de regressão linear
model = LinearRegression()

# Treinar o modelo
model.fit(X_train, y_train)

# Previsões
y_pred = model.predict(X_test)

# Parâmetros estimados
print("Intercepto:", model.intercept_)

print("Coeficientes:")
for variavel, coeficiente in zip(X.columns, model.coef_):
    print(variavel, coeficiente)

# Avaliação
print("\nMétricas:")
print("MSE:", mean_squared_error(y_test, y_pred))
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R²:", r2_score(y_test, y_pred))

# Visualização dos resultados
import os

os.makedirs("images", exist_ok=True)
import matplotlib.pyplot as plt

plt.scatter(y_test, y_pred)
plt.xlabel("Valores Reais")
plt.ylabel("Valores Preditos")
plt.title("Valores Reais vs Valores Preditos")
plt.savefig("images/real_vs_predito_scatter.png",
            dpi=300, bbox_inches="tight")
plt.show()

#plotar os dados reais e os dados preditos
plt.figure(figsize=(10, 6))
plt.plot(y_test.values, label="Valores Reais", color='blue', marker='o')
plt.plot(y_pred, label="Valores Preditos", color='pink', marker='x')
plt.xlabel("Amostras")
plt.ylabel("Preço")
plt.title("Valores Reais vs Valores Preditos")
plt.legend()
plt.savefig("images/real_vs_predito_linhas.png",
            dpi=300, bbox_inches="tight")
plt.show()
