# =============================================================================
# MÓDULO DE GRÁFICAS
# =============================================================================
# Este archivo __init__.py convierte la carpeta "graficas/" en un módulo Python.
# Aquí se puede exportar todas las funciones de gráficas para fácil acceso.
#
# CÓMO AGREGAR UNA NUEVA GRÁFICA (para cada compañero):
# 1. Crea un archivo nuevo: graficas/grafica_nombre.py
# 2. Define tu función: generar_grafica_nombre(parametros)
# 3. Retorna el HTML de Plotly usando fig.to_html(full_html=False)
# 4. Importa tu función en app.py
# 5. Agrega la ruta en app.py
# 6. Crea el template en templates/grafica_nombre.html
# 7. Agrega tu gráfica al listado en la función index() de app.py
# =============================================================================
