# Glosario de metricas

Definiciones de negocio de cada KPI y medida utilizada en el dashboard.

| Metrica                  | Definicion de negocio                                                                                          | Unidad         | Formula resumida                                      |
|--------------------------|----------------------------------------------------------------------------------------------------------------|----------------|-------------------------------------------------------|
| Ventas Totales           | Importe bruto facturado antes de descontar costos. Incluye el efecto del descuento aplicado al precio de lista. | USD            | SUM(ventas)                                           |
| Ganancia Total           | Diferencia entre el ingreso neto y el costo de los productos vendidos. Puede ser negativa con descuentos altos. | USD            | SUM(ganancia)                                         |
| Margen %                 | Porcentaje de ganancia sobre las ventas. Mide la eficiencia con que las ventas se convierten en ganancia.      | Porcentaje     | Ganancia Total / Ventas Totales                       |
| Numero de Pedidos        | Cantidad de pedidos unicos procesados en el periodo. Un pedido puede contener multiples lineas de producto.     | Pedidos        | DISTINCTCOUNT(id_pedido)                              |
| Ticket Medio             | Importe promedio de ventas por pedido. Permite distinguir crecimiento por volumen versus por valor unitario.    | USD / pedido   | Ventas Totales / Numero de Pedidos                    |
| Descuento Promedio       | Porcentaje de descuento medio aplicado a las lineas de pedido. Alerta temprana de presion comercial excesiva.   | Porcentaje     | AVERAGE(descuento)                                    |
| Ventas Ano Anterior      | Ventas del mismo periodo calendar en el ejercicio previo. Base de comparacion para el calculo de variacion.     | USD            | Ventas Totales en SAMEPERIODLASTYEAR                  |
| Variacion Ventas %       | Crecimiento o caida porcentual de ventas respecto al mismo periodo del ano anterior.                            | Porcentaje     | (Ventas Totales - Ventas Ano Anterior) / Ventas Ano Anterior |
| Ganancia con Descuento Alto | Ganancia acumulada en lineas con descuento mayor al 20 %. Cuantifica el impacto negativo de los descuentos excesivos. | USD        | SUM(ganancia) donde descuento > 0,20                  |

---

## Niveles de descuento

Los niveles de descuento se utilizan para segmentar las lineas de pedido y comparar maquinas:

| Nivel             | Rango de descuento | Margen promedio observado |
|-------------------|--------------------|---------------------------|
| Sin descuento     | 0 %                | 34,0 %                    |
| Descuento bajo    | 0 % - 20 %         | 17,4 %                    |
| Descuento medio   | 20 % - 40 %        | -16,7 %                   |
| Descuento alto    | > 40 %             | -108,9 %                  |

> **Nota:** el margen negativo en los niveles de descuento medio y alto indica que la empresa
> pierde dinero en esas transacciones, ya que el descuento supera el margen bruto del producto.
> El umbral critico se ubica en torno al 20 % de descuento.

---

## Referencia de correlacion

| Estadistico | Valor        | Interpretacion                                                        |
|-------------|--------------|-----------------------------------------------------------------------|
| r de Pearson | -0,2195     | Correlacion negativa moderada entre descuento y ganancia              |
| p-valor      | 2,70e-109   | Estadisticamente significativa (no es un efecto aleatorio)            |
| n            | 9.994        | Numero de lineas de pedido analizadas                                 |
