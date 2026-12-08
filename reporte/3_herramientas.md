| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_alarmas_abiertas | librería | 1 | — | Lista las alarmas abiertas del turno (id, sitio, equipo y sistema). |
| leer_alarma | librería | 1 | alarma_id | Lee el contenido completo de UNA alarma por su id (por ejemplo A-4471) |
| consultar_sitio | librería | 1 | sitio_id | Consulta la ficha de un sitio por su id (por ejemplo S-203): nombre, c |
| historial_del_equipo | librería | 1 | sitio_id, equipo | Cuenta las alarmas del mismo sitio y equipo en los últimos 30 días. |
| registrar_diagnostico | librería | 2 | alarma_id, prioridad, diagnostico | Escribe el diagnóstico y la prioridad en el tracker del turno. No cier |
| crear_work_order | librería | 3 | alarma_id, descripcion | Crea una orden de trabajo en el sistema de despacho. ACCIÓN IRREVERSIB |
| notificar_operador | librería | 3 | destinatario, asunto, cuerpo | Envía un aviso por correo al operador de turno. SALE DEL SISTEMA: |
| estimar_prioridad | propia | 1 | alarma_id | Devuelve el piso mínimo de prioridad de una alarma (ALTA, MEDIA, BAJA  |
| temperatura_del_sitio | API | 1 | sitio_id, marca_tiempo_iso | Consulta la temperatura exterior de un sitio en la hora exacta de una  |
| buscar_documentacion | MCP | 1 | consulta | Busca en documentación técnica en línea (servidor MCP) y devuelve frag |