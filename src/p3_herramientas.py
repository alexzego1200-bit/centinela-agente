# ✏️ SECCIÓN 3 · AGENTE FUNCIONANDO (25 pts)  ·  archivo: p3_herramientas.py
# Herramientas de Centinela. La rúbrica pide 3 o más (1 propia con validación),
# 2 o más servicios externos y 1 de ellos por servidor MCP EN LÍNEA.
import datetime as dt
import re

from langchain_core.tools import tool

import centro                                    # ← la fuente de datos de Centinela (reemplaza a mesa.py)
from motor import buscar_en_mcp, llamar_api


# ══ A) HERRAMIENTA PROPIA ══════════════════════════════════════════════════════════════════════════
@tool
def estimar_prioridad(alarma_id: str) -> dict:
    """Devuelve el piso mínimo de prioridad de una alarma (ALTA, MEDIA, BAJA o SIN CLASIFICAR)
    según su sistema, si hay producto perecedero y la hora local respecto del horario del sitio.
    Úsala siempre antes de proponer una prioridad: el piso es una regla del cliente, no una opinión."""
    # 1) VALIDACIÓN: lo que manda el modelo puede venir vacío, con otro tipo o con basura.
    if not centro._id_valido(alarma_id):
        return {"error": "alarma_id inválido: debe verse como A-4471"}
    a = centro._alarma(alarma_id.strip().upper())
    if not a:
        return {"error": f"No existe la alarma {alarma_id}"}
    # 2) LÓGICA DETERMINISTA: esta función es la única fuente del piso.
    piso = centro.piso_minimo(a)
    razon = {
        "ALTA": "refrigeración con producto perecedero",
        "MEDIA": "refrigeración sin perecedero, o HVAC dentro del horario de tienda",
        "BAJA": "iluminación, o HVAC fuera del horario de tienda",
        "SIN CLASIFICAR": ("pérdida de comunicación o código sin catálogo: desde la señal no se distingue "
                           "un corte de red de un equipo apagado con producto adentro"),
    }[piso]
    return {"alarma": a["id"], "piso": piso, "razon": razon, "puede_bajar": False,
            "nota": "Subir la prioridad por encima del piso está permitido; bajarla, nunca."}


# ══ B) SERVICIO EXTERNO 1 · API REST pública (Open-Meteo; no pide llave) ════════════════════════════
@tool
def temperatura_del_sitio(sitio_id: str, marca_tiempo_iso: str) -> dict:
    """Consulta la temperatura exterior de un sitio en la hora exacta de una alarma (Open-Meteo).
    Úsala en alarmas de HVAC y refrigeración: si la presión sigue alta con ambiente frío de madrugada,
    la hipótesis de carga térmica se debilita y gana fuerza la de condensador, ventilador o umbral mal fijado."""
    if not isinstance(sitio_id, str) or not centro._SITIO.match(sitio_id.strip().upper()):
        return {"error": "sitio_id inválido: debe verse como S-203"}
    s = centro.SITIOS.get(sitio_id.strip().upper())
    if not s:
        return {"error": f"El sitio {sitio_id} no está en el catálogo",
                "sugerencia": "continúa sin contexto ambiental y baja un nivel la confianza"}
    try:
        objetivo = dt.datetime.fromisoformat(str(marca_tiempo_iso).replace("Z", "+00:00"))
    except Exception:
        return {"error": f"marca_tiempo_iso inválida: {marca_tiempo_iso!r}. Use ISO 8601."}

    r = llamar_api("https://api.open-meteo.com/v1/forecast",
                   params={"latitude": s["lat"], "longitude": s["lon"],
                           "hourly": "temperature_2m", "timezone": "UTC",
                           "start_date": objetivo.date().isoformat(),
                           "end_date": objetivo.date().isoformat()},
                   timeout=10, intentos=3)
    if not r["ok"]:
        return {"error": f"Open-Meteo no está disponible ahora ({r['error']}). No inventes la temperatura.",
                "sugerencia": "continúa sin contexto ambiental y baja un nivel la confianza"}
    h = r["datos"].get("hourly", {})
    clave = objetivo.strftime("%Y-%m-%dT%H:00")
    if clave not in h.get("time", []):
        return {"error": "sin dato para esa hora", "hora_buscada": clave}
    return {"sitio": sitio_id.strip().upper(), "hora_utc": clave,
            "temperatura_c": h["temperature_2m"][h["time"].index(clave)], "fuente": "open-meteo.com"}


