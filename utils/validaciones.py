# =============================================================================
# VALIDACIONES DE DATOS
# =============================================================================
# Archivo: utils/validaciones.py
# Descripción: Funciones para validar y limpiar los datos ingresados por
#              el usuario antes de pasarlos a las funciones de gráficas.
#
# Es muy importante validar los datos del usuario para evitar errores
# en tiempo de ejecución y dar mensajes claros al usuario.
# =============================================================================


def validar_numeros(texto: str) -> tuple:
    """
    Valida y convierte una cadena de texto con números separados por comas
    en una lista de valores flotantes.

    Parámetros:
    -----------
    texto : str
        Cadena con números separados por comas.
        Ejemplo: "10, 20.5, 30, 15.8"

    Retorna:
    --------
    tuple (lista, error)
        - lista: list[float] con los valores convertidos si todo es válido.
        - error: str con mensaje de error, o None si no hay error.

    Ejemplos:
    ---------
    >>> validar_numeros("10, 20, 30")
    ([10.0, 20.0, 30.0], None)

    >>> validar_numeros("10, abc, 30")
    ([], "El valor 'abc' no es un número válido.")

    >>> validar_numeros("")
    ([], "Debes ingresar al menos un valor.")
    """

    # Verificamos que el campo no esté vacío
    if not texto or not texto.strip():
        return [], "Debes ingresar al menos un valor numérico."

    # Dividimos por comas y limpiamos espacios en blanco
    partes = [parte.strip() for parte in texto.split(",")]

    # Filtramos partes vacías (por si el usuario pone comas dobles "10,,20")
    partes = [p for p in partes if p]

    if not partes:
        return [], "No se encontraron valores válidos."

    # Intentamos convertir cada parte a número flotante
    valores = []
    for parte in partes:
        try:
            numero = float(parte)
            valores.append(numero)
        except ValueError:
            return [], f"El valor '{parte}' no es un número válido. Usa solo números separados por comas."

    # Verificamos que haya al menos un valor
    if len(valores) == 0:
        return [], "Debes ingresar al menos un valor numérico."

    # Verificamos que no haya demasiados valores (límite razonable)
    if len(valores) > 500:
        return [], "Se permite un máximo de 500 valores."

    return valores, None


def validar_etiquetas(texto: str) -> tuple:
    """
    Valida y convierte una cadena de texto con etiquetas separadas por comas
    en una lista de strings.

    Parámetros:
    -----------
    texto : str
        Cadena con etiquetas separadas por comas.
        Ejemplo: "Enero, Febrero, Marzo"

    Retorna:
    --------
    tuple (lista, error)
        - lista: list[str] con las etiquetas si todo es válido.
        - error: str con mensaje de error, o None si no hay error.

    Ejemplos:
    ---------
    >>> validar_etiquetas("Enero, Febrero, Marzo")
    (['Enero', 'Febrero', 'Marzo'], None)

    >>> validar_etiquetas("")
    ([], "Debes ingresar al menos una etiqueta.")
    """

    # Verificamos que el campo no esté vacío
    if not texto or not texto.strip():
        return [], "Debes ingresar al menos una etiqueta."

    # Dividimos por comas y limpiamos espacios
    etiquetas = [e.strip() for e in texto.split(",")]

    # Filtramos etiquetas vacías
    etiquetas = [e for e in etiquetas if e]

    if not etiquetas:
        return [], "No se encontraron etiquetas válidas."

    # Verificamos longitud máxima de cada etiqueta
    for etq in etiquetas:
        if len(etq) > 100:
            return [], f"La etiqueta '{etq[:20]}...' es demasiado larga (máximo 100 caracteres)."

    # Verificamos límite de etiquetas
    if len(etiquetas) > 100:
        return [], "Se permite un máximo de 100 etiquetas."

    return etiquetas, None


def validar_entero_positivo(texto: str, nombre_campo: str = "valor") -> tuple:
    """
    Valida que un texto represente un número entero positivo.

    Parámetros:
    -----------
    texto : str
        Texto a validar.

    nombre_campo : str
        Nombre del campo para mensajes de error más descriptivos.

    Retorna:
    --------
    tuple (int_o_None, error)
    """
    try:
        valor = int(texto.strip())
        if valor <= 0:
            return None, f"El {nombre_campo} debe ser un número positivo."
        return valor, None
    except (ValueError, AttributeError):
        return None, f"El {nombre_campo} debe ser un número entero válido."
