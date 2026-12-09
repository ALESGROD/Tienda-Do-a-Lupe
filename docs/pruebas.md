# Matriz de Pruebas Documentadas

| ID | Caso de Prueba | Datos de Entrada | Resultado Esperado | Estado |
| :--- | :--- | :--- | :--- | :--- |
| **CP-01** | Acceso no autorizado y login válido | `GET /` sin sesión; luego `donalupe` / `lupe2026` | Redirige a `/login` sin sesión; permite acceso con credenciales válidas | **Aprobado** |
| **CP-02** | Alta y edición de producto | Nombre: `Atún Agua`, Precio: `21.50`, Stock: `12` | Se guarda en SQLite y refleja actualización de precio a `23.00` | **Aprobado** |
| **CP-03** | Venta multi-producto con descuento automático | 4 unidades de `Leche Entera 1L` (stock inicial 15) | Registra venta por `$112.00` y actualiza stock a `11` | **Aprobado** |
| **CP-04** | Validación de sobreventa (stock insuficiente) | 999 unidades de `Aceite Vegetal 1L` | Cancela transacción y muestra alerta `"Stock insuficiente"` | **Aprobado** |
| **CP-05** | Registro de deuda (fiado) y abono parcial | Cliente `Don Carlos`: cargo `$150`, abono `$60` | Calcula y muestra saldo pendiente exacto de `$90.00` | **Aprobado** |
| **CP-06** | Resumen del día y descarga CSV | Consulta de `/` y `GET /exportar-csv` | Muestra ventas del día, top productos y descarga archivo `.csv` | **Aprobado** |
