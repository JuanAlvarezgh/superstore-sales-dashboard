import pandas as pd
from scipy.stats import pearsonr


def correlacion_descuento_ganancia(df) -> dict:
    r, p = pearsonr(df["descuento"], df["ganancia"])
    return {"r": float(r), "p_valor": float(p)}


def margen_por_nivel_descuento(df) -> pd.DataFrame:
    tramos = pd.cut(df["descuento"], bins=[-0.01, 0.0, 0.2, 0.4, 1.0],
                    labels=["Sin descuento", "0-20%", "20-40%", ">40%"])
    g = df.groupby(tramos, observed=True).agg(
        margen_medio=("margen", "mean"),
        ganancia_total=("ganancia", "sum"),
        pedidos=("id_pedido", "count"),
    ).reset_index()
    return g
