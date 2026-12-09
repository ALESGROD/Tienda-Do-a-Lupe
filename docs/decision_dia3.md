# Nota de Decisión — Imprevisto del Día 3 (Gestión de Proveedores)

**Decisión del Equipo:** Postergar el módulo de proveedores y fechas de pago para la **Versión 2.0 (alcance diferido)**.

**Justificación:**
Al día 3 de un plan de desarrollo de 5 días, el equipo tiene comprometida la entrega y estabilización del núcleo operativo de la tienda (ventas con descuento automático de inventario, control de fiado con abonos, alertas de bajo stock y resumen diario). Incorporar la gestión de proveedores y cuentas por pagar implica diseñar al menos dos tablas adicionales (`proveedores` y `pagos_proveedores`), formularios de alta y liquidación, recordatorios de vencimiento y nuevas pruebas de integridad. Desarrollarlo de manera apresurada pondría en riesgo la estabilidad del punto de venta y el cumplimiento de las pruebas documentadas requeridas para el día 5. Por ello, se prioriza entregar un Producto Mínimo Viable (MVP) sólido, intuitivo y sin errores para Doña Lupe, dejando el módulo de proveedores documentado como primera mejora de la Versión 2.0.
