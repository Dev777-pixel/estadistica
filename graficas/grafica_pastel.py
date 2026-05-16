# =============================================================================
# GRÁFICA DE PASTEL (PIE CHART)
# =============================================================================
# Archivo: graficas/grafica_pastel.py
# Descripción: Genera una gráfica de pastel (pie chart) interactiva.
#
# La gráfica de pastel muestra la proporción de cada categoría respecto al total.
# Es ideal para representar porcentajes y partes de un todo.
#
# Biblioteca utilizada: Plotly Express
# =============================================================================

import plotly.express as px


def generar_grafica_pastel(etiquetas: list, valores: list, titulo: str) -> str:
    """
    Genera una gráfica de pastel (pie chart) interactiva.

    Parámetros:
    -----------
    etiquetas : list[str]
        Nombres de cada sección del pastel.
        Ejemplo: ["Norte", "Sur", "Este", "Oeste"]

    valores : list[float]
        Valores correspondientes a cada sección.
        Plotly calcula automáticamente los porcentajes.
        Ejemplo: [25, 35, 20, 20]

    titulo : str
        Título de la gráfica.

    Retorna:
    --------
    str
        HTML de la gráfica Plotly lista para incrustar en el template.
    """

    # Creamos la gráfica de pastel con Plotly Express
    fig = px.pie(
        names=etiquetas,     # Etiquetas de cada porción
        values=valores,      # Tamaño de cada porción
        title=titulo,        # Título
        hole=0.3,            # hole > 0 crea un "donut chart"; 0 = pastel sólido
        color_discrete_sequence=px.colors.qualitative.Set3  # Paleta de colores variada
    )

    # Configuramos cómo se muestran las etiquetas en cada porción
    fig.update_traces(
        textposition="inside",       # Texto dentro de cada porción
        textinfo="percent+label",    # Mostrar porcentaje y nombre
        pull=[0.05] * len(etiquetas) # Separar ligeramente cada porción
    )

    # Configuramos el layout general
    fig.update_layout(
        title={
            "text":    titulo,
            "x":       0.5,
            "xanchor": "center",
            "font":    {"size": 20}
        },
        legend={
            "orientation": "v",    # Leyenda vertical
            "x":           1.05,   # Posición fuera de la gráfica
            "y":           0.5
        },
        height=500
    )

    return fig.to_html(full_html=False, include_plotlyjs="cdn")
