# Catálogo aeroportuario y turismo: fuentes y verificación

Consulta: **2 de diciembre de 2026**. No utilizar estos datos para navegación aérea ni para planificar vuelos reales.

## Resultado y cortes de información

- **80 registros nominales cotejados**, uno por cada fila de la hoja oficial AFAC «AEROPUERTOS (80)», corte **14 de marzo de 2025**. Se descargó la fuente que la página oficial enlaza actualmente.
- La cifra agregada de **80 aeropuertos (67 internacionales y 13 nacionales)** se volvió a contrastar con Proyectos México/Banobras, revisión octubre de 2026. Esto no actualiza automáticamente todos los campos de cada ficha a ese corte.
- **160 asociaciones turísticas**, exactamente dos por registro; **160 con existencia y ubicación cotejadas en fuentes oficiales específicas; ninguna pendiente de ese cotejo**. Las descripciones son redacción turística editorial y las distancias desde aeropuertos siguen sin verificar. Esto incluye los 28 atractivos de los 14 aeropuertos habilitados.
- **14 aeropuertos habilitados** para simulación: MEX, NLU, CUN, CZM, MID, OAX, HUX, VER, GDL, MTY, PVR, SJD, TIJ y TQO. No se afirma que existan conexiones reales entre cualquier par.
- **13 con servicioComercial:false**, porque el permiso publicado por AFAC en marzo de 2025 excluye el servicio regular o declara cierre: AZP, CSW, CYW, ACN, Córdoba, JAL, LZC, LOV, Pachuca, PDS, PCM, SFH y ZMM. **50 con servicioComercial:null** por disponibilidad regular activa pendiente. El false describe el corte del permiso y no garantiza ausencia de una modificación posterior.

## Fuentes aeroportuarias descargadas

### Listado nominal oficial del sistema

