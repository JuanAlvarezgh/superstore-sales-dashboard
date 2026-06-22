import os

from analisis.datos import cargar
from analisis.estadistica import correlacion_descuento_ganancia, margen_por_nivel_descuento
from analisis.graficos import (
    grafico_descuento_ganancia,
    grafico_kpis,
    grafico_tendencia,
    grafico_top_subcategorias,
    grafico_ventas_por_region,
)
from analisis.kpis import kpis_globales, por_dimension, serie_mensual


def main():
    # 1. Carga de datos
    df = cargar()

    # 2. Calculos
    kpis = kpis_globales(df)
    por_categoria = por_dimension(df, "categoria")
    por_region = por_dimension(df, "region")
    por_segmento = por_dimension(df, "segmento")
    por_subcategoria = por_dimension(df, "subcategoria")
    ventas_mensuales = serie_mensual(df, "ventas")
    ganancia_mensual = serie_mensual(df, "ganancia")
    cor = correlacion_descuento_ganancia(df)
    margen_niveles = margen_por_nivel_descuento(df)

    # 3. Generacion de graficos
    directorio_img = os.path.join("docs", "img")
    os.makedirs(directorio_img, exist_ok=True)

    grafico_kpis(kpis, os.path.join(directorio_img, "kpis.png"))
    grafico_tendencia(ventas_mensuales, ganancia_mensual,
                      os.path.join(directorio_img, "tendencia_mensual.png"))
    grafico_top_subcategorias(por_subcategoria,
                              os.path.join(directorio_img, "top_subcategorias.png"))
    grafico_ventas_por_region(por_region,
                              os.path.join(directorio_img, "ventas_por_region.png"))
    grafico_descuento_ganancia(df, margen_niveles,
                               os.path.join(directorio_img, "descuento_ganancia.png"))

    # 4. Resumen en consola
    print("=" * 60)
    print("INFORME DE VENTAS — SUPERSTORE")
    print("=" * 60)

    print("\n--- INDICADORES CLAVE DE DESEMPENO ---")
    print(f"  Ventas totales  : ${kpis['ventas_totales']:>12,.2f}")
    print(f"  Ganancia total  : ${kpis['ganancia_total']:>12,.2f}")
    print(f"  Margen global   : {kpis['margen_global'] * 100:>11.2f}%")
    print(f"  Numero pedidos  : {kpis['num_pedidos']:>12,}")
    print(f"  Ticket medio    : ${kpis['ticket_medio']:>12,.2f}")

    print("\n--- TOP 3 CATEGORIAS POR VENTAS ---")
    for i, row in por_categoria.head(3).iterrows():
        print(f"  {i + 1}. {row['categoria']:<25} ${row['ventas']:>10,.2f}")

    print("\n--- VENTAS POR REGION ---")
    for _, row in por_region.iterrows():
        print(f"  {row['region']:<20} ${row['ventas']:>10,.2f}")

    print("\n--- VENTAS POR SEGMENTO ---")
    for _, row in por_segmento.iterrows():
        print(f"  {row['segmento']:<20} ${row['ventas']:>10,.2f}")

    print("\n--- CORRELACION DESCUENTO vs. GANANCIA ---")
    print(f"  Coeficiente de Pearson r = {cor['r']:.4f}")
    print(f"  p-valor                  = {cor['p_valor']:.2e}")
    if cor["r"] < -0.1 and cor["p_valor"] < 0.05:
        print("  Interpretacion: correlacion negativa estadisticamente significativa.")
        print("  A mayor descuento, menor ganancia.")

    print("\n--- MARGEN MEDIO POR NIVEL DE DESCUENTO ---")
    print(f"  {'Nivel':<18} {'Margen medio':>14} {'Ganancia total':>16} {'Pedidos':>8}")
    print(f"  {'-' * 60}")
    for _, row in margen_niveles.iterrows():
        signo = "  " if row["margen_medio"] >= 0 else "* "
        print(
            f"  {signo}{str(row['descuento']):<16} "
            f"{row['margen_medio'] * 100:>13.1f}% "
            f"${row['ganancia_total']:>14,.0f} "
            f"{row['pedidos']:>8,}"
        )
    print("  (* margen negativo)")

    print("\n--- RECOMENDACION ---")
    print("  Los descuentos superiores al 20% generan margenes negativos.")
    print("  Se recomienda revisar la politica de descuentos por encima")
    print("  del 20%, ya que cada venta con ese nivel destruye valor.")
    print("  Priorizar estrategias de precio y fidelizacion en lugar de")
    print("  descuentos agresivos, especialmente en las categorias con")
    print("  mayor concentracion de descuentos altos.")

    print("\n--- GRAFICOS GENERADOS ---")
    archivos = [
        "kpis.png",
        "tendencia_mensual.png",
        "top_subcategorias.png",
        "ventas_por_region.png",
        "descuento_ganancia.png",
    ]
    for archivo in archivos:
        ruta = os.path.join(directorio_img, archivo)
        existe = os.path.isfile(ruta)
        estado = "OK" if existe else "FALTA"
        print(f"  [{estado}] {ruta}")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
