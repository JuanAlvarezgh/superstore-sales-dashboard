import pytest

from analisis.datos import cargar
from analisis.estadistica import correlacion_descuento_ganancia, margen_por_nivel_descuento


@pytest.fixture(scope="module")
def df():
    return cargar()


def test_correlacion_r_en_rango_valido(df):
    """El coeficiente r debe estar en [-1, 1]."""
    resultado = correlacion_descuento_ganancia(df)
    assert -1.0 <= resultado["r"] <= 1.0, f"r fuera de rango: {resultado['r']}"


def test_correlacion_r_negativa(df):
    """Se espera correlación negativa entre descuento y ganancia."""
    resultado = correlacion_descuento_ganancia(df)
    assert resultado["r"] < 0, f"Se esperaba r negativo, obtenido: {resultado['r']}"


def test_correlacion_p_valor_en_rango_valido(df):
    """El p_valor debe estar en [0, 1]."""
    resultado = correlacion_descuento_ganancia(df)
    assert 0.0 <= resultado["p_valor"] <= 1.0, f"p_valor fuera de rango: {resultado['p_valor']}"


def test_margen_por_nivel_descuento_cuatro_tramos(df):
    """margen_por_nivel_descuento debe devolver exactamente 4 filas (un tramo por nivel)."""
    tabla = margen_por_nivel_descuento(df)
    assert len(tabla) == 4, f"Se esperaban 4 tramos, obtenidos: {len(tabla)}"


def test_margen_decrece_con_descuento(df):
    """El margen medio debe decrecer al aumentar el nivel de descuento."""
    tabla = margen_por_nivel_descuento(df)
    margenes = tabla["margen_medio"].tolist()
    # Comprobamos que cada tramo tiene menor margen que el anterior
    for i in range(len(margenes) - 1):
        assert margenes[i] >= margenes[i + 1], (
            f"Margen no decrece: tramo {i}={margenes[i]:.4f} < tramo {i+1}={margenes[i+1]:.4f}"
        )


def test_tramos_altos_tienen_margen_negativo(df):
    """Los tramos de descuento >20% deben tener margen medio negativo."""
    tabla = margen_por_nivel_descuento(df)
    # tramos index 2 = "20-40%", 3 = ">40%"
    tramos_altos = tabla.iloc[2:]
    for _, fila in tramos_altos.iterrows():
        assert fila["margen_medio"] < 0, (
            f"Tramo '{fila['descuento']}' tiene margen positivo: {fila['margen_medio']:.4f}"
        )
