
'''Imagine que temos um conjunto de dados com 30 variáveis explicativas,
 algumas altamente correlacionadas.

 Isso pode provocar:
- Coeficientes muito elevados ou instáveis.
- Sensibilidade a pequenas alterações nos dados.
- Dificuldade de interpretação.
- Sobreajuste (overfitting).
- Baixa capacidade de generalização.
A regularização introduz uma penalização sobre os coeficientes do modelo.

A ideia é encontrar um equilíbrio entre ajuste aos dados e complexidade do modelo.
 '''


import numpy as np
from sklearn.linear_model import Ridge

