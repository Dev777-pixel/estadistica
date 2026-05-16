# =============================================================================
# GRÁFICA LINEAL (LINE CHART)
# =============================================================================
# Archivo: graficas/grafica_lineal.py
# Descripción: Genera una gráfica lineal interactiva.
#
# La gráfica lineal muestra la evolución o tendencia de un valor a lo largo
# de una secuencia ordenada (tiempo, períodos, categorías ordenadas).
# Es ideal para visualizar tendencias, crecimientos y cambios en el tiempo.
#
# Biblioteca utilizada: Plotly Express
# =============================================================================

import plotly.express as px


def generar_grafica_lineal(etiquetas: list, valores: list, titulo: str,
                            etiqueta_x: str, etiqueta_y: str) -> str:
    """
    Genera una gráfica lineal (line chart) interactiva.

    Parámetros:
    -----------
    etiquetas : list[str]
        Nombres de cada punto en el eje X (períodos, categorías, etc.).
        Ejemplo: ["2020", "2021", "2022", "2023"]

    valores : list[float]
        Valor en cada punto.
        Ejemplo: [100, 150, 130, 200]

    titulo : str
        Título de la gráfica.

    etiqueta_x : str
        Nombre del eje X (ej: "Año", "Mes", "Período")

    etiqueta_y : str
        Nombre del eje Y (ej: "Ventas", "Temperatura")

    Retorna:
    --------
    str
        HTML de la gráfica Plotly.
    """

    # Creamos la gráfica lineal con Plotly Express
    fig = px.line(
        x=etiquetas,
        y=valores,
        title=titulo,
        labels={"x": etiqueta_x, "y": etiqueta_y},
        markers=True,                              # Mostrar puntos en cada dato
        color_discrete_sequence=["#C0392B"]        # Color rojo
    )

    # Personalizamos los marcadores (puntos en la línea)
    fig.update_traces(
        marker=dict(
            size=10,            # Tamaño de los puntos
            symbol="circle",    # Forma circular
            color="#C0392B",    # Color rojo
            line=dict(
                width=2,
                color="white"   # Borde blanco
            )
        ),
        line=dict(width=3)      # Grosor de la línea
    )

    # Agregamos anotaciones con los valores en cada punto
    for i, (etq, val) in enumerate(zip(etiquetas, valores)):
        fig.add_annotation(
            x=etq,
            y=val,
            text=str(val),
            showarrow=False,
            yshift=15,         # Desplazar el texto 15px hacia arriba
            font=dict(size=10, color="#333333")
        )

    # Configuramos el layout
    fig.update_layout(
        title={
            "text":    titulo,
            "x":       0.5,
            "xanchor": "center",
            "font":    {"size": 20}
        },
        xaxis_title=etiqueta_x,
        yaxis_title=etiqueta_y,
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis=dict(
            gridcolor="#EEEEEE",
            showline=True,
            linecolor="#CCCCCC"
        ),
        yaxis=dict(
            gridcolor="#EEEEEE",
            showline=True,
            linecolor="#CCCCCC"
        ),
        height=500,
        showlegend=False
    )

    return fig.to_html(full_html=False, include_plotlyjs="cdn")
