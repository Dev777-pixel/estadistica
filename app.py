# =============================================================================
# PROYECTO FINAL DE ESTADÍSTICA INFERENCIAL
# Universidad Mariano Gálvez de Guatemala
# Curso: Estadística Inferencial
# =============================================================================
#
# ARCHIVO PRINCIPAL: app.py
# Descripción: Punto de entrada de la aplicación web Flask.
#              Define todas las rutas (URLs) disponibles y conecta la lógica
#              de las gráficas con las vistas HTML.
#
# Lenguaje: Python 3
# Framework Web: Flask
# =============================================================================

from flask import Flask, render_template, request, jsonify

# Importamos todas las funciones que generan las gráficas
# Cada gráfica está en su propio archivo dentro de la carpeta "graficas/"
from graficas.grafica_barras       import generar_grafica_barras
from graficas.grafica_pastel       import generar_grafica_pastel
from graficas.grafica_dispersion   import generar_grafica_dispersion
from graficas.grafica_histograma   import generar_grafica_histograma
from graficas.grafica_lineal       import generar_grafica_lineal
from graficas.grafica_boxplot      import generar_grafica_boxplot

# Importamos las funciones de validación de datos
from utils.validaciones import validar_numeros, validar_etiquetas


# =============================================================================
# INICIALIZACIÓN DE LA APLICACIÓN FLASK
# =============================================================================
# Flask(__name__) crea la aplicación. __name__ le dice a Flask dónde encontrar
# los archivos de recursos (templates, static, etc.)
app = Flask(__name__)

# Clave secreta para manejo de sesiones (buena práctica de seguridad)
app.secret_key = "estadistica_umg_2026"


# =============================================================================
# RUTA PRINCIPAL - Página de inicio
# =============================================================================
@app.route("/")
def index():
    """
    Ruta principal de la aplicación.
    Muestra la página de inicio con el menú de todas las gráficas disponibles.
    """
    # Lista de gráficas disponibles que se mostrarán en el menú principal
    # Cada estudiante puede agregar su gráfica aquí al momento de integrarla
    graficas_disponibles = [
        {
            "nombre":      "Gráfica de Barras",
            "descripcion": "Compara cantidades entre diferentes categorías.",
            "url":         "/barras",
            "icono":       "📊",
            "color":       "#4A90D9"
        },
        {
            "nombre":      "Gráfica de Pastel",
            "descripcion": "Muestra proporciones dentro de un total.",
            "url":         "/pastel",
            "icono":       "🥧",
            "color":       "#E67E22"
        },
        {
            "nombre":      "Gráfica de Dispersión",
            "descripcion": "Analiza la relación entre dos variables numéricas.",
            "url":         "/dispersion",
            "icono":       "🔵",
            "color":       "#27AE60"
        },
        {
            "nombre":      "Histograma",
            "descripcion": "Muestra la distribución de frecuencias de los datos.",
            "url":         "/histograma",
            "icono":       "📈",
            "color":       "#8E44AD"
        },
        {
            "nombre":      "Gráfica Lineal",
            "descripcion": "Representa la evolución de valores a lo largo del tiempo.",
            "url":         "/lineal",
            "icono":       "📉",
            "color":       "#C0392B"
        },
        {
            "nombre":      "Boxplot (Caja y Bigote)",
            "descripcion": "Visualiza la distribución estadística y valores atípicos.",
            "url":         "/boxplot",
            "icono":       "📦",
            "color":       "#16A085"
        },
        # =====================================================================
        # ESPACIO PARA AGREGAR MÁS GRÁFICAS
        # Cada compañero puede agregar su gráfica aquí con el mismo formato:
        # {
        #     "nombre":      "Nombre de la Gráfica",
        #     "descripcion": "Descripción breve",
        #     "url":         "/nombre_ruta",
        #     "icono":       "🔢",
        #     "color":       "#CODIGO_HEX"
        # },
        # =====================================================================
    ]
    # Pre-procesar colores para evitar lógica en las plantillas Jinja
    # (mejora compatibilidad con linters y simplifica el template)
    for g in graficas_disponibles:
        color = g.get("color") or "#0d6efd"
        g["border_color"] = color
        if isinstance(color, str) and color.startswith("#") and len(color) == 7:
            g["bg_color"] = color + "20"
        else:
            g["bg_color"] = color

    return render_template("index.html", graficas=graficas_disponibles)


