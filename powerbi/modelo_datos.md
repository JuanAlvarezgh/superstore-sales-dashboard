# Modelo de datos — Esquema estrella

## Descripcion general

El dashboard de Power BI utiliza un **esquema estrella** con una tabla de hechos central y cinco dimensiones
que permiten analizar las ventas desde distintos angulos: temporal, geografico, por producto y por cliente.

---

## Tabla de hechos: `ventas`

Grano: **una fila por linea de pedido** (cada producto incluido en un pedido).

| Campo        | Tipo     | Descripcion                              |
|--------------|----------|------------------------------------------|
| id_pedido    | Texto    | Clave foranea hacia `dim_cliente`        |
| fecha_pedido | Fecha    | Clave foranea hacia `dim_calendario`     |
| producto     | Texto    | Clave foranea hacia `dim_producto`       |
| ciudad       | Texto    | Clave foranea hacia `dim_geografia`      |
| segmento     | Texto    | Clave foranea hacia `dim_cliente`        |
| ventas       | Decimal  | Importe total de ventas de la linea      |
| cantidad     | Entero   | Unidades vendidas                        |
| descuento    | Decimal  | Descuento aplicado (0 a 1)               |
| ganancia     | Decimal  | Ganancia neta de la linea                |
| margen       | Decimal  | Margen calculado (ganancia / ventas)     |

---

## Dimensiones

### `dim_calendario`

Construida a partir de `fecha_pedido`. Se recomienda marcarla como **tabla de fechas** en Power BI
para habilitar la inteligencia de tiempo (funciones SAMEPERIODLASTYEAR, DATESYTD, etc.).

| Campo     | Tipo   | Descripcion                     |
|-----------|--------|---------------------------------|
| fecha     | Fecha  | Clave primaria (una fila = dia) |
| anio      | Entero | Ano del pedido                  |
| trimestre | Texto  | Ej.: "T1 2023"                  |
| mes       | Entero | Numero de mes (1-12)            |
| mes_texto | Texto  | Nombre del mes en espanol       |
| semana    | Entero | Numero de semana del ano        |

### `dim_producto`

| Campo        | Tipo  | Descripcion                    |
|--------------|-------|--------------------------------|
| producto     | Texto | Clave primaria (nombre)        |
| subcategoria | Texto | Subcategoria del producto      |
| categoria    | Texto | Categoria: Technology, Furniture, Office Supplies |

### `dim_geografia`

| Campo  | Tipo  | Descripcion              |
|--------|-------|--------------------------|
| ciudad | Texto | Clave primaria           |
| estado | Texto | Estado o provincia       |
| region | Texto | Region: West, East, Central, South |

### `dim_cliente`

| Campo       | Tipo  | Descripcion                                       |
|-------------|-------|---------------------------------------------------|
| id_pedido   | Texto | Clave primaria del pedido                         |
| segmento    | Texto | Consumer, Corporate, Home Office                  |
| modo_envio  | Texto | First Class, Second Class, Standard Class, Same Day |

---

## Relaciones

Todas las relaciones son de **uno a muchos** desde la dimension hacia la tabla de hechos:

| Dimension        | Campo dimension       | Campo ventas   | Cardinalidad |
|------------------|-----------------------|----------------|--------------|
| dim_calendario   | dim_calendario[fecha] | ventas[fecha_pedido] | 1 : * |
| dim_producto     | dim_producto[producto] | ventas[producto] | 1 : * |
| dim_geografia    | dim_geografia[ciudad] | ventas[ciudad] | 1 : * |
| dim_cliente      | dim_cliente[id_pedido] | ventas[id_pedido] | 1 : * |

---

## Recomendaciones de modelado

1. **Marcar `dim_calendario` como tabla de fechas** (ficha Herramientas de tabla en Power BI Desktop)
   para que las funciones DAX de inteligencia de tiempo funcionen correctamente.
2. Usar **tipo de dato Fecha** (sin hora) en `ventas[fecha_pedido]` y en `dim_calendario[fecha]`.
3. **Ocultar las claves foraneas** de la tabla de hechos en la vista de informe para no confundir
   a los usuarios finales.
4. Crear jerarquias de navegacion en las dimensiones:
   - `dim_calendario`: Ano > Trimestre > Mes
   - `dim_producto`: Categoria > Subcategoria > Producto
   - `dim_geografia`: Region > Estado > Ciudad
