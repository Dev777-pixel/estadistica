# =============================================================================
# HISTOGRAMA DE FRECUENCIAS
# =============================================================================
# Archivo: graficas/grafica_histograma.py
# Descripción: Genera un histograma de frecuencias interactivo.
#
# El histograma muestra cómo se distribuyen los datos agrupándolos en
# intervalos (bins). Es fundamental en estadística para analizar la
# distribución de una variable: si es normal, sesgada, bimodal, etc.
#
# También calcula y muestra estadísticas descriptivas básicas.
#
# Biblioteca utilizada: Plotly Express + NumPy
# =============================================================================

import plotly.express as px
import plotly.graph_objects as go
import numpy as np


def generar_grafica_histograma(valores: list, titulo: str,
                                bins: int, etiqueta_x: str) -> str:
    """
    Genera un histograma de frecuencias con estadísticas descriptivas.

    Parámetros:
    -----------
    valores : list[float]
        Conjunto de datos numéricos a analizar.
        Ejemplo: [45, 52, 61, 48, 70, 55, 63, 58]

    titulo : str
        Título del histograma.

    bins : int
        Número de intervalos (barras) en el histograma.
        Más bins = más detalle, menos bins = más generalización.

    etiqueta_x : str
        Nombre descriptivo para el eje X.

    Retorna:
    --------
    str
        HTML del histograma Plotly.
    """

    # Convertimos a array NumPy para los cálculos estadísticos
    arr = np.array(valores)

    # Calculamos estadísticas descriptivas básicas
    media    = np.mean(arr)         # Promedio aritmético
    mediana  = np.median(arr)       # Valor central
    desv_std = np.std(arr)          # Desviación estándar (dispersión)
    minimo   = np.min(arr)          # Valor mínimo
    maximo   = np.max(arr)          # Valor máximo

    # Creamos el histograma con Plotly Express
    fig = px.histogram(
        x=valores,
        nbins=bins,                       # Número de intervalos
        title=titulo,
        labels={"x": etiqueta_x, "y": "Frecuencia"},
        color_discrete_sequence=["#8E44AD"],  # Color morado
        opacity=0.85
    )

    # Agregamos una línea vertical para la media
    fig.add_vline(
        x=media,
        line_dash="dash",         # Línea punteada
        line_color="#E74C3C",     # Color rojo
        annotation_text=f"Media: {media:.2f}",
        annotation_position="top right",
        line_width=2
    )

    # Agregamos una línea vertical para la mediana
    fig.add_vline(
        x=mediana,
        line_dash="dot",          # Línea de puntos
        line_color="#27AE60",     # Color verde
        annotation_text=f"Mediana: {mediana:.2f}",
        annotation_position="top left",
        line_width=2
    )

    # Preparamos el texto de estadísticas descriptivas para el subtítulo
    stats_texto = (
        f"Media={media:.2f} | Mediana={mediana:.2f} | "
        f"Desv.Std={desv_std:.2f} | Min={minimo:.2f} | Max={maximo:.2f}"
    )

    # Configuramos el layout
    fig.update_layout(
        title={
            "text":    f"{titulo}<br><sup>{stats_texto}</sup>",
            "x":       0.5,
            "xanchor": "center",
            "font":    {"size": 16}
        },
        xaxis_title=etiqueta_x,
        yaxis_title="Frecuencia",
        plot_bgcolor="white",
        paper_bgcolor="white",
        bargap=0.05,             # Espacio pequeño entre barras
        xaxis=dict(gridcolor="#EEEEEE"),
        yaxis=dict(gridcolor="#EEEEEE"),
        height=500,
        showlegend=False
    )

    return fig.to_html(full_html=False, include_plotlyjs="cdn")
