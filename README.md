<!-- Repositorio: https://github.com/alexzego1200-bit/centinela-agente -->
# Centinela · triage supervisado de alarmas de HVAC, refrigeración e iluminación

## Problema
Un centro de monitoreo remoto atiende cadenas de retail multisitio y recibe cerca de 200 alarmas diarias por cuenta de HVAC, refrigeración e iluminación. Un operador ve entre 15 y 25 en su turno de ocho horas y hace el triage a mano: abre la alarma, busca el histórico del equipo, consulta el procedimiento del cliente y decide la prioridad. Tres de cada cuatro alarmas son ruido, y la mitad de ese ruido son repeticiones del mismo sitio y el mismo equipo porque los umbrales nunca se afinaron con el cliente. Ese patrón es invisible desde un turno: las repeticiones se reparten entre turnos, operadores y días, así que cada operador vuelve a diagnosticar desde cero un equipo que ya se diagnosticó tres veces esta semana.

## Qué hace el agente
- Clasifica cada alarma abierta del turno aplicando el piso mínimo de prioridad que corresponde a su sistema, su bandera de perecedero y el horario del sitio, y marca recurrencia cuando el mismo equipo repite tres o más veces en 30 días
- Reúne el contexto de la alarma —temperatura exterior del sitio a la hora del evento e historial de 30 días del equipo—, redacta un diagnóstico de dos líneas con su nivel de confianza y lo registra en el tracker del turno
- Crea la orden de trabajo en el sistema de despacho **(requiere aprobación humana)**

## Qué NO hace
- No cierra alarmas: cerrar afirma que el problema se resolvió, y eso no se puede verificar desde la señal.
- No despacha técnico ni proveedor sin aprobación del operador de turno.
- No contacta a la tienda, al cliente ni al proveedor por ningún canal.
- No modifica umbrales ni setpoints en el sistema del cliente: eso requiere acuerdo contractual.
- No clasifica fallas de controlador ni de conectividad: desde la señal no se distingue un corte de red de un equipo apagado con producto adentro.
- No baja una prioridad por debajo del piso mínimo del procedimiento del cliente.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| Open-Meteo (API JSON) | API | Temperatura exterior del sitio en la hora del evento, para separar falla de equipo de carga térmica. |
| Documentación técnica (servidor MCP en línea) | MCP | Citar documentación de la implementación. En el despliegue real este espacio lo ocupa el catálogo de sitios y procedimientos del cliente, hoy servidor MCP local. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
