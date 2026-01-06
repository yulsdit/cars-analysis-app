import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(page_title="Análisis de Vehículos Usados", layout="wide")

# Título principal
st.title('Análisis de Vehículos Usados en EE.UU. 🚗')

# Leer los datos
st.write('Cargando datos...')
df = pd.read_csv('vehicles_us.csv')
st.success('Datos cargados exitosamente!')

# Mostrar información básica
st.header('Información del Dataset')
st.write(f'Total de vehículos: **{len(df):,}**')
st.write(f'Columnas disponibles: **{len(df.columns)}**')

# Mostrar primeras filas
if st.checkbox('Mostrar datos crudos'):
    st.subheader('Primeras 10 filas del dataset')
    st.dataframe(df.head(10))

# Sección de visualizaciones
st.header('Visualizaciones Interactivas')

# Casilla de verificación para histograma de precios
build_histogram_price = st.checkbox('Construir un histograma de Precios')

if build_histogram_price:
    st.write('Construyendo histograma para la distribución de precios')
    
    fig = px.histogram(df, 
                       x='price',
                       nbins=50,
                       title='Distribución de Precios de Vehículos',
                       labels={'price': 'Precio (USD)'},
                       color_discrete_sequence=['#636EFA'])
    
    fig.update_layout(
        xaxis_title='Precio (USD)',
        yaxis_title='Cantidad de Vehículos',
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)

# Casilla de verificación para histograma de odómetro
build_histogram_odometer = st.checkbox('Construir un histograma de Odómetro')

if build_histogram_odometer:
    st.write('Construyendo histograma para la columna odómetro')
    
    # Filtrar valores nulos
    df_clean = df[df['odometer'].notna()]
    
    fig = px.histogram(df_clean,
                       x='odometer',
                       nbins=50,
                       title='Distribución del Odómetro',
                       labels={'odometer': 'Kilometraje'},
                       color_discrete_sequence=['#EF553B'])
    
    fig.update_layout(
        xaxis_title='Kilometraje',
        yaxis_title='Cantidad de Vehículos',
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)

# Casilla de verificación para gráfico de dispersión
build_scatter = st.checkbox('Construir un gráfico de dispersión')

if build_scatter:
    st.write('Construyendo gráfico de dispersión: Precio vs Kilometraje')
    
    # Filtrar valores nulos
    df_clean = df[(df['price'].notna()) & (df['odometer'].notna())]
    
    fig = px.scatter(df_clean,
                     x='odometer',
                     y='price',
                     color='condition',
                     title='Precio vs Kilometraje por Condición del Vehículo',
                     labels={'odometer': 'Kilometraje', 
                             'price': 'Precio (USD)',
                             'condition': 'Condición'},
                     opacity=0.6,
                     hover_data=['model', 'model_year'])
    
    fig.update_layout(
        xaxis_title='Kilometraje',
        yaxis_title='Precio (USD)',
        height=600
    )
    
    st.plotly_chart(fig, use_container_width=True)

# Casilla de verificación adicional para gráfico de barras
build_bar_chart = st.checkbox('Construir un gráfico de barras por tipo de vehículo')

if build_bar_chart:
    st.write('Construyendo gráfico de barras: Cantidad de vehículos por tipo')
    
    vehicle_counts = df['type'].value_counts().reset_index()
    vehicle_counts.columns = ['type', 'count']
    
    fig = px.bar(vehicle_counts,
                 x='type',
                 y='count',
                 title='Cantidad de Vehículos por Tipo',
                 labels={'type': 'Tipo de Vehículo', 'count': 'Cantidad'},
                 color='count',
                 color_continuous_scale='viridis')
    
    fig.update_layout(
        xaxis_title='Tipo de Vehículo',
        yaxis_title='Cantidad',
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)

# Pie de página
st.markdown('---')
st.markdown('**Proyecto de Análisis de Datos** | Desarrollado con Streamlit y Plotly')