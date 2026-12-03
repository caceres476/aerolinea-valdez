# Registro de pruebas — Aerolínea Valdez

Fecha: **2 de diciembre de 2026**, América/Guatemala. Navegador Chromium integrado en Codex, servidor estático Python sobre `127.0.0.1:8081`. Datos utilizados ficticios; no hubo pagos, correos o reservas reales.

## Verificación funcional en navegador

| Prueba ejecutada | Resultado y evidencia |
|---|---|
| Carga de las diez páginas | Aprobada: título, encabezado y contenido de main presentes. Confirmación consultada con un código real de prueba; reservación sin selección muestra estado vacío. |
| Consola JavaScript | Aprobada en revisión nueva de diez páginas: cero errores. Una lectura anterior coincidió con cambios simultáneos del catálogo y produjo una advertencia transitoria de referencias; la validación final y la sesión nueva no la reprodujeron. |
| Autocompletado por código y ciudad | Aprobada: MEX devolvió Ciudad de México y AIFA por coincidencia de ciudad; Oaxaca mostró OAX y HUX por estado. Solo aeropuertos habilitados se ofrecen para reservar. |
| Origen igual a destino | Aprobada: MEX/MEX detuvo la búsqueda con mensaje comprensible. |
| Solo ida | Aprobada: ocultó regreso, mostró cuatro vuelos MEX/OAX, permitió elegir uno y completar el boleto. |
| Viaje redondo | Aprobada: MEX/CUN, selección de ida seguida de CUN/MEX y asistente de reservación. |
| Horarios locales | Aprobada para MEX/CUN: salida 06:30, duración 2 h 30 min, llegada 10:00 local; regreso 07:45, llegada MEX 09:15. |
| Filtros de vuelos | Aprobada: tarde, menor duración y ejecutiva dejaron dos resultados de tarde con precio/clase actualizados. |
| Servicios y total | Aprobada: base $3,443 + cargos $413 + maleta $550 + prioridad $180 + asiento $150 = $4,736 MXN. |
| Formularios de pasajeros | Aprobada: un adulto, un niño y un infante generaron tres grupos; validación de edades permitió continuar con datos de ejemplo correctos. |
| Asientos | Aprobada: selección 1A y 3A, cambio visual y precio; asiento ya elegido quedó deshabilitado para el segundo pasajero. Infante excluido del selector de asientos. |
| Confirmación | Aprobada: generó códigos de seis caracteres, estado CONFIRMADA, fecha, pasajeros, itinerario y total. |
| Persistencia | Aprobada: código 6LYRE8 y total $4,736 permanecieron después de recargar la confirmación. |
| Consulta por código/apellido | Aprobada: 6LYRE8 / Valdez Prueba recuperó la reservación. |
| Cancelación | Aprobada: diálogo de confirmación y cambio a CANCELADA sin eliminar el itinerario. |
| Oferta precargada | Aprobada: oferta Cancún cambió destino a CUN conservando origen MEX. Las tarifas de portada son ejemplos orientativos. |
| Catálogo | Aprobada: 80 resultados y siete páginas; buscador OAX devolvió cuatro coincidencias por estado; Jalisco devolvió dos; Siguiente mostró página 2 de 7. |
| Disponibilidad comercial | Aprobada: filtro de demostración devolvió 14, sin servicio regular según fuente devolvió 13 y servicio comercial identificado devolvió 17 en la versión final. |
| Detalle turístico | Aprobada: Oaxaca abrió modal con ICAO MMOX, IATA OAX y dos atractivos; cierre funcional y búsqueda de vuelos disponible. |
| Blog | Aprobada: filtro Cultura dejó dos artículos y Leer más abrió el contenido detallado de arqueología. |
| Contacto | Aprobada: validó y mostró «Solicitud simulada completada. No se envió ningún correo ni se almacenó este mensaje». |
| Menú móvil | Aprobada: abrió/cerró y actualizó aria-expanded en viewport de 390 px. Escape cerró el menú y restauró su nombre accesible. |
| Teclado y foco | Revisión parcial aprobada: asiento 3A seguido por Tab mostró foco visible en 3B; modales nativos y navegación semántica. Pendiente auditoría exhaustiva con lector de pantalla. |

## Responsive y revisión visual

Se midieron **70 combinaciones**: diez páginas en anchos **320, 375, 390, 768, 1024, 1366 y 1920 px**, altura de 900 px. En todas, `document.documentElement.scrollWidth <= innerWidth`: sin desbordamiento horizontal de documento. Esto es una medición geométrica, no una certificación visual de cada elemento.

