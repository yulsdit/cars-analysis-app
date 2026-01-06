# Análisis de Vehículos Usados en EE.UU. 🚗

## Descripción del Proyecto

Esta aplicación web interactiva permite explorar y analizar un conjunto de datos de vehículos usados en Estados Unidos. La aplicación está construida con **Streamlit** y **Plotly**, proporcionando visualizaciones interactivas para entender mejor el mercado de autos usados.

## Funcionalidad

La aplicación ofrece las siguientes características:

### 📊 Visualizaciones Interactivas

- **Histograma de Precios**: Muestra la distribución de precios de los vehículos en el dataset
- **Histograma de Odómetro**: Visualiza la distribución del kilometraje de los vehículos
- **Gráfico de Dispersión**: Analiza la relación entre precio y kilometraje, segmentado por condición del vehículo
- **Gráfico de Barras**: Presenta la cantidad de vehículos disponibles por tipo

### 🔍 Exploración de Datos

- Vista de datos crudos del dataset
- Información general sobre el conjunto de datos (cantidad de vehículos y columnas)
- Filtros automáticos para valores nulos

## Tecnologías Utilizadas

- **Python 3.14**
- **Streamlit**: Framework para aplicaciones web interactivas
- **Pandas**: Manipulación y análisis de datos
- **Plotly Express**: Visualizaciones interactivas

## Cómo Ejecutar la Aplicación

### 1. Clonar el repositorio
```bash
git clone https://github.com/yulsdit/cars-analysis-app.git
cd cars-analysis-app
```

### 2. Crear y activar el entorno virtual
```bash
python -m venv vehicles_env
vehicles_env\Scripts\activate  # En Windows
# source vehicles_env/bin/activate  # En Mac/Linux
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación
```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

## Estructura del Proyecto
```
cars-analysis-app/
├── notebooks/
│   └── EDA.ipynb          # Análisis exploratorio de datos
├── vehicles_env/          # Entorno virtual (no incluido en el repositorio)
├── .gitignore
├── README.md
├── requirements.txt       # Dependencias del proyecto
├── vehicles_us.csv        # Dataset de vehículos
└── app.py                 # Aplicación principal de Streamlit
```

## Dataset

El dataset contiene información sobre 51,525 vehículos usados con las siguientes características:

- Precio
- Año del modelo
- Modelo y marca
- Condición del vehículo
- Número de cilindros
- Tipo de combustible
- Kilometraje (odómetro)
- Tipo de transmisión
- Tipo de vehículo
- Color
- Tracción 4WD
- Fecha de publicación
- Días listado

## Autor

Julieta Rodriguez Guzman

## Licencia

Este proyecto es de código abierto y está disponible para fines educativos.