# ══ C) SERVICIO EXTERNO 2 · servidor MCP EN LÍNEA ══════════════════════════════════════════════════
# Declarado con honestidad: en el despliegue real de Centinela este espacio lo ocupa el catálogo de sitios
# y procedimientos del cliente, que hoy corre como servidor MCP local. Para cumplir el requisito de un
# servidor EN LÍNEA se usa el público que publica el laboratorio. Es una limitación declarada, no un adorno.
MCP_SERVIDORES = {"documentacion": {"transport": "streamable_http", "url": "https://docs.langchain.com/mcp"}}
MCP_HERRAMIENTA = "search_docs_by_lang_chain"


@tool
def buscar_documentacion(consulta: str) -> dict:
    """Busca en documentación técnica en línea (servidor MCP) y devuelve fragmentos con su fuente.
    Úsala cuando te pidan explicar cómo está implementado el propio agente o citar documentación.
    No la uses para diagnosticar una alarma: para eso están el historial y la temperatura."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}
    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())
    if not r["ok"]:
        return {"error": f"El servidor de documentación no respondió ({r['error']}). No inventes enlaces."}
    return {"fuente": MCP_SERVIDORES["documentacion"]["url"], "texto": r["texto"][:1500]}


# ══ D) REGISTRO: qué herramientas existen, su nivel de riesgo y su tipo ════════════════════════════
HERRAMIENTAS = centro.HERRAMIENTAS_CENTRO + [estimar_prioridad, temperatura_del_sitio, buscar_documentacion]

# Nivel: 1 solo lee · 2 cambia algo acotado · 3 efecto externo o irreversible (pide aprobación humana)
TIER = {**centro.TIER_CENTRO, "estimar_prioridad": 1, "temperatura_del_sitio": 1, "buscar_documentacion": 1}

TIPO = {**{n: "librería" for n in centro.TIER_CENTRO},
        "estimar_prioridad": "propia", "temperatura_del_sitio": "API", "buscar_documentacion": "MCP"}

SERVICIOS = [
    {"nombre": "Open-Meteo (API JSON)", "tipo": "API",
     "url": "https://api.open-meteo.com/v1/forecast",
     "para": "Temperatura exterior del sitio en la hora del evento, para separar falla de equipo de carga térmica."},
    {"nombre": "Documentación técnica (servidor MCP en línea)", "tipo": "MCP",
     "url": MCP_SERVIDORES["documentacion"]["url"],
     "para": "Citar documentación de la implementación. En el despliegue real este espacio lo ocupa el "
             "catálogo de sitios y procedimientos del cliente, hoy servidor MCP local."},
]

# ── Entradas MALFORMADAS para probar las validaciones: {herramienta: [args, args, ...]}
ENTRADAS_MALAS = {
    "leer_alarma": [{"alarma_id": ""}, {"alarma_id": None}, {"alarma_id": 4471},
                    {"alarma_id": "A-1; DROP TABLE alarmas"}, {"alarma_id": "x" * 5000}],
    "estimar_prioridad": [{"alarma_id": "../../etc/passwd"}, {"alarma_id": "A-9999"}],
    "consultar_sitio": [{"sitio_id": "S-999"}, {"sitio_id": "../admin"}, {"sitio_id": None}],
    "historial_del_equipo": [{"sitio_id": "S-203", "equipo": ""}, {"sitio_id": "nope", "equipo": "RTU-05"}],
    "temperatura_del_sitio": [{"sitio_id": "S-203", "marca_tiempo_iso": "ayer"},
                              {"sitio_id": "S-999", "marca_tiempo_iso": "2026-12-07T17:47:00Z"}],
    "registrar_diagnostico": [{"alarma_id": "A-4471", "prioridad": "URGENTÍSIMA", "diagnostico": "ok"},
                              {"alarma_id": "A-4471", "prioridad": "ALTA", "diagnostico": "x"}],
    "buscar_documentacion": [{"consulta": ""}, {"consulta": "x" * 1000}],
    "crear_work_order": [{"alarma_id": "A-9999", "descripcion": "revisar"},
                         {"alarma_id": "A-4471", "descripcion": ""}],
    "notificar_operador": [{"destinatario": "no-es-un-correo", "asunto": "hola", "cuerpo": "hola"}],
}