# =============================================================================
# RUTA: Gráfica de Barras
# =============================================================================
@app.route("/barras", methods=["GET", "POST"])
def barras():
    """
    Maneja la página de la gráfica de barras.
    GET:  Muestra el formulario vacío.
    POST: Procesa los datos ingresados y genera la gráfica.
    """
    grafica_html = None  # La gráfica solo se genera si hay datos
    error        = None  # Mensaje de error en caso de datos inválidos

    if request.method == "POST":
        # Obtenemos los datos enviados por el formulario HTML
        etiquetas_raw = request.form.get("etiquetas", "")
        valores_raw   = request.form.get("valores",   "")
        titulo        = request.form.get("titulo",    "Gráfica de Barras")

        # Validamos que los datos sean correctos antes de graficar
        etiquetas, error_e = validar_etiquetas(etiquetas_raw)
        valores,   error_v = validar_numeros(valores_raw)

        if error_e:
            error = error_e
        elif error_v:
            error = error_v
        elif len(etiquetas) != len(valores):
            error = "La cantidad de etiquetas y valores debe ser igual."
        else:
            # Si los datos son válidos, generamos la gráfica
            grafica_html = generar_grafica_barras(etiquetas, valores, titulo)

    return render_template("grafica_barras.html",
                           grafica=grafica_html,
                           error=error)


# =============================================================================
# RUTA: Gráfica de Pastel
# =============================================================================
@app.route("/pastel", methods=["GET", "POST"])
def pastel():
    """
    Maneja la página de la gráfica de pastel (pie chart).
    """
    grafica_html = None
    error        = None

    if request.method == "POST":
        etiquetas_raw = request.form.get("etiquetas", "")
        valores_raw   = request.form.get("valores",   "")
        titulo        = request.form.get("titulo",    "Gráfica de Pastel")

        etiquetas, error_e = validar_etiquetas(etiquetas_raw)
        valores,   error_v = validar_numeros(valores_raw)

        if error_e:
            error = error_e
        elif error_v:
            error = error_v
        elif len(etiquetas) != len(valores):
            error = "La cantidad de etiquetas y valores debe ser igual."
        else:
            grafica_html = generar_grafica_pastel(etiquetas, valores, titulo)

    return render_template("grafica_pastel.html",
                           grafica=grafica_html,
                           error=error)


# =============================================================================
# RUTA: Gráfica de Dispersión
# =============================================================================
@app.route("/dispersion", methods=["GET", "POST"])
def dispersion():
    """
    Maneja la página de la gráfica de dispersión (scatter plot).
    Requiere dos series de datos: valores X y valores Y.
    """
    grafica_html = None
    error        = None

    if request.method == "POST":
        valores_x_raw = request.form.get("valores_x", "")
        valores_y_raw = request.form.get("valores_y", "")
        titulo        = request.form.get("titulo",     "Gráfica de Dispersión")
        etiqueta_x    = request.form.get("etiqueta_x", "Variable X")
        etiqueta_y    = request.form.get("etiqueta_y", "Variable Y")

        valores_x, error_x = validar_numeros(valores_x_raw)
        valores_y, error_y = validar_numeros(valores_y_raw)

        if error_x:
            error = f"Error en X: {error_x}"
        elif error_y:
            error = f"Error en Y: {error_y}"
        elif len(valores_x) != len(valores_y):
            error = "Las series X e Y deben tener la misma cantidad de valores."
        else:
            grafica_html = generar_grafica_dispersion(
                valores_x, valores_y, titulo, etiqueta_x, etiqueta_y
            )

    return render_template("grafica_dispersion.html",
                           grafica=grafica_html,
                           error=error)


# =============================================================================
# RUTA: Histograma
# =============================================================================
@app.route("/histograma", methods=["GET", "POST"])
def histograma():
    """
    Maneja la página del histograma de frecuencias.
    """
    grafica_html = None
    error        = None

    if request.method == "POST":
        valores_raw = request.form.get("valores",  "")
        titulo      = request.form.get("titulo",   "Histograma de Frecuencias")
        bins_raw    = request.form.get("bins",     "10")
        etiqueta_x  = request.form.get("etiqueta_x", "Valores")

        valores, error_v = validar_numeros(valores_raw)

        # Validamos que el número de intervalos (bins) sea entero positivo
        try:
            bins = int(bins_raw)
            if bins < 2:
                raise ValueError
        except ValueError:
            error = "El número de intervalos debe ser un entero mayor a 1."
            bins = 10

        if error_v:
            error = error_v
        elif len(valores) < 3:
            error = "Se necesitan al menos 3 valores para generar un histograma."
        elif not error:
            grafica_html = generar_grafica_histograma(valores, titulo, bins, etiqueta_x)

    return render_template("grafica_histograma.html",
                           grafica=grafica_html,
                           error=error)


