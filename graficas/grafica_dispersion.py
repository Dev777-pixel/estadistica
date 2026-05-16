# =============================================================================
# GRÁFICA DE DISPERSIÓN (SCATTER PLOT)
# =============================================================================
# Archivo: graficas/grafica_dispersion.py
# Descripción: Genera una gráfica de dispersión interactiva.
#
# La gráfica de dispersión muestra la relación entre dos variables numéricas.
# Cada punto representa un par de valores (X, Y).
# Es fundamental para analizar correlaciones y tendencias.
#
# Biblioteca utilizada: Plotly Express + Plotly Graph Objects
# =============================================================================

import plotly.express as px
import numpy as np


def generar_grafica_dispersion(valores_x: list, valores_y: list,
                                titulo: str, etiqueta_x: str,
                                etiqueta_y: str) -> str:
    """
    Genera una gráfica de dispersión interactiva con línea de tendencia.

    Parámetros:
    -----------
    valores_x : list[float]
        Valores del eje X (variable independiente).
        Ejemplo: [1, 2, 3, 4, 5]

    valores_y : list[float]
        Valores del eje Y (variable dependiente).
        Ejemplo: [2.1, 3.9, 6.2, 8.1, 9.8]

    titulo : str
        Título de la gráfica.

    etiqueta_x : str
        Nombre descriptivo del eje X.

    etiqueta_y : str
        Nombre descriptivo del eje Y.

    Retorna:
    --------
    str
        HTML de la gráfica Plotly.
    """

    # Creamos la gráfica de dispersión
    # trendline="ols" agrega una línea de regresión lineal (Ordinary Least Squares)
    fig = px.scatter(
        x=valores_x,
        y=valores_y,
        title=titulo,
        labels={"x": etiqueta_x, "y": etiqueta_y},
        trendline="ols",                          # Línea de tendencia lineal
        trendline_color_override="#E74C3C",       # Color rojo para la tendencia
        color_discrete_sequence=["#2980B9"]       # Color azul para los puntos
    )

    # Mejorar la apariencia de los puntos
    fig.update_traces(
        marker=dict(
            size=10,           # Tamaño de cada punto
            opacity=0.8,       # Ligera transparencia
            line=dict(
                width=1,
                color="white"  # Borde blanco en cada punto
            )
        ),
        selector=dict(mode="markers")  # Solo afecta a los puntos, no a la línea
    )

    # Calcular el coeficiente de correlación de Pearson para mostrarlo
    x_arr = np.array(valores_x)
    y_arr = np.array(valores_y)
    if len(x_arr) > 1 and np.std(x_arr) > 0 and np.std(y_arr) > 0:
        correlacion = np.corrcoef(x_arr, y_arr)[0, 1]
        subtitulo   = f"Coeficiente de correlación r = {correlacion:.4f}"
    else:
        subtitulo = ""

    # Configuración del layout
    fig.update_layout(
        title={
            "text":    f"{titulo}<br><sup>{subtitulo}</sup>",
            "x":       0.5,
            "xanchor": "center",
            "font":    {"size": 18}
        },
        xaxis_title=etiqueta_x,
        yaxis_title=etiqueta_y,
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis=dict(gridcolor="#EEEEEE"),  # Cuadrícula gris claro
        yaxis=dict(gridcolor="#EEEEEE"),
        height=500
    )

    return fig.to_html(full_html=False, include_plotlyjs="cdn")
