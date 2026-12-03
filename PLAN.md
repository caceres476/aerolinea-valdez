# Plan de implementación — Aerolínea Valdez

Aplicación local académica, HTML/CSS/JavaScript nativo, sin compilación ni backend.

## Fases y criterios de aceptación
- [x] 1. Inspección y arquitectura: directorio vacío, separación de datos, estilos y lógica.
- [x] 2. Identidad original: SVG, paleta solicitada, componentes accesibles.
- [ ] 3. Investigación: catálogo oficial, códigos y disponibilidad trazables; documentar incertidumbres.
- [x] 4. Turismo: exactamente dos asociaciones por aeropuerto; validación automática.
- [ ] 5. Imágenes: recursos locales con procedencia y licencias; pendientes visibles.
- [x] 6. Inicio: carrusel, buscador, ofertas, destinos, beneficios, blog y noticias.
- [x] 7. Vuelos: generación determinista, horarios zonales, selección ida/regreso y filtros.
- [x] 8. Destinos: búsqueda, filtros, paginación y detalle.
- [x] 9. Reservación: pasajeros, servicios, asientos y total.
- [x] 10. Confirmación: código único, persistencia y boleto imprimible.
- [x] 11. Mis viajes: consulta, cancelación confirmada y borrado local.
- [x] 12. Páginas complementarias y contenido detallado.
- [x] 13–14. Responsive, teclado, foco, movimiento reducido y rendimiento.
- [x] 15. Pruebas reales y registro de resultados, sin declarar verificaciones no ejecutadas.
- [x] 16. README, fuentes, limitaciones y guía de exposición de cinco minutos.

## Estructura
Diez páginas HTML en la raíz; assets/css, assets/js, assets/data, assets/images y assets/icons; docs/FUENTES.md, docs/PRUEBAS.md y docs/DEMOSTRACION.md. Scripts de verificación opcionales fuera de la aplicación.

## Estado de la investigación y aceptación

- Fase 3: implementado y cotejado el universo de 80 registros contra el Excel oficial AFAC del 14 de marzo de 2025; cifra agregada corroborada en fuente 2026. La actualización nominal completa a diciembre de 2026 no está acreditada. Diecisiete con servicio documentado, trece sin regular según fuente y 50 pendientes de servicio; solo 14 reservables en demostración.
- Fase 4: 160 asociaciones estructurales correctas y 160 fichas con fuentes específicas cotejadas para existencia y ubicación. No se publican distancias no verificadas ni se garantizan accesos futuros.
- Fase 5: 156 fotografías locales; 144 de los 160 atractivos cubiertos, 16 pendientes expresos tras búsquedas. Se conservan atribuciones y licencias.
- Aplicación: diez páginas implementadas; ida, redondo, pasajeros, asientos, extras, total, código, boleto, persistencia, consulta y cancelación probados en navegador.
- Pruebas: 12 grupos automáticos, cotejo reproducible AFAC y 70 mediciones responsive. Boleto PDF obtenido y revisado visualmente en una página. Ver docs/PRUEBAS.md para alcance y pendientes.

Los criterios relativos a vigencia nominal íntegra de 2026, disponibilidad comercial vigente de las 80 instalaciones y cobertura fotográfica completa permanecen parcialmente satisfechos; no se marcan como completos por la mera existencia del código.
