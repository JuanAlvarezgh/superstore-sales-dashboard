import pandas as pd

COLUMNAS_ES = {
    "Order ID": "id_pedido", "Order Date": "fecha_pedido", "Ship Mode": "modo_envio",
    "Segment": "segmento", "Region": "region", "City": "ciudad", "State": "estado",
    "Category": "categoria", "Sub-Category": "subcategoria", "Product Name": "producto",
    "Sales": "ventas", "Quantity": "cantidad", "Discount": "descuento", "Profit": "ganancia",
}


def cargar(ruta="datos/superstore.csv") -> pd.DataFrame:
    df = pd.read_csv(ruta)
    # El CSV fuente incluye 806 filas extra de un dataset de personas/regiones.
    # Se filtran conservando solo filas donde Row ID sea un entero válido.
    mascara_valida = pd.to_numeric(df["Row ID"], errors="coerce").notna()
    df = df[mascara_valida].copy()
    df = df.rename(columns=COLUMNAS_ES)
    df["fecha_pedido"] = pd.to_datetime(df["fecha_pedido"], format="mixed", dayfirst=False)
    df["margen"] = df["ganancia"] / df["ventas"]
    return df
