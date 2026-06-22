import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd

from analisis.estadistica import correlacion_descuento_ganancia


def _guardar(fig, ruta):
    fig.savefig(ruta, bbox_inches="tight", dpi=150)
    plt.close(fig)


def grafico_kpis(kpis: dict, ruta: str) -> None:
    """Figura tipo tarjetas con los 5 KPIs globales."""
    etiquetas = [
        "Ventas totales",
        "Ganancia total",
        "Margen global",
        "Numero de pedidos",
        "Ticket medio",
    ]
    valores = [
        f"${kpis['ventas_totales']:,.0f}",
        f"${kpis['ganancia_total']:,.0f}",
        f"{kpis['margen_global'] * 100:.1f}%",
        f"{kpis['num_pedidos']:,}",
        f"${kpis['ticket_medio']:,.2f}",
    ]

    fig, axes = plt.subplots(1, 5, figsize=(16, 3.5))
    fig.suptitle("Indicadores clave de desempeño", fontsize=14, fontweight="bold", y=1.02)

    colores = ["#2E86AB", "#27AE60", "#8E44AD", "#E67E22", "#E74C3C"]

    for ax, etiqueta, valor, color in zip(
        axes, etiquetas, valores, colores, strict=False
    ):
        ax.set_facecolor(color)
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.text(
            0.5, 0.60, valor, ha="center", va="center",
            transform=ax.transAxes, fontsize=15, fontweight="bold", color="white",
        )
        ax.text(
            0.5, 0.25, etiqueta, ha="center", va="center",
            transform=ax.transAxes, fontsize=9, color="white", wrap=True,
        )

    fig.patch.set_facecolor("#F5F6FA")
    _guardar(fig, ruta)


def grafico_tendencia(
    serie_ventas: pd.Series, serie_ganancia: pd.Series, ruta: str
) -> None:
    """Ventas y ganancia mensuales (dos lineas)."""
    fig, ax = plt.subplots(figsize=(12, 5))

    ax.plot(
        serie_ventas.index, serie_ventas.values,
        label="Ventas", color="#2E86AB", linewidth=2, marker="o", markersize=3,
    )
    ax.plot(
        serie_ganancia.index, serie_ganancia.values,
        label="Ganancia", color="#27AE60", linewidth=2, marker="s", markersize=3,
    )

    ax.set_title("Tendencia mensual de ventas y ganancia", fontsize=13, fontweight="bold")
    ax.set_xlabel("Mes")
    ax.set_ylabel("USD")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    fig.autofmt_xdate()

    _guardar(fig, ruta)


def grafico_top_subcategorias(df_sub: pd.DataFrame, ruta: str) -> None:
    """Barras horizontales del top 10 de subcategorias por ventas."""
    top10 = df_sub.head(10).copy()
    top10 = top10.sort_values("ventas", ascending=True)

    fig, ax = plt.subplots(figsize=(10, 6))
    colores = ["#2E86AB"] * len(top10)
    ax.barh(top10["subcategoria"], top10["ventas"], color=colores)

    ax.set_title("Top 10 subcategorias por ventas", fontsize=13, fontweight="bold")
    ax.set_xlabel("Ventas (USD)")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.grid(axis="x", alpha=0.3)

    for i, val in enumerate(top10["ventas"]):
        ax.text(
            val + top10["ventas"].max() * 0.01, i, f"${val:,.0f}",
            va="center", fontsize=8,
        )

    fig.tight_layout()
    _guardar(fig, ruta)


def grafico_ventas_por_region(df_region: pd.DataFrame, ruta: str) -> None:
    """Barras de ventas por region."""
    df_ord = df_region.sort_values("ventas", ascending=False)

    fig, ax = plt.subplots(figsize=(8, 5))
    colores = ["#2E86AB", "#27AE60", "#E67E22", "#E74C3C"]
    barras = ax.bar(df_ord["region"], df_ord["ventas"], color=colores[: len(df_ord)])

    ax.set_title("Ventas por region", fontsize=13, fontweight="bold")
    ax.set_xlabel("Region")
    ax.set_ylabel("Ventas (USD)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.grid(axis="y", alpha=0.3)

    for barra in barras:
        altura = barra.get_height()
        ax.text(
            barra.get_x() + barra.get_width() / 2, altura * 1.01,
            f"${altura:,.0f}", ha="center", va="bottom", fontsize=9,
        )

    fig.tight_layout()
    _guardar(fig, ruta)


def grafico_descuento_ganancia(
    df: pd.DataFrame, margen_niveles: pd.DataFrame, ruta: str
) -> None:
    """2 paneles: dispersion descuento vs ganancia + barras margen por nivel."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Impacto del descuento en la rentabilidad", fontsize=13, fontweight="bold")

    # Panel izquierdo: dispersion con linea de tendencia
    x = df["descuento"].values
    y = df["ganancia"].values
    ax1.scatter(x, y, alpha=0.25, s=12, color="#2E86AB")

    pendiente, intercepto = np.polyfit(x, y, 1)
    x_linea = np.linspace(x.min(), x.max(), 200)
    ax1.plot(x_linea, pendiente * x_linea + intercepto, color="#E74C3C", linewidth=2)

    cor = correlacion_descuento_ganancia(df)
    ax1.annotate(
        f"r = {cor['r']:.4f}",
        xy=(0.05, 0.90), xycoords="axes fraction",
        fontsize=10, color="#E74C3C",
        bbox={"boxstyle": "round,pad=0.3", "facecolor": "white", "alpha": 0.8},
    )
    ax1.set_xlabel("Descuento")
    ax1.set_ylabel("Ganancia (USD)")
    ax1.set_title("Descuento vs. ganancia")
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
    ax1.grid(alpha=0.3)

    # Panel derecho: barras de margen medio por nivel
    niveles = margen_niveles["descuento"].tolist()
    margenes = (margen_niveles["margen_medio"] * 100).tolist()
    colores_barra = ["#27AE60" if mg >= 0 else "#E74C3C" for mg in margenes]

    ax2.bar(niveles, margenes, color=colores_barra)
    ax2.axhline(0, color="black", linewidth=0.8, linestyle="--")
    ax2.set_xlabel("Nivel de descuento")
    ax2.set_ylabel("Margen medio (%)")
    ax2.set_title("Margen medio por nivel de descuento")
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    ax2.grid(axis="y", alpha=0.3)

    for i, margen in enumerate(margenes):
        ax2.text(
            i, margen + (2 if margen >= 0 else -8),
            f"{margen:.1f}%", ha="center", fontsize=9, fontweight="bold",
        )

    fig.tight_layout()
    _guardar(fig, ruta)
