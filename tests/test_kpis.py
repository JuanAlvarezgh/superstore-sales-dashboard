import pandas as pd
import pytest

from analisis.datos import cargar
from analisis.kpis import kpis_globales, por_dimension, serie_mensual


@pytest.fixture(scope="module")
def df():
    return cargar()


def test_kpis_globales_ventas_totales(df):
    """ventas_totales debe coincidir con la suma directa de la columna."""
    kpis = kpis_globales(df)
    assert abs(kpis["ventas_totales"] - df["ventas"].sum()) < 0.01


def test_kpis_globales_margen_coherente(df):
    """margen_global debe ser ganancia_total / ventas_totales."""
    kpis = kpis_globales(df)
    margen_esperado = kpis["ganancia_total"] / kpis["ventas_totales"]
    assert abs(kpis["margen_global"] - margen_esperado) < 1e-10


def test_por_dimension_categoria_ordenado_desc(df):
    """por_dimension por categoría debe devolver filas ordenadas de mayor a menor ventas."""
    resultado = por_dimension(df, "categoria")
    valores = resultado["ventas"].tolist()
    assert valores == sorted(valores, reverse=True), "No está ordenado descendentemente"


def test_por_dimension_categoria_suma_total(df):
    """La suma de ventas por categoría debe aproximarse a ventas_totales."""
    resultado = por_dimension(df, "categoria")
    kpis = kpis_globales(df)
    assert abs(resultado["ventas"].sum() - kpis["ventas_totales"]) < 0.01


def test_serie_mensual_indexada_por_mes(df):
    """serie_mensual debe devolver una Series con índice DatetimeIndex de frecuencia mensual."""
    serie = serie_mensual(df)
    assert isinstance(serie, pd.Series), "No es una pd.Series"
    assert isinstance(serie.index, pd.DatetimeIndex), "El índice no es DatetimeIndex"
    assert len(serie) > 0, "La serie está vacía"
