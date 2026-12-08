# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# Proyecto: Centinela · agente supervisado de triage de alarmas (continúa el de la Unidad 3).

PROYECTO = {
    "nombre": "Centinela · triage supervisado de alarmas de HVAC, refrigeración e iluminación",

    "situacion": (
        "Un centro de monitoreo remoto atiende cadenas de retail multisitio y recibe cerca de 200 alarmas "
        "diarias por cuenta de HVAC, refrigeración e iluminación. Un operador ve entre 15 y 25 en su turno "
        "de ocho horas y hace el triage a mano: abre la alarma, busca el histórico del equipo, consulta el "
        "procedimiento del cliente y decide la prioridad."),
    "brecha": (
        "Tres de cada cuatro alarmas son ruido, y la mitad de ese ruido son repeticiones del mismo sitio y "
        "el mismo equipo porque los umbrales nunca se afinaron con el cliente. Ese patrón es invisible desde "
        "un turno: las repeticiones se reparten entre turnos, operadores y días, así que cada operador vuelve "
        "a diagnosticar desde cero un equipo que ya se diagnosticó tres veces esta semana."),
    "impacto": (
        "El triage consume 19 horas de operador por semana por cuenta antes de resolver nada, con una línea "
        "base de 20 minutos por alarma crítica. El costo de equivocarse es mayor que el del tiempo: una falla "
        "de refrigeración que espera detrás del ruido cuesta entre 10 mil y más de 50 mil pesos de producto "
        "perdido por evento."),
    "necesidad": (
        "Un agente que mire el historial completo que un turno no tiene, reúna el contexto de cada alarma y "
        "deje el caso preparado para que una persona decida, sin despachar ni cerrar nada por su cuenta."),

    # ── Tareas verificables: (tarea, ¿requiere aprobación humana?, razón)
    "tareas": [
        ("Clasifica cada alarma abierta del turno aplicando el piso mínimo de prioridad que corresponde a "
         "su sistema, su bandera de perecedero y el horario del sitio, y marca recurrencia cuando el mismo "
         "equipo repite tres o más veces en 30 días", False, ""),
        ("Reúne el contexto de la alarma —temperatura exterior del sitio a la hora del evento e historial "
         "de 30 días del equipo—, redacta un diagnóstico de dos líneas con su nivel de confianza y lo "
         "registra en el tracker del turno", False, ""),
        ("Crea la orden de trabajo en el sistema de despacho", True,
         "Manda un técnico a un sitio y se le cobra al cliente: no se puede deshacer sin que alguien afuera "
         "ya haya visto el efecto. Enviar el aviso al operador es la otra acción de nivel 3 y pasa por la "
         "misma puerta."),
    ],

    "no_hace": [
        "No cierra alarmas: cerrar afirma que el problema se resolvió, y eso no se puede verificar desde la señal.",
        "No despacha técnico ni proveedor sin aprobación del operador de turno.",
        "No contacta a la tienda, al cliente ni al proveedor por ningún canal.",
        "No modifica umbrales ni setpoints en el sistema del cliente: eso requiere acuerdo contractual.",
        "No clasifica fallas de controlador ni de conectividad: desde la señal no se distingue un corte de red "
        "de un equipo apagado con producto adentro.",
        "No baja una prioridad por debajo del piso mínimo del procedimiento del cliente.",
    ],

    "requisitos_funcionales": [
        "Listar y leer las alarmas abiertas del turno.",
        "Aplicar el piso mínimo de prioridad por sistema, perecedero y horario del sitio.",
        "Contar repeticiones del mismo sitio y equipo en una ventana de 30 días.",
        "Consultar la temperatura exterior del sitio a la hora exacta del evento (API externa).",
        "Consultar documentación técnica mediante un servidor MCP en línea.",
        "Registrar el diagnóstico en el tracker del turno.",
        "Preparar la orden de trabajo y detenerla hasta que una persona la apruebe.",
    ],
    "requisitos_no_funcionales": [
        "Pausar la ejecución a la espera de una aprobación que puede tardar horas, y retomar el mismo hilo "
        "después: es el requisito que obliga a un grafo con estado y no a una cadena.",
        "Un reintento no puede crear dos órdenes de trabajo para la misma alarma (clave de idempotencia).",
        "Degradar en lugar de caerse: si un servicio externo no responde, el diagnóstico continúa sin ese dato "
        "y con la confianza declarada más baja.",
        "Seguridad: ninguna llave en el código ni en las capturas; los datos de contacto del sitio no salen "
        "en las respuestas.",
        "Responder cada solicitud en menos de 30 s con el modelo gratuito.",
    ],
}

# ── Enlace del repositorio de GitHub (acceso de lectura para el docente). Va también en la portada del reporte.
ENLACE_REPO = "https://github.com/alexzego1200-bit/centinela-agente"
