| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework | LangGraph | LangChain create_agent | Necesito pausa humana con estado y control de las aristas. |
| Memoria de corto plazo | Checkpointer con thread_id por alarma | Reenviar el historial a mano | Se guarda solo, permite reanudar y aísla una alarma de otra. |
| Memoria de largo plazo | Store por cuenta | Un archivo JSON suelto | Los umbrales reajustados son del cliente, no del hilo. |
| Piso de prioridad | Función determinista en código | Dejárselo al prompt | Es el único error que nadie corrige: una alarma crítica clasificada de menos no la mira nadie. |
| Idempotencia | Clave sitio|equipo|marca de tiempo | Confiar en el reintento | Un reintento después de un timeout crearía una segunda orden y un segundo técnico en camino. |
| Conectividad | Nodo sin modelo: siempre SIN CLASIFICAR | Dejar que el modelo decida | Lo pidieron los tres operadores entrevistados en la Unidad 2. |
| Modelo | Gemini (nivel gratuito) | Un modelo de pago | Costo cero para el curso y los datos son sintéticos. |