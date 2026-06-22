# Especificacion del reporte Power BI

El reporte se compone de **tres paginas** con objetivos distintos: vision ejecutiva, analisis de
producto y analisis de rentabilidad. Cada pagina incluye segmentadores para que el usuario pueda
filtrar de forma interactiva.

---

## Pagina 1 — Resumen ejecutivo

**Objetivo:** proporcionar una lectura rapida del negocio a nivel directivo.

### Visuales

| Visual                    | Tipo          | Configuracion principal                                      |
|---------------------------|---------------|--------------------------------------------------------------|
| Ventas Totales            | Tarjeta       | Medida: `Ventas Totales`                                     |
| Ganancia Total            | Tarjeta       | Medida: `Ganancia Total`                                     |
| Margen %                  | Tarjeta       | Medida: `Margen %`, formato porcentaje                       |
| Ticket Medio              | Tarjeta       | Medida: `Ticket Medio`                                       |
| Variacion Ventas %        | Tarjeta       | Medida: `Variacion Ventas %`, color condicional (rojo/verde) |
| Tendencia mensual         | Grafico de lineas | Eje X: `dim_calendario[mes_texto]`, Eje Y: `Ventas Totales`, serie: `dim_calendario[anio]` |
| Ventas por region         | Grafico de barras horizontales | Eje Y: `dim_geografia[region]`, Eje X: `Ventas Totales`, ordenado descendente |
| Numero de pedidos por mes | Grafico de columnas | Eje X: `dim_calendario[mes_texto]`, Eje Y: `Numero de Pedidos` |

### Segmentadores

- **Ano:** segmentador de lista, basado en `dim_calendario[anio]`.
- **Region:** segmentador de lista con seleccion multiple, basado en `dim_geografia[region]`.
- **Segmento de cliente:** segmentador de lista con seleccion multiple, basado en `dim_cliente[segmento]`.

### Interacciones recomendadas

El grafico de barras de regiones debe actuar como filtro cruzado sobre la tendencia mensual para
que el usuario pueda comparar la evolucion de cada region.

---

## Pagina 2 — Analisis por producto

**Objetivo:** identificar que categorias, subcategorias y productos impulsan las ventas.

### Visuales

| Visual                        | Tipo       | Configuracion principal                                                    |
|-------------------------------|------------|----------------------------------------------------------------------------|
| Top subcategorias por ventas  | Barras horizontales | Eje Y: `dim_producto[subcategoria]`, Eje X: `Ventas Totales`, top 10 |
| Matriz categoria x region     | Matriz     | Filas: `dim_producto[categoria]`, Columnas: `dim_geografia[region]`, Valores: `Ventas Totales` y `Margen %` |
| Treemap por categoria         | Treemap    | Grupo: `dim_producto[categoria]`, Subgrupo: `dim_producto[subcategoria]`, Tamano: `Ventas Totales` |
| Ganancia por subcategoria     | Barras horizontales | Eje Y: `dim_producto[subcategoria]`, Eje X: `Ganancia Total`, colores condicionales para valores negativos |

### Segmentadores

- **Categoria:** segmentador de lista, basado en `dim_producto[categoria]`.
- **Ano:** segmentador de lista, basado en `dim_calendario[anio]`.
- **Modo de envio:** segmentador de lista, basado en `dim_cliente[modo_envio]`.

### Notas de diseno

- En la matriz, aplicar formato condicional al `Margen %`: rojo cuando sea negativo, verde cuando
  supere el 20 %.
- El treemap permite detectar visualmente la concentracion de ventas en Technology, que representa
  aproximadamente el 36 % del total.

---

## Pagina 3 — Rentabilidad y descuentos

**Objetivo:** analizar el impacto de los descuentos en la ganancia e identificar la zona de
riesgo de la politica comercial.

### Visuales

| Visual                          | Tipo            | Configuracion principal                                                    |
|---------------------------------|-----------------|----------------------------------------------------------------------------|
| Dispersion descuento vs ganancia | Grafico de dispersion | Eje X: `Descuento Promedio`, Eje Y: `Ganancia Total`, leyenda: `dim_producto[categoria]` |
| Margen por nivel de descuento   | Barras verticales | Eje X: nivel de descuento (Sin descuento / 0-20 % / 20-40 % / >40 %), Eje Y: `Margen %`, colores condicionales |
| Ganancia con descuento alto     | Tarjeta KPI     | Medida: `Ganancia con Descuento Alto`, etiqueta "Ganancia en descuentos >20 %" |
| Descuento Promedio              | Tarjeta         | Medida: `Descuento Promedio`                                               |
| Ventas por nivel de descuento   | Barras apiladas | Permite ver que proporcion del volumen de ventas esta en cada banda        |

### Segmentadores

- **Categoria:** para comparar si el impacto de los descuentos varia por categoria.
- **Ano:** para detectar si la politica de descuentos ha empeorado con el tiempo.
- **Region:** para identificar regiones con mayor exposicion a descuentos altos.

### Notas de analisis

- La correlacion entre descuento y ganancia es **r = -0,2195** (p = 2,70e-109), estadisticamente
  significativa y negativa.
- Los pedidos con descuento superior al 20 % generan margen negativo. Esta informacion debe
  destacarse con anotaciones de texto o un visual de KPI con fondo rojo cuando el valor sea negativo.
- Considerar agregar una linea de referencia horizontal en el grafico de barras de margen para
  marcar el umbral del 0 %.
