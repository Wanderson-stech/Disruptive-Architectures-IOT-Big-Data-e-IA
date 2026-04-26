# \# Pipeline de Dados com IoT e Docker

# 

# \## Sobre o projeto

# Este projeto tem como objetivo processar dados de temperatura de dispositivos IoT utilizando Python, PostgreSQL, Docker e Streamlit.

# 

# O fluxo do projeto é:

# 

# CSV (Kaggle) → ETL Python → PostgreSQL → Views SQL → Dashboard Streamlit

# 

# Dataset utilizado:

# Temperature Readings: IoT Devices (Kaggle)

# 

# \---

# 

# \## Tecnologias utilizadas

# 

# \- Python

# \- PostgreSQL

# \- Docker

# \- Streamlit

# \- Plotly

# \- SQL

# 

# \---

# 

# \## Estrutura do projeto

# 

# ```bash

# iot-pipeline/

# │

# ├── data/

# ├── src/

# ├── sql/

# ├── docs/

# ├── requirements.txt

# ├── docker-compose.yml

# └── README.md

# ```

# 

# \---

# 

# \## Como executar o projeto

# 

# \### 1. Subir o banco PostgreSQL

# 

# ```bash

# docker-compose up -d

# ```

# 

# \---

# 

# \### 2. Instalar dependências

# 

# ```bash

# pip install -r requirements.txt

# ```

# 

# \---

# 

# \### 3. Executar ETL

# 

# ```bash

# python src/etl.py

# ```

# 

# \---

# 

# \### 4. Criar views SQL

# 

# Execute o arquivo:

# 

# ```bash

# sql/views.sql

# ```

# 

# \---

# 

# \### 5. Executar dashboard

# 

# ```bash

# streamlit run src/dashboard.py

# ```

# 

# \---

# 

# \## Dashboard

# 

# O dashboard apresenta:

# 

# \- Média de temperatura por dispositivo

# \- Leituras internas e externas

# \- Temperatura máxima e mínima por dia

# 

# \---

# 

# \## Autor

# 

# Francisco Wanderson Silva Miranda

