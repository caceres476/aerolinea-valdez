# Fuentes y procedencia

Consulta: **2 de diciembre de 2026**, zona de referencia América/Guatemala.

## Aeropuertos y turismo

Véase [CATALOGO_FUENTES.md](CATALOGO_FUENTES.md) para las fuentes oficiales, la metodología de cotejo, las 80 instalaciones y las 160 asociaciones turísticas. La cifra agregada actual no equivale a una verificación nominal individual vigente. Las 160 fichas turísticas tienen fuentes primarias específicas para existencia y ubicación; las distancias terrestres no verificadas permanecen null. Las fichas conservan su estado y fecha de verificación.

- [Proyectos México / Banobras](https://www.proyectosmexico.gob.mx/como-invertir-en-infraestructura-en-mexico/ciclo-inversion/aeropuertos/): reporta 80 aeropuertos, 67 internacionales y 13 nacionales; atribuye información a AFAC 2026.
- [AFAC, base de aeródromos y helipuertos](https://www.gob.mx/afac/acciones-y-programas/base-de-datos-de-aerodromos-y-helipuertos): el buscador anuncia actualización al 28 de septiembre de 2026. La apertura inicial falló en el navegador de investigación; posteriormente se descargó por HTTP el Excel oficial de septiembre de 2026. Contiene aeródromos y helipuertos y no sustituye la hoja específica del SAM.
- [AFAC, total de aeropuertos](https://www.gob.mx/afac/acciones-y-programas/total-de-aeropuertos-de-la-republica-mexicana): apertura inicial no disponible; posteriormente se obtuvo su enlace al Excel oficial del Sistema Aeroportuario Mexicano de marzo de 2025.
- [SICT, Anuario Estadístico 2025](https://micrs.sct.gob.mx/images/DireccionesGrales/DGP/PDF/DEC-PDF/Anuario_SICT_2025.pdf): total al cierre de 2025. El año de consulta es distinto del corte de la estadística.

Se conservan `docs/AFAC_SISTEMA_2025-03-14.xlsx`, `docs/AFAC_AERODROMOS_2026-09-28.xlsx` y la extracción nominal `docs/AFAC_SISTEMA_EXTRAIDO.json`. El script `python scripts/verificar_catalogo_afac.py` compara las 80 filas oficiales con el catálogo sin dependencias. La hoja específica distingue 66 aeropuertos y 14 aeródromos integrantes del sistema; no se añadió el conjunto de aeródromos privados de la otra base.

## Fotografías

156 fotografías locales, con cobertura de 144 de 160 asociaciones turísticas; 16 fotografías específicas pendientes. Las imágenes se descargaron localmente desde Wikimedia Commons y se redujeron con el servicio de miniaturas de Wikimedia. No se necesitan conexiones externas para visualizarlas. Se conservó JPEG, con dimensiones de aproximadamente 1000–1600 px, para evitar instalar herramientas de conversión. Los archivos tienen atribución individual, autor, licencia y enlace al original en [IMAGENES_FUENTES.md](IMAGENES_FUENTES.md) y `assets/images/manifest.json`.

Las fichas sin fotografía comprobada muestran un estado pendiente; no se presentan paisajes genéricos como si fueran el atractivo específico. Las fotografías de ciudades en promociones y tarjetas de aeropuerto representan la ciudad, no necesariamente cada atractivo asociado.

## Referencia funcional y contenido original

[Avianca](https://www.avianca.com/es) se utilizó como referencia del patrón de navegación, búsqueda y gestión de reservaciones. Su apertura directa falló, pero se consultaron resultados indexados oficiales de reservas y gestión. No se copió código, identidad, logotipo ni contenido.

Los textos editoriales, noticias ficticias, marca, SVG y sistema de diseño de Valdez se redactaron para este ejercicio. Las guías son orientación turística, no instrucciones operacionales de aviación. Los horarios, precios, aeronaves y conexiones son simulados y no constituyen evidencia de rutas comerciales existentes.
