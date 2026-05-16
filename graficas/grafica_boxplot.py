# =============================================================================
# BOXPLOT - DIAGRAMA DE CAJA Y BIGOTE
# =============================================================================
# Archivo: graficas/grafica_boxplot.py
# Descripción: Genera un boxplot (caja y bigote) interactivo.
#
# El boxplot es una herramienta estadística que muestra:
#   - Mediana (línea central de la caja)
#   - Cuartil 1 (Q1): 25% de los datos está por debajo
#   - Cuartil 3 (Q3): 75% de los datos está por debajo
#   - IQR (Rango Intercuartílico): Q3 - Q1
#   - Valores atípicos (outliers): puntos fuera de los bigotes
#   - Bigotes: se extienden hasta 1.5 * IQR desde los cuartiles
#
# Biblioteca utilizada: Plotly Graph Objects + NumPy
# =============================================================================

import plotly.graph_objects as go
import numpy as np


def generar_grafica_boxplot(valores: list, titulo: str, nombre_dato: str) -> str:
    """
    Genera un boxplot (diagrama de caja y bigote) interactivo.

    Parámetros:
    -----------
    valores : list[float]
        Conjunto de datos para el análisis.
        Ejemplo: [12, 15, 14, 10, 18, 20, 9, 22, 14, 16]

    titulo : str
        Título del boxplot.

    nombre_dato : str
        Nombre de la variable analizada (ej: "Temperatura", "Calificaciones").

    Retorna:
    --------
    str
        HTML del boxplot Plotly.
    """

    # Calculamos las estadísticas para mostrar como información adicional
    arr     = np.array(valores)
    q1      = np.percentile(arr, 25)   # Primer cuartil
    q3      = np.percentile(arr, 75)   # Tercer cuartil
    iqr     = q3 - q1                  # Rango intercuartílico
    mediana = np.median(arr)           # Mediana
    media   = np.mean(arr)             # Media aritmética

    # Identificamos los outliers (valores fuera de 1.5*IQR)
    limite_inferior = q1 - 1.5 * iqr
    limite_superior = q3 + 1.5 * iqr
    outliers = [v for v in valores if v < limite_inferior or v > limite_superior]

    # Creamos la figura con Plotly Graph Objects
    fig = go.Figure()

    # Agregamos el boxplot
    fig.add_trace(go.Box(
        y=valores,                       # Datos en el eje Y
        name=nombre_dato,                # Nombre en la leyenda
        boxpoints="all",                 # Mostrar todos los puntos individuales
        jitter=0.3,                      # Dispersar puntos para verlos mejor
        pointpos=-1.8,                   # Posición de los puntos a la izquierda
        marker=dict(
            color="#16A085",             # Color verde para los puntos
            size=7,
            opacity=0.7
        ),
        line=dict(color="#0E6655"),      # Color del borde de la caja
        fillcolor="rgba(22, 160, 133, 0.3)",  # Relleno semitransparente
        boxmean=True                     # Mostrar la media como línea punteada
    ))

    # Texto informativo con las estadísticas
    stats_texto = (
        f"Q1={q1:.2f} | Mediana={mediana:.2f} | Q3={q3:.2f} | "
        f"IQR={iqr:.2f} | Media={media:.2f}"
    )
    if outliers:
        stats_texto += f" | Outliers: {len(outliers)}"

    # Configuramos el layout
    fig.update_layout(
        title={
            "text":    f"{titulo}<br><sup>{stats_texto}</sup>",
            "x":       0.5,
            "xanchor": "center",
            "font":    {"size": 18}
        },
        yaxis_title=nombre_dato,
        plot_bgcolor="white",
        paper_bgcolor="white",
        yaxis=dict(gridcolor="#EEEEEE"),
        height=500,
        showlegend=False
    )

    return fig.to_html(full_html=False, include_plotlyjs="cdn")
