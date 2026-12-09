# Diseño de Base de Datos y Bocetos de Pantallas

## Diagrama Entidad-Relación (SQLite3)

```text
+------------------+       +--------------------+       +-------------------+
|    usuarios      |       |     productos      |       |  detalle_ventas   |
+------------------+       +--------------------+       +-------------------+
| PK id            |       | PK id              |◄──┐   | PK id             |
|    username      |       |    nombre          |   │   | FK venta_id       |───┐
|    password_hash |       |    precio          |   └───| FK producto_id    |   │
+------------------+       |    stock           |       |    cantidad       |   │
                           |    stock_minimo    |       |    subtotal       |   │
                           |    activo          |       +-------------------+   │
                           +--------------------+                               │
                                                                                ▼
+------------------+       +--------------------+       +-------------------+
| clientes_fiado   |       | movimientos_fiado  |       |      ventas       |
+------------------+       +--------------------+       +-------------------+
| PK id            |◄──────| FK cliente_id      |       | PK id             |
|    nombre        |       | PK id              |       |    fecha          |
|    telefono      |       |    tipo (cargo/    |       |    total          |
+------------------+       |          abono)    |       +-------------------+
                           |    monto           |
                           |    descripcion     |
                           |    fecha           |
                           +--------------------+
```

## Bocetos de Pantallas (Wireframes Mobile-First)

```text
[1. LOGIN]                    [2. RESUMEN DEL DÍA]            [3. VENTAS / FIADO]
+-----------------------+     +-----------------------+       +-----------------------+
|  TIENDITA DOÑA LUPE   |     | [Inicio][Prod][Venta] |       | Seleccionar Producto  |
|                       |     | [Fiado]  [Aa+][Oscuro]|       | Cantidad: [ 2 ] [+]   |
| Usuario: [donalupe  ] |     +-----------------------+       |-----------------------|
| Clave:   [********  ] |     | Hoy: $1,250 | 18 vtas |       | Carrito:              |
|                       |     | [Exportar CSV] [PDF]  |       | - Leche x2 .... $56   |
| [   Entrar al Sistema]|     |-----------------------|       | - Huevo x1 .... $48   |
+-----------------------+     | ALERTA BAJO STOCK (2) |       | TOTAL: $104           |
                              | ! Aceite (quedan 2)   |       | [ Cobrar Venta ]      |
                              +-----------------------+       +-----------------------+
```
