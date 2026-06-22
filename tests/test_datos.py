import pandas as pd
import pytest

from analisis.datos import COLUMNAS_ES, cargar


@pytest.fixture(scope="module")
def df():
    return cargar()


def test_columnas_en_espanol(df):
    """Las columnas renombradas al español deben estar presentes en el DataFrame."""
    columnas_esperadas = list(COLUMNAS_ES.values())
    for col in columnas_esperadas:
        assert col in df.columns, f"Columna '{col}' no encontrada"


def test_fecha_pedido_es_datetime(df):
    """La columna fecha_pedido debe ser de tipo datetime."""
    assert pd.api.types.is_datetime64_any_dtype(df["fecha_pedido"]), (
        "fecha_pedido no es datetime"
    )


def test_margen_es_ganancia_entre_ventas(df):
    """margen debe ser igual a ganancia / ventas (tolerancia numérica)."""
    calculado = df["ganancia"] / df["ventas"]
    diferencia = (df["margen"] - calculado).abs().max()
    assert diferencia < 1e-10, f"Diferencia máxima en margen: {diferencia}"


def test_sin_nulos_en_ventas_y_ganancia(df):
    """Las columnas ventas y ganancia no deben tener nulos."""
    assert df["ventas"].isna().sum() == 0, "Hay nulos en ventas"
    assert df["ganancia"].isna().sum() == 0, "Hay nulos en ganancia"
