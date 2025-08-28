import plotly.express as px
import pandas as pd
from pathlib import Path

data_path = Path('../dataset/clientes-v3-preparado.csv')
df = pd.read_csv(data_path)

# Gráfico de dispersão
fig = px.scatter(
    df, x='idade',
    y='salario',
    color='nivel_educacao',
    hover_data=['estado_civil']
)

# Personalização do layout
fig.update_layout(
    title='Idade vs Salário por Nível de Educação',
    xaxis_title='Idade',
    yaxis_title='Salário'
)

fig.show()
