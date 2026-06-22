# superstore-sales-dashboard

Analisis de ventas, rentabilidad y politica de descuentos sobre el conjunto de datos
**Sample Superstore** de Tableau, con un paquete de dashboard de Power BI listo para usar y
analisis estadistico de soporte implementado en Python.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.11">
  <img src="https://img.shields.io/badge/pandas-2.x-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas">
  <img src="https://img.shields.io/badge/Power_BI-dashboard-F2C811?style=flat-square&logo=powerbi&logoColor=black" alt="Power BI">
  <img src="https://img.shields.io/badge/matplotlib-estadisticas-11557C?style=flat-square&logo=python&logoColor=white" alt="matplotlib">
  <img src="https://img.shields.io/badge/pytest-20_tests-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest">
  <img src="https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="CI">
</p>

---

## Resumen

El proyecto analiza cuatro anos de ventas de una cadena minorista estadounidense con presencia
en cuatro regiones. El objetivo principal es entender la distribucion de ventas por categoria,
region y segmento, y cuantificar el impacto de la politica de descuentos sobre la rentabilidad.

El repositorio incluye:

- Un **paquete Python** (`analisis/`) con modulos de KPIs, estadistica y visualizacion, probado
  con pytest (20 tests).
- Un **paquete de Power BI** (`powerbi/`) con el modelo de datos en esquema estrella, medidas DAX
  en espanol, especificacion del reporte (3 paginas) y glosario de metricas.
- Graficos listos para presentaciones en `docs/img/`.

---

## Datos

**Fuente:** Sample Superstore de Tableau, un conjunto de datos de referencia con aproximadamente
9.994 ordenes de venta entre 2019 y 2022.

El archivo `datos/superstore.csv` esta versionado en el repositorio. Para descargarlo de nuevo
o actualizarlo:

```bash
python descargar_datos.py
```

**Columnas principales:** `id_pedido`, `fecha_pedido`, `modo_envio`, `segmento`, `region`,
`ciudad`, `estado`, `categoria`, `subcategoria`, `producto`, `ventas`, `cantidad`, `descuento`,
`ganancia`, `margen`.

---

## El dashboard de Power BI

La carpeta `powerbi/` contiene todos los artefactos necesarios para construir el archivo `.pbix`:

| Archivo                    | Contenido                                                        |
|----------------------------|------------------------------------------------------------------|
| `modelo_datos.md`          | Esquema estrella: tabla de hechos y 4 dimensiones con relaciones |
| `medidas_dax.md`           | 9 medidas DAX con nombre en espanol, codigo y descripcion        |
| `especificacion_reporte.md`| Descripcion detallada de las 3 paginas del reporte               |
| `glosario_metricas.md`     | Definicion de negocio de cada KPI y medida                       |

### Paginas del reporte

1. **Resumen ejecutivo** — tarjetas de KPIs (Ventas, Ganancia, Margen %, Ticket Medio),
   tendencia mensual, ventas por region, segmentadores de ano y region.
2. **Analisis por producto** — top subcategorias por ventas, matriz categoria x region,
   treemap por categoria.
3. **Rentabilidad y descuentos** — dispersion descuento vs. ganancia, margen por nivel de
   descuento, KPI de ganancia perdida en descuentos altos (> 20 %).

---

## Resultados

### KPIs generales

| Metrica          | Valor           |
|------------------|-----------------|
| Ventas totales   | $2.297.200,86   |
| Ganancia total   | $286.397,02     |
| Margen global    | 12,47 %         |
| Pedidos          | 5.009           |
| Ticket medio     | $458,61         |

### Ventas por categoria

| Categoria       | Ventas        |
|-----------------|---------------|
| Technology      | $836.154      |
| Furniture       | $741.999      |
| Office Supplies | $719.047      |

### Ventas por region

| Region  | Ventas    |
|---------|-----------|
| West    | $725.458  |
| East    | $678.781  |
| Central | $501.240  |
| South   | $391.722  |

### Ventas por segmento

