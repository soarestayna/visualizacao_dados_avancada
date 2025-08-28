import plotly.express as px
import pandas as pd
from pathlib import Path

data_path = Path('../dataset/clientes-v3-preparado.csv')
df = pd.read_csv(data_path)


# Mapa de calor interativo de correlações
df_corr = df[['salario', 'idade', 'anos_experiencia', 'numero_filhos',
              'nivel_educacao_cod', 'area_atuacao', 'estado_cod']].corr()
fig = px.imshow(df_corr, text_auto=True, aspect='auto',
                color_continuous_scale='Viridis',
                title='Mapa de Calor de Correlação')

fig.show()

# Área Plot do salário ao longo da idade
fig = px.area(df, x='idade', y='salario',
              line_group='estado_civil', color='estado_civil',
              title='Evolução do Salário por Idade e Estado Civil')

fig.show()

# Visualização dos Resultados dos Modelos de Classificação e Regressão

# Gráficos para a Classificação

import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix
import seaborn as sns

# Matriz de confusão para Regressão Logística
cm_lr = confusion_matrix(Y_test, Y_prev_lr)
plt.figure(figsize = (8, 6))
sns.heatmap(cm_lr, annot=True, fmt='d', cmap='Blues', cbar=False)
plt.title('Matriz de Confusão: Regressão Logística')
plt.xlabel('Previsto')
plt.ylabel('Real')
plt.show()

# Matriz de confusão para Árvore de Decisão
cm_dt = confusion_matrix(Y_test, Y_prev_dt)
plt.figure(figsize = (8, 6))
sns.heatmap(cm_dt, annot=True, fmt='d', cmap='Purples', cbar=False)
plt.title('Matriz de Confusão: Árvore de Decisão')
plt.xlabel('Previsto')
plt.ylabel('Real')
plt.show()


# Plot de regressão
plt.figure(figsize = (10, 6))
plt.scatter(Y_test, Y_prev, alpha=0.5)
plt.plot([Y_test.min(), Y_test.max()], [Y_test.min(), Y_test.max()], 'k--', lw=4)
plt.title('Valores Reais vs. Predições: Regressão Linear')
plt.xlabel('Previsto')
plt.ylabel('Real')
plt.show()

# Visualização da Correlação
import seaborn as sns
import matplotlib.pyplot as plt

# Heatmap de Correlação de Pearson
plt.figure(figsize = (10, 8))
sns.heatmap(pearson_corr, annot=True, cmap='coolwarm', fmt='2.f')
plt.title('Correlação de Pearson entre Variáveis')
plt.show()

# Heatmap de correlação de Spearman
plt.figure(figsize = (10, 8))
sns.heatmap(spearman_corr, annot=True, cmap='viridis', fmt='2.f')
plt.title('Correlação de Spearman entre Variáveis')
plt.show()


import plotly.express as px

# Visualiazação interativa usando Plotly para a correlação de Pearson
fig = px.imshow(pearson_corr, text_auto=True, aspect='auto',
                color_continuous_scale='RdBu',
                title='Correlação de Pearson Interativa')

fig.show()

# Visualização interativa usando Plotly para a correlação de Spearman
fig = px.imshow(spearman_corr, text_auto=True, aspect='auto',
                color_continuous_scale='RdBu',
                title='Correlação de Spearman Interativa')

fig.show()



