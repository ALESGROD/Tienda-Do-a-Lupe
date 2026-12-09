# La Tiendita de Doña Lupe — Sistema Web de Punto de Venta e Inventario

Aplicación web responsiva desarrollada con **Python (Flask)**, **SQLite3** y **Tailwind CSS** para reemplazar la libreta física de una tienda de abarrotes: gestiona inventario, ventas con descuento automático, cuaderno de fiado con abonos, alertas de bajo stock y resumen diario exportable.

## Características Principales
- **Inicio de sesión único (rol dueña)** con contraseñas cifradas (`Werkzeug`).
- **Catálogo de productos (CRUD):** alta, edición, eliminación lógica y buscador instantáneo por nombre.
- **Ventas multi-producto:** carrito dinámico con validación de stock y descuento automático en base de datos.
- **Cuaderno de fiado:** registro de clientes, cargos de deuda, abonos parciales/totales y cálculo automático de saldo pendiente.
- **Alertas de bajo inventario:** notificación visual cuando un producto alcanza o baja de su stock mínimo.
- **Resumen del día y exportación:** total vendido, número de ventas, top 5 productos más vendidos, descarga en **CSV** e impresión/guardado en **PDF**.
- **Accesibilidad:** diseño *mobile-first*, **modo oscuro** y **letra grande (`Aa+`)**.

## Instalación y Ejecución
1. Descomprimir el proyecto y entrar a la carpeta:
   ```bash
   cd tiendita-dona-lupe
   ```
2. Crear y activar entorno virtual:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux / Mac:
   source .venv/bin/activate
   ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecutar el servidor:
   ```bash
   python app.py
   ```
5. Abrir en el navegador (PC o celular en la misma red Wi-Fi):
   - URL: `http://localhost:5000`
   - Usuario demo: `donalupe`
   - Contraseña demo: `lupe2026`

## Ejecutar Pruebas Automatizadas
```bash
python -m unittest test_app.py
```
