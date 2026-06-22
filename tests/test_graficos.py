import os

import pytest

from analisis.datos import cargar
from analisis.estadistica import margen_por_nivel_descuento
from analisis.graficos import (
    grafico_descuento_ganancia,
    grafico_kpis,
    grafico_tendencia,
    grafico_top_subcategorias,
    grafico_ventas_por_region,
)
from analisis.kpis import kpis_globales, por_dimension, serie_mensual


@pytest.fixture(scope="module")
def df():
    return cargar()


def test_grafico_kpis_crea_png(df, tmp_path):
    """grafico_kpis debe crear un PNG en la ruta indicada."""
    kpis = kpis_globales(df)
    ruta = str(tmp_path / "kpis.png")
    grafico_kpis(kpis, ruta)
    assert os.path.isfile(ruta), "El PNG de KPIs no fue creado"
    assert os.path.getsize(ruta) > 1_000, "El PNG de KPIs parece vacio"


def test_grafico_descuento_ganancia_crea_png(df, tmp_path):
    """grafico_descuento_ganancia debe crear un PNG con los dos paneles."""
    margen_niveles = margen_por_nivel_descuento(df)
    ruta = str(tmp_path / "descuento_ganancia.png")
    grafico_descuento_ganancia(df, margen_niveles, ruta)
    assert os.path.isfile(ruta), "El PNG de descuento-ganancia no fue creado"
    assert os.path.getsize(ruta) > 1_000, "El PNG de descuento-ganancia parece vacio"


def test_grafico_tendencia_crea_png(df, tmp_path):
    """grafico_tendencia debe crear un PNG con la serie mensual."""
    ventas = serie_mensual(df, "ventas")
    ganancia = serie_mensual(df, "ganancia")
    ruta = str(tmp_path / "tendencia.png")
    grafico_tendencia(ventas, ganancia, ruta)
    assert os.path.isfile(ruta), "El PNG de tendencia no fue creado"
    assert os.path.getsize(ruta) > 1_000, "El PNG de tendencia parece vacio"


def test_grafico_top_subcategorias_crea_png(df, tmp_path):
    """grafico_top_subcategorias debe crear un PNG con barras horizontales."""
    por_sub = por_dimension(df, "subcategoria")
    ruta = str(tmp_path / "subcategorias.png")
    grafico_top_subcategorias(por_sub, ruta)
    assert os.path.isfile(ruta), "El PNG de subcategorias no fue creado"
    assert os.path.getsize(ruta) > 1_000, "El PNG de subcategorias parece vacio"


def test_grafico_ventas_por_region_crea_png(df, tmp_path):
    """grafico_ventas_por_region debe crear un PNG con barras por region."""
    por_region = por_dimension(df, "region")
    ruta = str(tmp_path / "region.png")
    grafico_ventas_por_region(por_region, ruta)
    assert os.path.isfile(ruta), "El PNG de region no fue creado"
    assert os.path.getsize(ruta) > 1_000, "El PNG de region parece vacio"
