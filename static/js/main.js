/* =============================================================================
   JAVASCRIPT PRINCIPAL - EstadísticaApp UMG 2026
   Archivo: static/js/main.js
   Descripción: Funciones JavaScript del lado del cliente (front-end).
                Maneja interacciones de usuario, validaciones en tiempo real
                y mejoras de experiencia de usuario (UX).
   ============================================================================= */


/**
 * Función que se ejecuta cuando el DOM está completamente cargado.
 * Es el equivalente al "main" en Python pero para JavaScript.
 */
document.addEventListener("DOMContentLoaded", function () {

    // Inicializar tooltips de Bootstrap (cuadros de ayuda al pasar el mouse)
    const tooltipElements = document.querySelectorAll('[data-bs-toggle="tooltip"]');
    tooltipElements.forEach(el => new bootstrap.Tooltip(el));

    // Agregar contador de caracteres a los campos de valores
    inicializarContadores();

    // Marcar como activo el ítem del navbar que corresponde a la página actual
    marcarNavActivo();
});


/**
 * Agrega un contador de elementos bajo los campos de entrada de datos.
 * Muestra cuántos valores ha ingresado el usuario en tiempo real.
 */
function inicializarContadores() {
    // Seleccionamos todos los inputs y textareas que tengan datos de la gráfica
    const campos = document.querySelectorAll(
        'input[name="valores"], input[name="etiquetas"], textarea[name="valores"]'
    );

    campos.forEach(campo => {
        // Creamos el elemento contador
        const contador = document.createElement("small");
        contador.className = "form-text text-primary contador-items";
        contador.innerHTML = "";
        campo.parentNode.appendChild(contador);

        // Actualizamos el contador cada vez que el usuario escribe
        campo.addEventListener("input", function () {
            const items = this.value
                .split(",")
                .map(s => s.trim())
                .filter(s => s.length > 0);

            if (items.length > 0) {
                contador.innerHTML = `<i class="bi bi-check-circle me-1"></i>${items.length} elemento(s) detectado(s)`;
                contador.className = "form-text text-success contador-items";
            } else {
                contador.innerHTML = "";
            }
        });
    });
}


/**
 * Marca como "activo" el enlace del navbar que corresponde a la URL actual.
 * Mejora la navegación indicando en qué página estamos.
 */
function marcarNavActivo() {
    const urlActual = window.location.pathname;
    const enlaces = document.querySelectorAll(".navbar-nav .nav-link, .dropdown-item");

    enlaces.forEach(enlace => {
        // Comparamos el href del enlace con la URL actual
        if (enlace.getAttribute("href") === urlActual) {
            enlace.classList.add("active");
            enlace.style.fontWeight = "bold";
        }
    });
}


/**
 * Función genérica para cargar datos de ejemplo desde la API del servidor.
 * Se llama desde cada template con el tipo de gráfica correspondiente.
 *
 * @param {string} tipo - Tipo de gráfica: "barras", "pastel", "dispersion", etc.
 */
function cargarEjemplo(tipo) {
    // Hacemos una petición GET a nuestra API de ejemplos
    fetch(`/api/ejemplo/${tipo}`)
        .then(response => {
            if (!response.ok) {
                throw new Error("No se pudo cargar el ejemplo.");
            }
            return response.json();
        })
        .then(data => {
            // Para cada campo en los datos del ejemplo, llenamos el formulario
            Object.keys(data).forEach(clave => {
                const campo = document.querySelector(`[name="${clave}"]`);
                if (campo) {
                    campo.value = data[clave];
                    // Disparar el evento "input" para actualizar contadores
                    campo.dispatchEvent(new Event("input"));
                }
            });

            // Mostramos una notificación de éxito
            mostrarNotificacion("✅ Datos de ejemplo cargados. Presiona 'Generar Gráfica'.", "success");
        })
        .catch(error => {
            mostrarNotificacion("❌ Error al cargar el ejemplo: " + error.message, "danger");
        });
}


/**
 * Muestra una notificación temporal (toast) en la parte superior de la pantalla.
 *
 * @param {string} mensaje - Texto a mostrar
 * @param {string} tipo    - "success", "danger", "warning", "info"
 */
function mostrarNotificacion(mensaje, tipo = "info") {
    // Crear o reutilizar el contenedor de notificaciones
    let contenedor = document.getElementById("notificacion-container");
    if (!contenedor) {
        contenedor = document.createElement("div");
        contenedor.id = "notificacion-container";
        contenedor.style.cssText = `
            position: fixed;
            top: 80px;
            right: 20px;
            z-index: 9999;
            max-width: 350px;
        `;
        document.body.appendChild(contenedor);
    }

    // Crear el elemento de notificación
    const notif = document.createElement("div");
    notif.className = `alert alert-${tipo} alert-dismissible fade show shadow-sm`;
    notif.innerHTML = `
        ${mensaje}
        <button type="button" class="btn-close btn-sm" data-bs-dismiss="alert"></button>
    `;

    contenedor.appendChild(notif);

    // Auto-eliminar después de 4 segundos
    setTimeout(() => {
        if (notif.parentNode) {
            notif.classList.remove("show");
            setTimeout(() => notif.remove(), 300);
        }
    }, 4000);
}
