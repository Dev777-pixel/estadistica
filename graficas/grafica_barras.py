# =============================================================================
# GRÁFICA DE BARRAS
# =============================================================================
# Archivo: graficas/grafica_barras.py
# Descripción: Genera una gráfica de barras interactiva usando Plotly.
#
# La gráfica de barras compara magnitudes entre diferentes categorías.
# Es útil cuando queremos visualizar diferencias entre grupos discretos.
#
# Biblioteca utilizada: Plotly Express
# =============================================================================

import plotly.express as px
import plotly.graph_objects as go


def generar_grafica_barras(etiquetas: list, valores: list, titulo: str) -> str:
    """
    Genera una gráfica de barras interactiva.

    Parámetros:
    -----------
    etiquetas : list[str]
        Lista con los nombres de las categorías (eje X).
        Ejemplo: ["Enero", "Febrero", "Marzo"]

    valores : list[float]
        Lista con los valores numéricos de cada categoría (eje Y).
        Ejemplo: [150, 200, 180]

    titulo : str
        Título que aparecerá en la parte superior de la gráfica.

    Retorna:
    --------
    str
        Código HTML de la gráfica interactiva de Plotly.
        Este string se inserta directamente en el template HTML.

    Ejemplo de uso:
    ---------------
    html = generar_grafica_barras(["A","B","C"], [10,20,15], "Mi Gráfica")
    """

    # Creamos la figura usando Plotly Express
    # px.bar() crea automáticamente una gráfica de barras bien formateada
    fig = px.bar(
        x=etiquetas,              # Eje X: categorías
        y=valores,                # Eje Y: valores numéricos
        title=titulo,             # Título de la gráfica
        labels={"x": "Categoría", "y": "Valor"},  # Etiquetas de los ejes
        color=valores,            # Colorear barras según el valor (degradado)
        color_continuous_scale="Blues",  # Paleta de colores azul
        text=valores              # Mostrar el valor encima de cada barra
    )

    # Ajustamos la presentación visual de la gráfica
    fig.update_traces(
        textposition="outside",  # Texto del valor fuera de la barra
        textfont_size=12         # Tamaño del texto
    )

    # Configuramos el diseño general (layout)
    fig.update_layout(
        title={
            "text":    titulo,
            "x":       0.5,         # Centrar el título
            "xanchor": "center",
            "font":    {"size": 20}
        },
        xaxis_title="Categoría",
        yaxis_title="Valor",
        plot_bgcolor="white",       # Fondo blanco
        paper_bgcolor="white",
        showlegend=False,           # Sin leyenda (no necesaria para barras simples)
        height=500                  # Altura de la gráfica en píxeles
    )

    # Convertimos la figura a HTML para incrustarla en la página web
    # full_html=False: no genera una página completa, solo el div con la gráfica
    # include_plotlyjs="cdn": carga Plotly desde internet (más liviano)
    return fig.to_html(full_html=False, include_plotlyjs="cdn")