[AFAC, Sistema Aeroportuario Mexicano](https://www.gob.mx/afac/acciones-y-programas/sistema-aeroportuario-mexicano), archivo [sistema-aeroportuario-mexicano-14-marzo-2025-14032025.xlsx](https://www.gob.mx/cms/uploads/attachment/file/984099/sistema-aeroportuario-mexicano-14-marzo-2025-14032025.xlsx), conservado localmente como `docs/AFAC_SISTEMA_2025-03-14.xlsx`.

La hoja «AEROPUERTOS (80)» contiene **80 filas numeradas** (filas Excel 7 a 86), con códigos, nombre, estado, municipio, operador y operación permitida. La propia fuente distingue **66 registros en columna E (aeropuerto)** y **14 en columna F (aeródromo integrante del SAM)**. Se conservaron los 80 porque son el universo explícito del sistema oficial; no se sumaron aeródromos privados externos para completar una cifra. Cada ficha conserva `infraestructuraFuente` para hacer visible esa distinción.

Los campos `filaFuente`, `fechaCorteNominal`, `nombreOficialAFAC`, `codigoIataFuenteAFAC`, `municipioFuenteAFAC` y `operacionPermitida` permiten auditar el cotejo. La extracción íntegra está en `docs/AFAC_SISTEMA_EXTRAIDO.json`. El permiso para transporte regular **no prueba** que haya itinerarios comerciales activos; por eso los casos sin evidencia comercial se conservan null.

### Base de aeródromos y helipuertos septiembre de 2026

[AFAC, base de aeródromos y helipuertos](https://www.gob.mx/afac/acciones-y-programas/base-de-datos-de-aerodromos-y-helipuertos), archivo [aerodromos-helipuertos-pub-280926-29092026.xlsx](https://www.gob.mx/cms/uploads/attachment/file/1105856/aerodromos-helipuertos-pub-280926-29092026.xlsx), conservado como `docs/AFAC_AERODROMOS_2026-09-28.xlsx`.

Se abrió efectivamente el archivo OOXML mediante ZIP/XML. Contiene **2,192 registros de infraestructura** más dos filas de cabecera. Ninguno está tipificado AEROPUERTO en columna B. **No se utilizó para afirmar que se obtuvo el listado nominal de los 80 aeropuertos al corte septiembre de 2026**. Confirma, por ejemplo, que «Morelos» de Chihuahua es un aeródromo de servicio particular ajeno al universo aeroportuario usado aquí; no debe confundirse con Cuernavaca/Morelos.

La página [Total de aeropuertos de la República Mexicana](https://www.gob.mx/afac/acciones-y-programas/total-de-aeropuertos-de-la-republica-mexicana) también se descargó: enlaza series 2016–2023, por lo que no sustituye una base nominal de 2026.

### Cifra agregada y fuentes complementarias

- [Proyectos México / Banobras, revisión octubre de 2026](https://www.proyectosmexico.gob.mx/como-invertir-en-infraestructura-en-mexico/ciclo-inversion/aeropuertos/): total de 80 y distribución de 67 internacionales y 13 nacionales, atribuidos a AFAC 2026; incluye referencia a la internacionalización de Colima del 17 de septiembre de 2025.
- [SICT, Anuario Estadístico2025, publicado en 2026](https://micrs.sct.gob.mx/images/DireccionesGrales/DGP/PDF/DEC-PDF/Anuario_SICT_2025.pdf#page=95): total de 80 al cierre de 2025. No confundir fecha de publicación y corte.
- [SICT, listado histórico octubre2024](https://micrs.sct.gob.mx/images/DireccionesGrales/DGP/estadistica/Indicador-Mensual/INDI-2024/CI-Octubre_2024.pdf#page=53) y [mapa Anuario2024](https://micrs.sct.gob.mx/images/DireccionesGrales/DGP/PDF/DEC-PDF/Anuario_Estadistico_SICT_2024.pdf#page=91): referencia inicial nominal, luego sustituida por el cotejo directo AFAC 2025.
- [Dataset Airport Codes / OurAirports](https://github.com/datasets/airport-codes): códigos y coordenadas aproximadas de los registros de muestra, cotejados con el universo oficial, sin importar todos los aeródromos del dataset. Datos declarados dominio público por ese proyecto. No es autoridad aeronáutica. La descarga global se eliminó, conservando solo campos pertinentes.
- [INM, códigos IATA de aeropuertos internacionales](https://www.inm.gob.mx/static/pdf/ANEXO_IATA.pdf): **CSW** para Cabo San Lucas. SAM 2025 presenta **CSL** en columna IATA; se conserva la discrepancia en codigoIataFuenteAFAC y se utiliza CSW en la aplicación conforme al anexo INM. Córdoba, Pachuca y Creel conservan IATA:null; NIL y N/D no se convierten en códigos.

## Tipo y metadatos: límites de interpretación

El campo `tipo` produce 63 registros internacionales, 14 nacionales y tres pendientes; expresa el alcance nacional/internacional del permiso descrito en columna K AFAC 2025; Colima incorpora la referencia de internacionalización de septiembre de 2025. Si no hay alcance explícito, se usa **pendiente** (Córdoba, Ensenada y Zamora). No se han forzado los registros individuales para hacerlos coincidir con la distribución agregada de 2026, que refleja otra fecha y una clasificación administrativa distinta.

Se preservan literalmente los campos de fuente; algunas celdas de municipio son incongruentes (por ejemplo, Apodaca en filas de Piedras Negras o Saltillo). No se propagaron esos errores a la ciudad de presentación. Los nombres cortos de ciudad no siempre coinciden con el municipio donde físicamente se ubica una terminal.

Las coordenadas son aproximadas, no aeronáuticas. Córdoba y Pachuca llevan coordenadasVerificadas:false. Las zonas IANA contemplan las reglas fronterizas para Ciudad Juárez y la frontera de Tamaulipas/Coahuila; requieren datos de zonas horarias actualizados en el navegador.

## Evidencia de servicio y ausencia de servicio regular

Los 13 false se sustentan en la **columna K del listado AFAC 2025**, copiada en cada ficha. Incluye operación nacional privada/no regular, operación internacional no regular, fines propios del permisionario o cierre de Córdoba. No se deduce ausencia de vuelos de la mera falta de resultados en un buscador.

Otras fuentes corroboran casos concretos:

- [Celaya, nota publicada por Guanajuato Puerto Interior, noviembre de 2025](https://puertointerior.guanajuato.gob.mx/blog/2025/11/24/aeropuerto-de-celaya-abre-sus-posibilidades-a-escuelas-de-aviacion-y-base-de-aerotaxis/), y [plan municipal, p376](https://iplaneg.guanajuato.gob.mx/seieg/wp-content/uploads/2022/08/PMDUOET_CELAYA_VI.pdf#page=376).
- [Pachuca, Periódico Oficial Hidalgo de 2024, p110](https://periodico.hidalgo.gob.mx/POEHpdfpublic/2024_may_14_alc1_20.pdf#page=110): escuela y taxi aéreo; no vuelos comerciales en el corte descrito.
- [Córdoba, Gaceta Veracruz de 2024, p53](https://www.veracruz.gob.mx/desarrollosocial/wp-content/uploads/sites/12/2025/08/Gac2024-426-Miercoles-23-TOMO-I-Ext.pdf#page=53): aeródromo fuera de operación; posible reactivación privada.

**Del Norte permanece null**, porque el permiso AFAC 2025 sí contempla operación regular. No se usó una concesión de 1972 que la restringía para afirmar ausencia en 2026.

Los 17 true tienen `fuenteServicio` y `verificacionServicio` específicos: [GAP](https://www.aeropuertosgap.com.mx/es/investors/172-inversionistas/preguntas-frecuentes/303-concecion-aereopuertos.html), [OMA Monterrey](https://aeropuertomonterrey.oma.aero/en/en/flights-and-travel-information/popular-destinations.html), [ASUR tráfico octubre de 2026](https://probemonitor.asur.com.mx/media/Comunicados%20de%20prensa/Comunicados%20a%20Bolsa/2026/11/ASUR-Airport-Cancun-Mexico-Passenger-Traffic-Oct-26.pdf), [AIFA](https://cms.aifa.aero/destinos-nacionales), [Aeropuerto Tulum](https://www.aitulum.com/) y [estadística AFAC septiembre de 2026](https://www.gob.mx/cms/uploads/attachment/file/1112827/producto-aeropuertos-es-sep-26-27102026.pdf). No se verificó un calendario de cada ruta a cada fecha.

## Turismo y fotografías

Los 160 textos son redacción original. Los campos verificado, fuente, fechaVerificacion y estadoVerificacion permiten distinguir fichas cotejadas y pendientes. Verificado cubre existencia, ubicación y descripción general; no certifica acceso abierto todos los días ni verifica distancias desde cada aeropuerto. No se publican distancias inventadas: distanciaKm:null.

Los 160 atractivos, incluidos los 28 de los 14 aeropuertos habilitados, tienen fuentes oficiales específicas. Chichén Itzá asociado a CUN está correctamente identificado en **Yucatán** y requiere excursión regional, no traslado urbano. Cuernavaca tiene Palacio de Cortés y Xochicalco; se retiró la asociación inicialmente errónea con Morelos/Chihuahua.

Avisos consultados: INAH señala Xamanhá cerrado temporalmente, Boca de Potrerillos en operación parcial y Guiengola sin infraestructura turística; el Sistema de Información Cultural señala el Museo Histórico Reynosa cerrado temporalmente. Las descripciones lo advierten; consultar la fuente para cambios.

Las fotos son administradas por `AV.attractionImages` y documentadas en `docs/IMAGENES_FUENTES.md`. Los campos imagen:null de esta tabla no significan necesariamente foto faltante cuando existe mapping por id. La aplicación debe resolver primero ese mapping. Reutilizaciones de fotos del mismo atractivo desde distintos aeropuertos son justificadas (El Arco CSW/SJD, Chichén Itzá CUN/CZA), sin presentarlas como lugares distintos.

## Comprobación reproducible

Desde la raíz: `python scripts/verificar_catalogo_afac.py` (Python estándar, sin dependencias). Lee el XLSX oficial y compara nombres, filas, códigos de fuente y operaciones con airports.js. También valida país,160 ids únicos, exactamente dos referencias por aeropuerto y vínculos correctos. Ejecutado con resultado APROBADO. No equivale a una auditoría operacional ni a un cotejo nominal de diciembre de 2026.

## Revisión final y cambios turísticos

- Se verificaron **las 160 asociaciones** mediante fichas o publicaciones primarias de INAH, Secretaría de Cultura, SECTUR, CONANP, UNESCO, instituciones públicas y gobiernos estatales/municipales. No se infirieron enlaces a partir del nombre de un lugar: se consultaron resultados con información específica del recurso enlazado.
- La verificación acredita existencia y ubicación y contrasta las características generales usadas en la ficha; **no representa una auditoría histórica exhaustiva, un cálculo de ruta terrestre ni una garantía de apertura**. Cada ficha detalla el alcance. No se añadieron tiempos de viaje o distancias inventadas.
- **mtt-2** cambió a **Museo de Sitio de San Lorenzo Tenochtitlan, Texistepec**, con ficha primaria del INAH. Se retiró el Museo de Arqueología Olmeca del malecón de Coatzacoalcos, cuya viabilidad como museo abierto estaba cuestionada en declaraciones municipales recogidas por prensa en noviembre de 2025. El nuevo atractivo pertenece a la región próxima a Minatitlán y no se le asigna una foto del museo retirado.
- **mtt-1** conserva el **Malecón de Coatzacoalcos, costero**, junto al Golfo de México; su fuente municipal se refiere explícitamente al malecón costero. No se utilizó la fuente del malecón ribereño para describir o ilustrar un lugar distinto.
- ASUR documenta pasajeros de **Minatitlán, Tapachula y Villahermosa** en octubre de 2026. Se añadió servicioComercial:true a esas tres fichas sin habilitar la simulación de reserva. Resultado: **17 true, 13 false según permiso de 2025 y 50 null**; permanecen **14 habilitados**.
- No se convirtió la actividad agregada de operadores OMA/GAP en disponibilidad individual de cada aeropuerto sin revisar evidencia específica por terminal. Los pendientes no significan ausencia de servicio.

## Fichas turísticas con fuente específica cotejada

- agu-1 — [Barrio de San Marcos](https://www.aguascalientes.gob.mx/VivaAgs/Mapa/Mapa.html) (Aguascalientes).
- agu-2 — [Museo Nacional de la Muerte](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=1169) (Aguascalientes).
- aca-1 — [La Quebrada](https://acapulco.gob.mx/conoce-acapulco/a-donde-ir/) (Guerrero).
- aca-2 — [Fuerte de San Diego](https://lugares.inah.gob.mx/es/node/4271) (Guerrero).
- tgz-1 — [Cañón del Sumidero](https://descubreanp.conanp.gob.mx/es/conanp/ANP?suri=24) (Chiapas).
- tgz-2 — [Chiapa de Corzo](https://www.gob.mx/sectur/articulos/chiapa-de-corzo-chiapas) (Chiapas).
- azp-1 — [Museo Adolfo López Mateos](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=201) (Estado de México).
- azp-2 — [Presa Madín](https://legislacion.edomex.gob.mx/sites/legislacion.edomex.gob.mx/files/files/pdf/gct/2022/sep122.pdf#page=92) (Estado de México).
- hux-1 — [Bahía de Santa Cruz](https://www.oaxaca.gob.mx/sectur/wp-content/uploads/sites/65/2024/08/Bahias_de_Huatulco.pdf#page=4) (Oaxaca).
- hux-2 — [Parque Nacional Huatulco](https://descubreanp.conanp.gob.mx/es/conanp/ANP?suri=69) (Oaxaca).
- csw-1 — [El Arco](https://www.visitaloscabos.travel/blog-spanish/post/conozca-el-arco/) (Baja California Sur).
- csw-2 — [Playa El Médano](https://www.visitaloscabos.travel/que-hacer/playas/playa-el-medano/) (Baja California Sur).
- cpe-1 — [Centro Histórico de Campeche](https://whc.unesco.org/es/list/895) (Campeche).
- cpe-2 — [Edzná](https://lugares.inah.gob.mx/es/node/4339) (Campeche).
- cun-1 — [Chichén Itzá](https://lugares.inah.gob.mx/es/node/4335) (Yucatán).
- cun-2 — [Isla Mujeres](https://www.gob.mx/sectur/articulos/isla-mujeres-quintana-roo-212545) (Quintana Roo).
- mex-1 — [Palacio de Bellas Artes](https://inba.gob.mx/recinto/1/palacio) (Ciudad de México).
- mex-2 — [Bosque de Chapultepec](https://www.proyectos.sedema.cdmx.gob.mx/datos/gocdmx/gaceta-simple/aviso-programa-bosque-de-chapultepec) (Ciudad de México).
- cyw-1 — [Templo del Carmen](https://servicios-ssp.guanajuato.gob.mx/atlas/2020/Municipios/Celaya/Socio%20Organizativo/Sitios%20de%20concentraci%C3%B3n%20masiva%20de%20poblaci%C3%B3n.pdf#page=2) (Guanajuato).
- cyw-2 — [Museo de Celaya Historia Regional](https://sic.cultura.gob.mx/ficha.php?disciplina=&table=museo&table_id=1562) (Guanajuato).
- ctm-1 — [Museo de la Cultura Maya](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=106) (Quintana Roo).
- ctm-2 — [Laguna de Bacalar](https://www.gob.mx/sectur/articulos/bacalar-quintana-roo) (Quintana Roo).
- cza-1 — [Zona arqueológica de Chichén Itzá](https://lugares.inah.gob.mx/es/node/4335) (Yucatán).
- cza-2 — [Valladolid](https://www.gob.mx/sectur/articulos/valladolid-yucatan) (Yucatán).
- cuu-1 — [Museo Histórico de la Revolución](https://sic.cultura.gob.mx/ficha.php?estado_id=8&table=museo&table_id=926) (Chihuahua).
- cuu-2 — [Quinta Gameros](https://amivtac.uach.mx/visitantes/quinta-gameros/) (Chihuahua).
- acn-1 — [Presa de la Amistad](https://www.gob.mx/sre/videos/la-presa-de-la-amistad) (Coahuila).
- acn-2 — [Centro de Ciudad Acuña](https://www.coahuilatransparente.gob.mx/decretos/documentos_decretos/Centro_Historico_%20Acuna.pdf#page=2) (Coahuila).
- cme-1 — [Malecón de Ciudad del Carmen](https://www.congresocam.gob.mx/wp-content/uploads/adjuntos_sitio/PL/LXV/PUNTOS_DE_ACUERDO/PA016LXV1124.pdf#page=2) (Campeche).
- cme-2 — [Playa Norte](https://indecam.campeche.gob.mx/?p=1836) (Campeche).
- cjs-1 — [Museo de la Revolución en la Frontera](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=1465) (Chihuahua).
- cjs-2 — [Parque El Chamizal](https://www.juarez.gob.mx/noticia/31448/implementan-operativo-interinstitucional-para-la-celebraciA3n-de-pascua-en-el-parque-el-chamizal/) (Chihuahua).
- cen-1 — [Laguna del Náinari](https://sidur.sonora.gob.mx/media/attachments/2026/02/26/iar-2025-versiOn-definitiva-con-acuse-de-recibido-26-02-2026.pdf#page=101) (Sonora).
- cen-2 — [Museo de los Yaquis](https://sic.cultura.gob.mx/ficha.php?disciplina=&table=museo&table_id=1218) (Sonora).
- cvm-1 — [Museo Regional de Historia de Tamaulipas](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=475) (Tamaulipas).
- cvm-2 — [Parque Ecológico Los Troncones](https://tamaulipas.gob.mx/2026/07/reafirma-seduma-su-compromiso-con-la-conservacion-de-los-troncones/) (Tamaulipas).
- clq-1 — [Comala](https://lugares.inah.gob.mx/es/node/4838) (Colima).
- clq-2 — [Zona arqueológica La Campana](https://lugares.inah.gob.mx/es/node/4425) (Colima).
- cor-1 — [Portal de Zevallos](https://turismo.cordoba.gob.mx/) (Veracruz).
- cor-2 — [Museo del Café de Córdoba](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=31) (Veracruz).
- czm-1 — [San Gervasio](https://lugares.inah.gob.mx/es/node/4453) (Quintana Roo).
- czm-2 — [Punta Sur](https://cozumelparks.com/es/punta-sur) (Quintana Roo).
- creel-1 — [Lago de Arareko](https://turismo.chihuahua.gob.mx/pueblos/creel/) (Chihuahua).
- creel-2 — [Valle de los Monjes](https://turismo.chihuahua.gob.mx/pueblos/creel/) (Chihuahua).
- cul-1 — [Jardín Botánico de Culiacán](https://economia.culiacan.gob.mx/index.php?catid=32&id=141&view=article) (Sinaloa).
- cul-2 — [Parque Las Riberas](https://economia.culiacan.gob.mx/index.php?catid=32&id=141&view=article) (Sinaloa).
- ntr-1 — [Boca de Potrerillos](https://lugares.inah.gob.mx/en/node/5538) (Nuevo León).
- ntr-2 — [Museo de Historia Mexicana](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=446) (Nuevo León).
- dgo-1 — [Centro Histórico de Durango](https://lugares.inah.gob.mx/es/node/4654) (Durango).
- dgo-2 — [Paseo del Viejo Oeste](https://visit.durango.gob.mx/2026/01/16/centro-de-atencion-al-visitante-paseo-del-viejo-oeste) (Durango).
- ese-1 — [La Bufadora](https://www.bajacalifornia.travel/es/editorial/ensenada-con-ninos-y-sin-estres-2026) (Baja California).
- ese-2 — [Valle de Guadalupe](https://www.bajacalifornia.travel/es/rutas/el-valle-de-guadalupe) (Baja California).
- nlu-1 — [Teotihuacán](https://lugares.inah.gob.mx/es/node/5617) (Estado de México).
- nlu-2 — [Museo Paleontológico de Santa Lucía](https://sic.cultura.gob.mx/ficha.php?disciplina=&table=museo&table_id=2220) (Estado de México).
- gdl-1 — [San Pedro Tlaquepaque](https://secturjal.jalisco.gob.mx/nuestro-estado/fascinate-con-los-pueblos-magicos-de-jalisco) (Jalisco).
- gdl-2 — [Tequila](https://secturjal.jalisco.gob.mx/nuestro-estado/fascinate-con-los-pueblos-magicos-de-jalisco) (Jalisco).
- bjx-1 — [Centro Histórico de Guanajuato](https://lugares.inah.gob.mx/es/node/6132) (Guanajuato).
- bjx-2 — [Centro Histórico de León](https://investment.leon.gob.mx/es/esparcimiento.php) (Guanajuato).
- gym-1 — [San Carlos](https://www.guaymas.gob.mx/dependencies/san-carlos-pueblo-magico.php) (Sonora).
- gym-2 — [Malecón de Guaymas](https://www.guaymas.gob.mx/Heroica-Guaymas) (Sonora).
- hmo-1 — [Cerro de la Campana](https://imca.hermosillo.gob.mx/cerro-de-la-campana/) (Sonora).
- hmo-2 — [Bahía de Kino](https://www.hermosillo.gob.mx/noticias2018/imprimir.aspx?a=17357&template=print-article.htm) (Sonora).
- pachuca-1 — [Reloj Monumental de Pachuca](https://ruts.hidalgo.gob.mx/ver/6693) (Hidalgo).
- pachuca-2 — [Real del Monte](https://www.gob.mx/sectur/articulos/real-de-monte-hidalgo) (Hidalgo).
- zih-1 — [Playa La Ropa](https://zihuatanejodeazueta.gob.mx/conoce-zihua) (Guerrero).
- zih-2 — [Museo Arqueológico de la Costa Grande](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=2107) (Guerrero).
- izt-1 — [Juchitán de Zaragoza](https://revistas.inah.gob.mx/index.php/cuicuilco/article/view/18170) (Oaxaca).
- izt-2 — [Zona arqueológica de Guiengola](https://lugares.inah.gob.mx/es/node/4407) (Oaxaca).
- jal-1 — [Museo de Antropología de Xalapa](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=767) (Veracruz).
- jal-2 — [Coatepec](https://www.sectur.gob.mx/gobmx/pueblos-magicos/coatepec-veracruz/) (Veracruz).
- lap-1 — [Playa Balandra](https://simec.conanp.gob.mx/informacion/ficha/131/pdf?reg=1) (Baja California Sur).
- lap-2 — [Malecón de La Paz](https://turismo.lapaz.gob.mx/atractivos/malecon-de-la-paz) (Baja California Sur).
- lzc-1 — [Playa Eréndira](https://salud.michoacan.gob.mx/ssm-verifica-calidad-de-las-playas-en-la-costa-michoacana/) (Michoacán).
- lzc-2 — [Playa Azul](https://salud.michoacan.gob.mx/ssm-verifica-calidad-de-las-playas-en-la-costa-michoacana/) (Michoacán).
- lto-1 — [Misión de Nuestra Señora de Loreto](https://setuesbcs.gob.mx/mision-de-nuestra-senora-de-loreto-concho/) (Baja California Sur).
- lto-2 — [Parque Nacional Bahía de Loreto](https://descubreanp.conanp.gob.mx/es/conanp/ANP?suri=7) (Baja California Sur).
- lmm-1 — [Jardín Botánico Benjamin Francis Johnston](https://estadisticas.sinaloa.gob.mx/documentos/PLANES/DOCUMENTO%20PDF%20MOCHIS/VII%20-%20POL%C3%8DTICAS%20Y%20ESTRATEGIAS.pdf#page=30) (Sinaloa).
- lmm-2 — [Topolobampo](https://www.ahome.gob.mx/secretaria-de-turismo-de-sinaloa-visita-topolobampo-para-escuchar-al-sector-y-fortalecer-el-desarrollo-del-puerto/) (Sinaloa).
- zlo-1 — [Playa La Audiencia](https://www.gob.mx/semarnat/acciones-y-programas/nmx-120-playa-limpia-sustentable) (Colima).
- zlo-2 — [Centro de Manzanillo](https://www.col.gob.mx/Portal/detalle_noticia/NjE3MDI%3D) (Colima).
- mam-1 — [Museo Casamata](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=925) (Tamaulipas).
- mam-2 — [Playa Bagdad](https://tamaulipas.gob.mx/2025/07/tiene-matamoros-playas-museos-gastronomia-y-mas-turismo/) (Tamaulipas).
- mzt-1 — [Centro Histórico de Mazatlán](https://sic.cultura.gob.mx/ficha.php?table=monumento_icahe&table_id=1350) (Sinaloa).
- mzt-2 — [Malecón de Mazatlán](https://tics.mazatlan.gob.mx/tourist/es/sitios-interes/detalle/7) (Sinaloa).
- mid-1 — [Paseo de Montejo](https://www.merida.gob.mx/municipio/sitiosphp/merida/php/PaseoMontejo.php) (Yucatán).
- mid-2 — [Uxmal](https://lugares.inah.gob.mx/es/node/5797) (Yucatán).
- mxl-1 — [La Chinesca](https://www.bajacalifornia.travel/es/editorial/que-hacer-con-800-en-mexicali) (Baja California).
- mxl-2 — [Museo Sol del Niño](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=886) (Baja California).
- mtt-1 — [Malecón de Coatzacoalcos](https://www.coatzacoalcos.gob.mx/prensa/impulsa-pedro-miguel-rosaldo-recuperacion-urbana-y-transformacion-en-coatzacoalcos/) (Veracruz).
- mtt-2 — [Museo de Sitio de San Lorenzo Tenochtitlan](https://lugares.inah.gob.mx/es/node/4513) (Veracruz).
- lov-1 — [Museo Coahuila y Texas](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=470) (Coahuila).
- lov-2 — [Cuatro Ciénegas](https://www.sectur.gob.mx/gobmx/pueblos-magicos/cuatro-cienegas-coahuila/) (Coahuila).
- mty-1 — [Parque Fundidora](https://beta.nl.gob.mx/es/fundidora) (Nuevo León).
- mty-2 — [Paseo Santa Lucía](https://www.nuevoleon.travel/paseo-santa-lucia/) (Nuevo León).
- mlm-1 — [Centro Histórico de Morelia](https://lugares.inah.gob.mx/es/node/6133) (Michoacán).
- mlm-2 — [Pátzcuaro](https://lugares.inah.gob.mx/es/node/4803) (Michoacán).
- cvj-1 — [Palacio de Cortés](https://lugares.inah.gob.mx/es/node/4999) (Morelos).
- cvj-2 — [Zona arqueológica de Xochicalco](https://lugares.inah.gob.mx/es/node/5830) (Morelos).
- nog-1 — [Museo de Arte de Nogales](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=1817) (Sonora).
- nog-2 — [Magdalena de Kino](https://sistemas.sectur.gob.mx/dgots/---14-guias-turismo/magdalena-de-kino-sonora.pdf#page=22) (Sonora).
- nld-1 — [Centro Cultural de Nuevo Laredo](https://sic.cultura.gob.mx/ficha.php?disciplina=&table=museo&table_id=1225) (Tamaulipas).
- nld-2 — [Parque Viveros](https://tamaulipas.gob.mx/2025/08/mantiene-guardia-estatal-de-genero-proximidad-en-espacios-publicos-de-la-frontera/) (Tamaulipas).
- oax-1 — [Monte Albán](https://lugares.inah.gob.mx/es/node/4351) (Oaxaca).
- oax-2 — [Centro Histórico de Oaxaca](https://lugares.inah.gob.mx/es/node/6128) (Oaxaca).
- pqm-1 — [Zona arqueológica de Palenque](https://lugares.inah.gob.mx/es/node/4853) (Chiapas).
- pqm-2 — [Cascadas de Misol-Ha](https://proteccioncivil.chiapas.gob.mx/storage/programas/b7cd2dc0-d247-11ed-b5cc-bbdba2c30e78.pdf#page=10) (Chiapas).
- pds-1 — [Plaza de las Culturas](https://piedrasnegras.gob.mx/noticias/6aea1aa6f8ae8a5c5dfce8d9) (Coahuila).
- pds-2 — [Paseo del Río](https://piedrasnegras.gob.mx/noticias/69d6add426046708d570b286) (Coahuila).
- pcm-1 — [Quinta Avenida](https://playadelcarmen.gob.mx/gobierno-de-playa-del-carmen-asume-a-traves-de-la-policia-municipal-el-mando-del-operativo-blindaje-en-la-quinta-avenida) (Quintana Roo).
- pcm-2 — [Zona arqueológica de Xamanhá](https://lugares.inah.gob.mx/es/node/4354) (Quintana Roo).
- paz-1 — [El Tajín](https://lugares.inah.gob.mx/es/node/4343) (Veracruz).
- paz-2 — [Papantla](https://www.sectur.gob.mx/pueblos-magicos/papantla-veracruz/) (Veracruz).
- pbc-1 — [Zona arqueológica de Cholula](https://lugares.inah.gob.mx/es/node/4336) (Puebla).
- pbc-2 — [Centro Histórico de Puebla](https://lugares.inah.gob.mx/es/node/6129) (Puebla).
- pxm-1 — [Playa Carrizalillo](https://www.oaxaca.gob.mx/sectur/wp-content/uploads/sites/65/2024/08/Puerto_Escondido.pdf#page=4) (Oaxaca).
- pxm-2 — [Playa Zicatela](https://www.oaxaca.gob.mx/sectur/wp-content/uploads/sites/65/2024/08/Puerto_Escondido.pdf#page=4) (Oaxaca).
- ppe-1 — [Reserva de la Biosfera El Pinacate](https://conanp.gob.mx/conanp/dominios/pinacate1/el_pinacate.php) (Sonora).
- ppe-2 — [Playa Bonita](https://www.gob.mx/cms/uploads/attachment/file/836049/OCNO_01072023.pdf#page=1) (Sonora).
- pvr-1 — [Malecón de Puerto Vallarta](https://visitapuertovallarta.com.mx/cosas-que-hacer/playas/el-malecon) (Jalisco).
- pvr-2 — [Playa Los Muertos](https://visitapuertovallarta.com.mx/cosas-que-hacer/playas/playa-los-muertos) (Jalisco).
- qro-1 — [Centro Histórico de Querétaro](https://whc.unesco.org/es/list/792/) (Querétaro).
- qro-2 — [Peña de Bernal](https://www.sectur.gob.mx/gobmx/pueblos-magicos/bernal-queretaro/) (Querétaro).
- rex-1 — [Museo Histórico de Reynosa](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=305) (Tamaulipas).
- rex-2 — [Parque Cultural Reynosa](https://sic.cultura.gob.mx/ficha.php?estado_id=28&table=centro_cultural&table_id=2657) (Tamaulipas).
- slw-1 — [Museo del Desierto](https://sic.cultura.gob.mx/ficha.php?estado_id=0&table=museo&table_id=896) (Coahuila).
- slw-2 — [Centro Histórico de Saltillo](https://saltillo.gob.mx/wp-content/uploads/2025/03/Mapa-Saltillo-Turismo.pdf#page=2) (Coahuila).
- sfh-1 — [Malecón de San Felipe](https://www.bajacalifornia.travel/es/editorial/san-felipe-bajo-el-sol-de-verano) (Baja California).
- sfh-2 — [Valle de los Gigantes](https://www.bajacalifornia.travel/es/actividades/valle-de-los-gigantes) (Baja California).
- sjd-1 — [El Arco de Cabo San Lucas](https://www.visitaloscabos.travel/blog-spanish/post/conozca-el-arco/) (Baja California Sur).
- sjd-2 — [Playa Palmilla](https://turismo.loscabos.gob.mx/playas-es/) (Baja California Sur).
- slp-1 — [Centro Histórico de San Luis Potosí](https://lugares.inah.gob.mx/es/node/4650) (San Luis Potosí).
- slp-2 — [Museo Leonora Carrington](https://sic.cultura.gob.mx/ficha.php?disciplina=&table=museo&table_id=1799) (San Luis Potosí).
- tam-1 — [Centro Histórico de Tampico](https://tampico.gob.mx/ruta-centro-historico/) (Tamaulipas).
- tam-2 — [Playa Miramar](https://tamaulipas.gob.mx/2026/07/inicia-operativo-verano-seguro-2026-en-playa-miramar/) (Tamaulipas).
- tsl-1 — [Zona arqueológica de Tamtoc](https://lugares.inah.gob.mx/en/node/4460) (San Luis Potosí).
- tsl-2 — [Cascadas de Tamasopo](https://cefimslp.gob.mx/documentos/PMD/2010_2012/Tamasopo.pdf#page=24) (San Luis Potosí).
- tap-1 — [Zona arqueológica de Izapa](https://lugares.inah.gob.mx/en/node/4345) (Chiapas).
- tap-2 — [Ruta del Café del Soconusco](https://turismochiapas.gob.mx/storage/uploads/sectur/descargables/material/RUTA_DEL_CAFE_ENG.pdf#page=1) (Chiapas).
- tcn-1 — [Jardín Botánico Helia Bravo Hollis](https://www.gob.mx/semarnat/articulos/jardin-botanico-helia-bravo-hollis?idiom=es) (Puebla).
- tcn-2 — [Zona arqueológica de Tehuacán el Viejo](https://lugares.inah.gob.mx/en/node/4539) (Puebla).
- tpq-1 — [Museo Regional de Nayarit](https://lugares.inah.gob.mx/es/node/4250) (Nayarit).
- tpq-2 — [Laguna de Santa María del Oro](https://sds.nayarit.gob.mx/index.php/ahora-fue-el-turno-de-auditar-la-laguna-de-santa-maria-del-oro/) (Nayarit).
- tij-1 — [Centro Cultural Tijuana](https://trienal.cecut.gob.mx/sede/) (Baja California).
- tij-2 — [Avenida Revolución](https://apps.tijuana.gob.mx/webpanel/comunicado/comunicadoCompleto.aspx?iIdComunicado=+36919) (Baja California).
- tlc-1 — [Cosmovitral](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=51) (Estado de México).
- tlc-2 — [Metepec](https://www.sectur.gob.mx/pueblos-magicos/metepec-mexico/) (Estado de México).
- trc-1 — [Cristo de las Noas](https://www.torreon.gob.mx/turismo/cristodelasnoas.html) (Coahuila).
- trc-2 — [Museo Arocena](https://sic.cultura.gob.mx/ficha.php?table=museo&table_id=189) (Coahuila).
- tqo-1 — [Zona arqueológica de Tulum](https://www.inah.gob.mx/zonas/99-zona-arqueologica-de-tulum) (Quintana Roo).
- tqo-2 — [Gran Cenote](https://www.gob.mx/sectur/articulos/tulum-quintana-roo?idiom=es) (Quintana Roo).
- upn-1 — [Parque Nacional Barranca del Cupatitzio](https://simec.conanp.gob.mx/informacion/ficha/3?reg=11) (Michoacán).
- upn-2 — [Angahuan](https://sectur.michoacan.gob.mx/angahuan-el-destino-religioso-gastronomico-y-natural-de-esta-semana-santa/) (Michoacán).
- ver-1 — [San Juan de Ulúa](https://lugares.inah.gob.mx/es/node/4290) (Veracruz).
- ver-2 — [Aquarium del Puerto de Veracruz](https://www.veracruz.gob.mx/2026/10/24/estrena-el-aquarium-experiencias-de-dia-de-muertos-y-la-renovada-senda-de-los-tuxtlas/) (Veracruz).
- vsa-1 — [Parque Museo La Venta](https://visite.tabasco.gob.mx/explora-tabasco/atractivos/parque-museo-la-venta/) (Tabasco).
- vsa-2 — [Zona arqueológica de Comalcalco](https://lugares.inah.gob.mx/es/node/4390) (Tabasco).
- zcl-1 — [Centro Histórico de Zacatecas](https://lugares.inah.gob.mx/es/node/6136) (Zacatecas).
- zcl-2 — [Mina El Edén](https://www.zacatecas.gob.mx/capacita-gobierno-de-zacatecas-a-personal-de-mina-el-eden-en-hospitalidad-y-atencion-al-turista/) (Zacatecas).
- zmm-1 — [Santuario Guadalupano](https://sectur.michoacan.gob.mx/zamora-451-anos-de-identidad-experiencias-y-gastronomia/) (Michoacán).
- zmm-2 — [Lago de Camécuaro](https://simec.conanp.gob.mx/informacion/ficha/36/pdf?reg=6) (Michoacán).
