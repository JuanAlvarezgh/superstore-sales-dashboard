# Medidas DAX

Todas las medidas se crean en la tabla `ventas`. Los nombres estan en espanol para que el informe
sea legible por cualquier miembro del equipo.

---

## Medidas base

### Ventas Totales

```dax
Ventas Totales = SUM(ventas[ventas])
```

Suma el importe de ventas de todas las lineas de pedido visibles en el contexto de filtro actual.

---

### Ganancia Total

```dax
Ganancia Total = SUM(ventas[ganancia])
```

Suma la ganancia neta de todas las lineas de pedido. Puede ser negativa cuando los descuentos
superan el costo del producto.

---

### Margen %

```dax
Margen % = DIVIDE([Ganancia Total], [Ventas Totales])
```

Ratio de rentabilidad. `DIVIDE` evita el error de division por cero cuando no hay ventas en el
contexto actual.

---

### Numero de Pedidos

```dax
Numero de Pedidos = DISTINCTCOUNT(ventas[id_pedido])
```

Cuenta pedidos unicos (no lineas). Permite comparar el volumen de transacciones independientemente
del numero de productos por pedido.

---

### Ticket Medio

```dax
Ticket Medio = DIVIDE([Ventas Totales], [Numero de Pedidos])
```

Importe promedio por pedido. Util para detectar si el crecimiento en ventas se debe a mas
pedidos o a pedidos de mayor valor.

---

### Descuento Promedio

```dax
Descuento Promedio = AVERAGE(ventas[descuento])
```

Porcentaje de descuento promedio aplicado. Permite monitorear si la politica comercial esta
derivando hacia descuentos excesivos.

---

## Medidas de inteligencia de tiempo

> Requieren que `dim_calendario` este marcada como tabla de fechas.

### Ventas Ano Anterior

```dax
Ventas Ano Anterior =
CALCULATE(
    [Ventas Totales],
    SAMEPERIODLASTYEAR(dim_calendario[fecha])
)
```

Ventas del mismo periodo del ano anterior. Permite comparaciones interanuales en graficos de
lineas y tarjetas de KPI.

---

### Variacion Ventas %

```dax
Variacion Ventas % =
DIVIDE(
    [Ventas Totales] - [Ventas Ano Anterior],
    [Ventas Ano Anterior]
)
```

Crecimiento porcentual respecto al ano anterior. Devuelve BLANK si no hay datos del ano anterior.

---

## Medidas de analisis de rentabilidad

### Ganancia con Descuento Alto

```dax
Ganancia con Descuento Alto =
CALCULATE(
    [Ganancia Total],
    ventas[descuento] > 0.2
)
```

Ganancia acumulada exclusivamente en lineas con descuento superior al 20 %. El analisis estadistico
muestra que este segmento genera margen negativo (-16,7 % entre 20-40 % de descuento y
-108,9 % por encima de 40 %), por lo que esta medida cuantifica el impacto economico directo
de la politica de descuentos agresivos.

---

## Formato recomendado

| Medida                | Formato sugerido      |
|-----------------------|-----------------------|
| Ventas Totales        | Moneda, 2 decimales   |
| Ganancia Total        | Moneda, 2 decimales   |
| Margen %              | Porcentaje, 1 decimal |
| Numero de Pedidos     | Entero, sin decimales |
| Ticket Medio          | Moneda, 2 decimales   |
| Descuento Promedio    | Porcentaje, 1 decimal |
| Ventas Ano Anterior   | Moneda, 2 decimales   |
| Variacion Ventas %    | Porcentaje, 1 decimal |
| Ganancia con Descuento Alto | Moneda, 2 decimales |