| Segmento     | Ventas       |
|--------------|--------------|
| Consumer     | $1.161.401   |
| Corporate    | $706.146     |
| Home Office  | $429.653     |

### Impacto de los descuentos

**Correlacion descuento-ganancia:** r = -0,2195, p = 2,70e-109 (estadisticamente significativa,
9.994 lineas de pedido).

| Nivel de descuento | Rango    | Margen promedio |
|--------------------|----------|-----------------|
| Sin descuento      | 0 %      | 34,0 %          |
| Descuento bajo     | 0 - 20 % | 17,4 %          |
| Descuento medio    | 20-40 %  | -16,7 %         |
| Descuento alto     | > 40 %   | -108,9 %        |

---

## Graficos

### KPIs principales

![KPIs](docs/img/kpis.png)

Panel de resumen con ventas totales, ganancia, margen y numero de pedidos. Technology lidera
en ventas absolutas, pero Furniture muestra margenes mas ajustados.

### Tendencia mensual de ventas

![Tendencia mensual](docs/img/tendencia_mensual.png)

Se observa estacionalidad clara en el cuarto trimestre de cada ano, con picos en noviembre y
diciembre consistentes con el periodo de compras festivas.

### Top subcategorias por ventas

![Top subcategorias](docs/img/top_subcategorias.png)

Phones, Chairs y Storage son las tres subcategorias con mayor volumen de ventas. Tables, a
pesar de aparecer en el ranking, presenta margen negativo por el impacto de los descuentos.

### Ventas por region

![Ventas por region](docs/img/ventas_por_region.png)

West y East concentran el 61 % de las ventas. South es la region con menor volumen y tambien
la que muestra mayor presion sobre el margen.

### Descuento vs. ganancia

![Descuento y ganancia](docs/img/descuento_ganancia.png)

La dispersion muestra claramente la relacion negativa entre descuento y ganancia. Los puntos
con descuento superior al 20 % se agrupan en la zona de ganancia negativa.

---

## Hallazgo clave y recomendacion

Los descuentos superiores al 20 % destruyen valor: el margen cae de 17,4 % (con descuentos
por debajo del 20 %) a -16,7 % (20-40 %) y a -108,9 % cuando el descuento supera el 40 %.

**Recomendacion:** revisar la politica de descuentos y establecer un techo del 20 % por linea
de pedido. Los descuentos por encima de ese umbral deben requerir aprobacion de un nivel
gerencial superior y justificacion documentada. El paquete de Power BI incluye la medida
`Ganancia con Descuento Alto` para monitorear este riesgo de forma continua.

---

## Como reproducirlo

```bash
# 1. Crear entorno virtual
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
.venv\Scripts\activate           # Windows

# 2. Instalar dependencias
pip install -r requirements-dev.txt
pip install -e .

# 3. Descargar datos (opcional, ya versionados)
python descargar_datos.py

# 4. Generar informe y graficos
python informe.py

# 5. Ejecutar suite de pruebas
pytest tests -v
```

---

## Estructura

```
superstore-sales-dashboard/
├── analisis/
│   ├── __init__.py
│   ├── datos.py          # carga y validacion del DataFrame
│   ├── kpis.py           # calculo de KPIs
│   ├── estadistica.py    # correlacion y margen por nivel de descuento
│   └── graficos.py       # generacion de los 5 graficos
├── datos/
│   └── superstore.csv    # datos versionados (9.994 filas)
├── docs/
│   └── img/              # graficos exportados como PNG
├── powerbi/
│   ├── modelo_datos.md
│   ├── medidas_dax.md
│   ├── especificacion_reporte.md
│   └── glosario_metricas.md
├── tests/                # 20 tests unitarios con pytest
├── .github/
│   └── workflows/
│       └── ci.yml        # ruff + pytest en ubuntu-latest
├── descargar_datos.py
├── informe.py
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── LICENSE
```

---

## Licencia

MIT — ver [LICENSE](LICENSE).

---

## Contacto

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/juanalvarezgh)
[![Gmail](https://img.shields.io/badge/Gmail-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:juanalvarezghcode@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/JuanAlvarezgh)