Se inspeccionaron capturas de portada de escritorio y 390 px; resultados móviles; artículo completo a 320 px; selector de asientos a 320 px con teclado. Se corrigió una distribución demasiado estrecha de filtros móviles convirtiéndolos en una columna. Se reejecutaron las 70 mediciones comprobando que el ancho real `innerWidth` coincidiera con cada ancho solicitado; todas coincidieron y no hubo desbordamientos. También se midió el modal turístico de 320 px, con ancho 267 px y scroll interior de 252 px. La revisión visual muestra fotografías, identidad, formularios y contenido legibles. Los asientos de móvil conservan 44 px de altura.

## Impresión y PDF

El botón `Imprimir / Guardar PDF` invocó la impresión, que bloqueó temporalmente el control automatizado del navegador. Durante esa interacción apareció `comprobante.pdf` en la carpeta del proyecto, producido por Microsoft Print to PDF. No se atribuye la selección del diálogo nativo a la automatización.

Se ejecutaron `pdfinfo` y `pdftoppm`: PDF de una página tamaño carta, boleto MEX/OAX con código ZZ8HFJ, total $2,931 y aviso «No válido para viajar». Se revisó visualmente la página renderizada, sin recortes ni solapamientos. Evidencia: `docs/capturas/boleto-impreso.png`. La exportación queda verificada por el archivo obtenido; la automatización completa del diálogo de impresión no quedó verificada.

## Comprobaciones automáticas de datos y lógica

Ejecutado `node scripts/verificar.cjs`, **12 grupos aprobados**, sin instalar dependencias:

1. 80 aeropuertos, 160 asociaciones, país México, ids únicos y exactamente dos referencias coherentes.
2. Códigos IATA/ICAO no duplicados y coordenadas/zonas horarias válidas para reservación.
3. Rutas distintas, fechas pasadas, regreso anterior, adultos, infantes, máximo de pasajeros y aeropuertos no habilitados.
4. Generación determinista de cuatro vuelos y reversión de ruta.
5. Duraciones, precios y formato de horarios para todos los pares de los 14 aeropuertos habilitados: 182 pares, cuatro opciones por par.
6. Tarifas de adultos/niños/infantes, servicios y cargos con importes esperados independientes.
7. Crear, buscar, impedir código duplicado, cancelar y recuperar reservaciones.
8. JSON corrupto y estructura inválida: recuperación con aviso y sin caída.
9. Error de cuota, eliminación limitada a claves AV y preservación de claves ajenas.
10. Existencia local, autor y licencia de las imágenes base y las 144 asociaciones con fotografías; las imágenes no disponibles se conservan como pendientes.
11. Diez páginas con rutas de scripts, estilos e iconos existentes.
12. Seis artículos, cuatro noticias y seis ofertas con contenido.

Se comprobó sintaxis de todos los archivos JavaScript con `node --check`. No hay frameworks ni dependencias de ejecución; Node se utiliza exclusivamente para pruebas opcionales, no como backend.

## Cotejo reproducible AFAC

Ejecutado `python scripts/verificar_catalogo_afac.py`: 80 filas oficiales y 80 registros con nombre, código de la fuente, permiso y fila coincidentes; 66 filas de aeropuerto y 14 de aeródromo integrante del SAM. Corte nominal: 14 de marzo de 2025, sin afirmar actualización nominal íntegra de 2026. La validación de servicio cuenta 17 con servicio de pasajeros documentado, 13 sin regular según evidencia y 50 pendientes; 14 habilitados para reservar en la demostración. Se cotejaron las 160 fichas turísticas con fuentes específicas. Esto acredita existencia y ubicación general, sin verificar distancias ni condiciones de acceso para todas las fechas futuras.

## Límites y pruebas pendientes

- Apertura `file://`: la política de la herramienta de navegador bloqueó ese protocolo. No se intentó eludirla. La aplicación utiliza scripts clásicos y recursos locales compatibles con apertura directa, pero su prueba real se ejecutó mediante HTTP. LocalStorage entre archivos depende del navegador; se recomienda Live Server o servidor estático.
- No se ha hecho auditoría integral WCAG, prueba en Safari/Firefox, lector de pantalla, zoom extremo ni medición formal Lighthouse.
- La validación estructural no verifica por sí sola la vigencia aeronáutica, ubicación turística, disponibilidad comercial ni licencias. Consulta el alcance y las fechas en FUENTES.md y CATALOGO_FUENTES.md.
- La opción de borrar datos se verificó en almacenamiento aislado de prueba; no se eliminaron los registros de ejemplo del navegador usado para la demostración.
- Los cambios de regreso en el mismo día se filtran para evitar salidas anteriores a la llegada de ida. No se efectuó prueba visual de cada combinación horaria ni de todas las fechas de cambio de horario fronterizo.

Revisión final después de cerrar los catálogos: portada con eslogan correcto, cero imágenes cargadas rotas y cero errores de consola en la sesión de comprobación final. Los archivos JavaScript pasaron comprobación de sintaxis y el cotejo AFAC confirmó 160/160 fichas con fuentes específicas.
