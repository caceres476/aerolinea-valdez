# Aerolínea Valdez

**México comienza contigo.** Plataforma académica de vuelos nacionales simulados, diseñada para un examen de aviación del 15 de diciembre de 2026.

## Abrir la aplicación

Abre `index.html` en un navegador moderno. Todos los recursos son locales y los scripts clásicos con `defer` funcionan sin compilación, paquetes o módulos ES.

**Para la presentación se recomienda HTTP local**, porque la forma en que LocalStorage se comparte entre archivos `file://` depende del navegador:

1. Abre esta carpeta en VS Code y usa Live Server, o abre una terminal en esta carpeta.
2. Si tienes Python instalado, ejecuta `python -m http.server 8080 --bind 127.0.0.1`.
3. Abre `http://127.0.0.1:8080/index.html`.
4. Mantén la terminal abierta mientras presentas. Finaliza con Ctrl+C.

No hace falta `npm install`, conexión a Internet, backend ni cuenta. El servidor opcional solo entrega archivos estáticos; no procesa reservaciones.

## Objetivos y tecnologías

Demostrar el diseño de una experiencia de viaje: inspiración, búsqueda, comparación, reservación, boleto y administración local. HTML5 semántico, CSS3 nativo con variables/Grid/Flexbox/media queries, JavaScript ES6+, SVG y LocalStorage. Sin frameworks, APIs de vuelos, pagos ni base de datos.

## Arquitectura y archivos

- Diez páginas: `index.html`, `vuelos.html`, `destinos.html`, `reservacion.html`, `confirmacion.html`, `mis-viajes.html`, `blog.html`, `noticias.html`, `nosotros.html` y `contacto.html`.
- `assets/css/`: variables, base, componentes, páginas y responsive/impresión.
- `assets/js/`: arranque y DOM seguro, navegación, búsqueda, vuelos, reservación, destinos, validación, almacenamiento y contenido editorial.
- `assets/data/`: catálogos independientes de aeropuertos, atractivos, imágenes, ofertas, artículos y noticias.
- `assets/images/`: fotografías locales, manifiesto de atribuciones y recursos por sección.
- `assets/icons/`: logotipo y favicon originales SVG.
- `docs/`: fuentes, pruebas y guía de demostración.
- `scripts/verificar.cjs`: comprobaciones opcionales para desarrollo con Node, que no es utilizado como backend ni es necesario para abrir el sitio.

Se usa un espacio global `AV` para compartir funciones y datos entre scripts clásicos, evitando restricciones de módulos al abrir archivos directamente. Los valores de usuarios se insertan mediante `textContent` y nodos de texto, sin `innerHTML`.

## Reservaciones y tarifas

El autocompletado busca por aeropuerto, ciudad, estado o IATA. Valida rutas distintas, fechas desde hoy, al menos un adulto, infantes hasta la cantidad de adultos y un máximo de nueve pasajeros.

Los vuelos son deterministas a partir de la búsqueda. La distancia Haversine orienta la duración; `Intl.DateTimeFormat` convierte horarios locales con zonas IANA. Se selecciona ida y, si corresponde, regreso. Una aeronave de ejemplo no implica que opere esa ruta.

El asistente contiene itinerario, pasajeros, servicios y confirmación. La tarifa adulta se multiplica por pasajeros: niños 75 %, infantes 10 %. Cargos ficticios: 12 % de la tarifa. Extras por itinerario: $550 por maleta, $180 de prioridad por adulto/niño, $150 por asiento de ida. Se muestran desglosados antes de confirmar. No hay datos bancarios ni documentos.

El código de seis caracteres se genera con `crypto.getRandomValues` y se comprueba que no exista en el navegador. El estado inicial es CONFIRMADA; cancelar conserva el registro como CANCELADA. El boleto se imprime con `window.print()` y una hoja de estilos de impresión.

## Almacenamiento

`storage.js` centraliza lectura, creación, consulta, actualización, cancelación y borrado. Claves: `av_reservaciones_v1`, `av_busqueda_v1`, `av_vuelo_seleccionado_v1` y `av_preferencias_v1`. La última conserva la preferencia de pausa del carrusel. Captura errores de cuota, permisos y JSON corrupto; valida la estructura de reservaciones recuperadas.

Los registros pertenecen solo al navegador y origen actual. No están cifrados ni sincronizados. Utiliza datos ficticios; puedes eliminarlos en Mis viajes. No existe una reserva aérea real.

## Catálogo y fuentes

Hay **80 instalaciones del Sistema Aeroportuario Mexicano y 160 asociaciones**, exactamente dos por instalación. **14 aeropuertos** están habilitados en la simulación; todo el catálogo permanece consultable. En total, 17 con servicio de pasajeros documentado, 13 sin servicio regular según la evidencia y 50 pendientes de verificación comercial individual. La habilitación para reservar se limita a 14 como alcance de la demostración. La cifra oficial agregada se corroboró en Proyectos México/AFAC 2026; las 80 filas nominales y sus códigos se cotejaron con el Excel oficial AFAC del 14 de marzo de 2025, conservado en docs junto a su extracción y un script reproducible. La propia hoja distingue 66 aeropuertos y 14 aeródromos integrantes del SAM, sin añadir pistas privadas ajenas al listado. **No se declara que los 80 registros estén individualmente verificados contra la base nominal AFAC de diciembre de 2026.**

Las **160 fichas turísticas** tienen existencia y ubicación cotejadas con fuentes específicas; la accesibilidad desde cada aeropuerto se evaluó editorialmente, sin publicar distancias no comprobadas.

Las imágenes locales cubren **144 de los 160 atractivos**; los 16 pendientes muestran un aviso en lugar de una foto de otro lugar. Hay 156 fotografías locales en total, aproximadamente 29 MB, cargadas según se necesitan.

Consulta [docs/FUENTES.md](docs/FUENTES.md), [docs/CATALOGO_FUENTES.md](docs/CATALOGO_FUENTES.md) y [docs/IMAGENES_FUENTES.md](docs/IMAGENES_FUENTES.md) para fechas, autores, licencias y limitaciones. Los datos de cada ficha distinguen verificación individual y referencias pendientes.

## Pruebas y presentación

Consulta [docs/PRUEBAS.md](docs/PRUEBAS.md) para resultados realmente ejecutados y pendientes. Las comprobaciones opcionales se ejecutan con `node scripts/verificar.cjs`, sin instalar dependencias. La [guía de cinco minutos](docs/DEMOSTRACION.md) propone un recorrido con datos ficticios.

## Limitaciones

Proyecto estático académico: no inventario real, reservas comerciales, pagos, correos, autenticación o sincronización. Las fotografías y verificaciones operativas pendientes se muestran como tales; no se declara completitud documental vigente ni cobertura visual íntegra del catálogo. Los horarios dependen de la base de zonas horarias del navegador. Las tarifas promocionales son ejemplos orientativos, no una promesa de que el algoritmo produzca ese mismo precio para cualquier fecha.
