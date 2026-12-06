# Regressão Linear Múltipla com Python

## 1. Descrição do projeto

Este projeto implementa um modelo de Regressão Linear Múltipla utilizando Python e bibliotecas de Machine Learning.

O objetivo é exemplificar ou uso de um modelo de regressão múltipla e, com isso, estimar o preço de imóveis com base em três variáveis explicativas:

- Área do imóvel;
- Quantidade de quartos;
- Distância do centro.

Os dados utilizados são sintéticos e foram gerados com NumPy.

## 2. Tecnologias utilizadas

- Python
- NumPy
- Pandas
- Scikit-learn
- Matplotlib

## 3. Metodologia

O desenvolvimento foi dividido nas seguintes etapas:

1. Geração de dados sintéticos.
2. Construção de um DataFrame com Pandas.
3. Separação das variáveis independentes e dependente.
4. Divisão dos dados em treinamento e teste.
5. Treinamento do modelo de Regressão Linear.
6. Estimação dos coeficientes.
7. Avaliação do desempenho preditivo.

## 4. Avaliação do modelo

O desempenho foi avaliado utilizando:

- Mean Squared Error (MSE);
- Mean Absolute Error (MAE);
- Coeficiente de determinação (R²).

## 5. Visualização dos resultados

O projeto apresenta gráficos comparando os valores reais e os valores preditos pelo modelo.

## 6. Resultados e interpretação

Após o treinamento do modelo de Regressão Linear Múltipla, foram estimados os coeficientes associados às variáveis explicativas: área do imóvel, quantidade de quartos e distância do centro.

O modelo foi avaliado utilizando três métricas:

- **MSE (Mean Squared Error):** mensura a média dos erros de previsão ao quadrado.
- **MAE (Mean Absolute Error):** representa o erro absoluto médio entre os valores reais e preditos.
- **R² (Coeficiente de determinação):** indica a proporção da variabilidade da variável dependente explicada pelo modelo.

### Interpretação dos resultados

Os coeficientes estimados permitem analisar a relação entre cada variável explicativa e o preço dos imóveis, mantendo as demais variáveis constantes.

O gráfico de valores reais versus valores preditos permite avaliar visualmente a capacidade de aproximação do modelo. Quanto mais próximos os pontos estiverem da diagonal de referência, melhor será a concordância entre as previsões e os valores observados.

As métricas MSE, MAE e R² complementam a análise visual, permitindo avaliar quantitativamente o desempenho preditivo.

**Conclusão:** o experimento demonstra a aplicação de um modelo de Regressão Linear Múltipla para um problema de previsão de preços de imóveis, utilizando dados sintéticos e ferramentas do ecossistema Python.

## 7. Como executar

Clone este repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta:

```bash
cd regressao-linear-multipla
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o código:

```bash
python regressao_linear_multipla.py
```

## 8. Autor

Projeto desenvolvido como parte das aulas de Machine Learning com Python, ministradas pelo autor, [Clemerson Menezes](https://www.linkedin.com/in/clemersonmenezes/).

## Licença

Este projeto está sob a licença [MIT](LICENSE).
