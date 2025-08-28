# Visualização de Dados Avançada


Este repositório faz parte do meu portfólio acadêmico desenvolvido durante o curso de 
**Análise de Dados – EBAC**.
Aqui estão reunidos notebooks e scripts que exploram técnicas de visualização avançada de dados, 
aplicadas em dados reais com foco em análise exploratória, avaliação de modelos preditivos e 
comunicação visual interativa.

---


## Objetivo

Demonstrar o uso de ferramentas Python para criar visualizações avançadas 
e interativas, com foco em boas práticas, clareza técnica e reprodutibilidade.

- Aplicar bibliotecas como `Plotly`, `Seaborn` e `Matplotlib` para gerar gráficos informativos e interativos
- Avaliar correlações entre variáveis com diferentes métodos estatísticos
- Visualizar o desempenho de modelos de regressão e classificação
- Criar dashboards interativos com filtros dinâmicos usando Dash

Cada notebook documenta uma etapa do processo, com explicações detalhadas e exemplos práticos.

---


## Conteúdo dos Notebooks

### **1. Introdução ao `Plotly`**

- Criação de gráficos interativos básicos como dispersão, pizza e histograma

### **2. Gráficos Avançados**

- Visualizações multivariadas como bolhas, linhas segmentadas e gráficos 3D

### **3. Visualizações Interativas**
- Construção de dashboards com filtros usando `Dash` e `Plotly`

### **4. Visualização Final do Projeto**

- Integração de gráficos com resultados de modelos preditivos e análise de correlação


## Scripts Python

Além dos notebooks interativos, este repositório inclui `scripts .py` que automatizam as etapas do projeto.

Esses scripts são úteis para:

- Executar o processo em ambientes fora do Jupyter
- Integrar o código em pipelines ou aplicações
- Reutilizar funções com maior eficiência

Scripts disponíveis:

- `1_intro_plotly.py` – gráficos interativos básicos com `Plotly`
- `2_graficos_avancados.py` – visualizações multivariadas e segmentadas
- `3_visualizacoes_interativas.py` – construção de dashboard com filtros
- `4_visualizacao_projeto.py` – integração de visualizações com modelos preditivos

## Componentes do Projeto

- `pandas` – manipulação de dados
- `plotly` – gráficos interativos e responsivos
- `matplotlib` – visualizações estáticas e comparativas
- `seaborn` – gráficos estatísticos e mapas de calor
- `scikit-learn` – avaliação de modelos preditivos
- `dash` – construção de dashboards web
- `pathlib` – gerenciamento de arquivos

---


## Aprendizados

- Visualizações bem construídas facilitam a interpretação de dados complexos
- Dash permite transformar análises em interfaces interativas acessíveis via navegador
- A combinação de diferentes bibliotecas amplia a capacidade analítica e comunicativa dos projetos

---


## Como usar este repositório

Você pode explorá-lo de duas formas:

### Notebooks
Organizados por etapas e executáveis em ambiente Jupyter.
Cada notebook contém explicações, células comentadas e exemplos práticos.

### Scripts Python

Replicam o conteúdo dos notebooks de forma automatizada.

Para executar:

````
python scripts/2_graficos_avancados.py
````

Antes de executar, instale as dependências:

````
pip install -r requirements.txt
````

As imagens geradas estão na pasta `graficos/` e os dados utilizados estão em `dataset/`.

---

### Sobre mim

Sou estudante de Análise de Dados e este projeto faz parte da minha jornada de aprendizado 
técnico e prático.
Cada notebook foi construído com dedicação e foco para transformar dados em conhecimento.
