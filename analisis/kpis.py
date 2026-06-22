import pandas as pd


def kpis_globales(df) -> dict:
    return {
        "ventas_totales": float(df["ventas"].sum()),
        "ganancia_total": float(df["ganancia"].sum()),
        "margen_global": float(df["ganancia"].sum() / df["ventas"].sum()),
        "num_pedidos": int(df["id_pedido"].nunique()),
        "ticket_medio": float(df["ventas"].sum() / df["id_pedido"].nunique()),
    }


def por_dimension(df, dim, metrica="ventas") -> pd.DataFrame:
    g = df.groupby(dim)[metrica].sum().sort_values(ascending=False).reset_index()
    return g


def serie_mensual(df, metrica="ventas") -> pd.Series:
    return df.set_index("fecha_pedido")[metrica].resample("MS").sum()