# =============================================================================
# RUTA: Gráfica Lineal
# =============================================================================
@app.route("/lineal", methods=["GET", "POST"])
def lineal():
    """
    Maneja la página de la gráfica lineal (line chart).
    """
    grafica_html = None
    error        = None

    if request.method == "POST":
        etiquetas_raw = request.form.get("etiquetas", "")
        valores_raw   = request.form.get("valores",   "")
        titulo        = request.form.get("titulo",    "Gráfica Lineal")
        etiqueta_x    = request.form.get("etiqueta_x", "Tiempo")
        etiqueta_y    = request.form.get("etiqueta_y", "Valor")

        etiquetas, error_e = validar_etiquetas(etiquetas_raw)
        valores,   error_v = validar_numeros(valores_raw)

        if error_e:
            error = error_e
        elif error_v:
            error = error_v
        elif len(etiquetas) != len(valores):
            error = "La cantidad de etiquetas y valores debe ser igual."
        else:
            grafica_html = generar_grafica_lineal(
                etiquetas, valores, titulo, etiqueta_x, etiqueta_y
            )

    return render_template("grafica_lineal.html",
                           grafica=grafica_html,
                           error=error)


# =============================================================================
# RUTA: Boxplot (Caja y Bigote)
# =============================================================================
@app.route("/boxplot", methods=["GET", "POST"])
def boxplot():
    """
    Maneja la página del boxplot (diagrama de caja y bigote).
    """
    grafica_html = None
    error        = None

    if request.method == "POST":
        valores_raw = request.form.get("valores",  "")
        titulo      = request.form.get("titulo",   "Boxplot - Caja y Bigote")
        nombre_dato = request.form.get("nombre",   "Datos")

        valores, error_v = validar_numeros(valores_raw)

        if error_v:
            error = error_v
        elif len(valores) < 4:
            error = "Se necesitan al menos 4 valores para un boxplot significativo."
        else:
            grafica_html = generar_grafica_boxplot(valores, titulo, nombre_dato)

    return render_template("grafica_boxplot.html",
                           grafica=grafica_html,
                           error=error)


# =============================================================================
# RUTA DE API: Datos de Ejemplo (útil para pruebas)
# =============================================================================
@app.route("/api/ejemplo/<tipo>")
def ejemplo_datos(tipo):
    """
    Retorna datos de ejemplo en formato JSON para cada tipo de gráfica.
    Útil para que los estudiantes prueben rápidamente la aplicación.
    """
    ejemplos = {
        "barras": {
            "etiquetas": "Enero,Febrero,Marzo,Abril,Mayo,Junio",
            "valores":   "150,200,180,220,170,250",
            "titulo":    "Ventas Mensuales 2026"
        },
        "pastel": {
            "etiquetas": "Matemáticas,Estadística,Programación,Física,Química",
            "valores":   "35,25,20,12,8",
            "titulo":    "Distribución de Notas"
        },
        "dispersion": {
            "valores_x": "1,2,3,4,5,6,7,8,9,10",
            "valores_y": "2.1,3.8,5.2,7.1,8.9,10.2,12.1,13.8,15.5,17.2",
            "titulo":    "Correlación de Variables"
        },
        "histograma": {
            "valores": "45,52,48,61,55,63,70,58,49,67,72,53,44,66,59,71,47,64,57,69",
            "titulo":  "Distribución de Calificaciones"
        },
        "lineal": {
            "etiquetas": "2019,2020,2021,2022,2023,2024,2025",
            "valores":   "120,95,140,165,180,210,240",
            "titulo":    "Crecimiento Anual"
        },
        "boxplot": {
            "valores": "12,15,14,10,18,20,9,22,14,16,11,19,13,17,21,8,16,15,20,14",
            "titulo":  "Análisis de Distribución"
        }
    }

    if tipo in ejemplos:
        return jsonify(ejemplos[tipo])
    return jsonify({"error": "Tipo de gráfica no encontrado"}), 404


# =============================================================================
# PUNTO DE ENTRADA DE LA APLICACIÓN
# =============================================================================
# Este bloque solo se ejecuta cuando corremos directamente "python app.py"
# En producción se usa un servidor WSGI (Gunicorn, uWSGI, etc.)
if __name__ == "__main__":
    print("=" * 60)
    print("  Aplicación de Estadística - UMG 2026")
    print("  Iniciando servidor en: http://localhost:5000")
    print("=" * 60)

    # debug=True muestra errores detallados y recarga automáticamente
    # al guardar cambios. En producción debe ser debug=False
    app.run(debug=True, host="0.0.0.0", port=5000)
