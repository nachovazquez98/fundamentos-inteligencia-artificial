# Módulo 4 · Datos y estadística

Antes de modelar hay que conocer los datos. Este módulo cubre el análisis exploratorio (estructura, valores faltantes, distribuciones, relaciones y atípicos) y la estadística inferencial que permite pasar de una muestra a conclusiones sobre la población: intervalos de confianza, pruebas de hipótesis y regresión con diagnóstico de supuestos. Es la base estadística del aprendizaje de máquina del módulo 6.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- explorar un conjunto de datos y diagnosticar su calidad antes de modelarlo.
- elegir y aplicar la prueba estadística adecuada, e interpretar su resultado junto con el tamaño del efecto.
- llevar un conjunto de datos desde su adquisición hasta un producto de comunicación, y justificar estadísticamente sus conclusiones.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Análisis exploratorio de datos](01_analisis_exploratorio.ipynb) | Faltantes, descriptivos, distribuciones, correlación y atípicos |
| 02 | [Estadística inferencial](02_estadistica_inferencial.ipynb) | Intervalos, *bootstrap*, prueba *t*, ANOVA, chi-cuadrada y regresión |

### Reportes

| Reporte | Contenido |
|---|---|
| [Estadística inferencial](reportes/01_estadistica_inferencial.pdf) | Técnicas de estadística inferencial |
| [Agrupamiento y clasificación](reportes/02_agrupamiento_y_clasificacion.pdf) | Técnicas de aprendizaje automático |
| [Regresión lineal en R](reportes/03_regresion_lineal_en_r.pdf) | Ajuste y diagnóstico con R Markdown |
| [Regresión lineal múltiple](reportes/04_regresion_lineal_multiple.pdf) | Modelo con varias variables explicativas |
| [Artículo: tablero de criminalidad en la ZMG](reportes/05_articulo_tablero_criminalidad_zmg.pdf) | Proyecto de analítica en formato de artículo IEEE |
| [Reporte: tablero de criminalidad en la ZMG](reportes/06_reporte_tablero_criminalidad_zmg.pdf) | Documentación técnica del tablero |

El código del tablero de incidencia delictiva en la Zona Metropolitana de Guadalajara está en el repositorio [crime_rate_zmg](https://github.com/nachovazquez98/crime_rate_zmg).

## Conceptos clave

### Análisis exploratorio

El análisis exploratorio (Tukey, 1977) es la etapa en que se conoce un conjunto de datos antes de modelarlo:

- su **estructura**: tipos de variables y unidades;
- su **calidad**: valores faltantes, duplicados y errores;
- sus **distribuciones**, mediante histogramas y diagramas de caja;
- las **relaciones** entre variables, con correlaciones y diagramas de dispersión;
- sus **valores atípicos**.

Su propósito es formular preguntas e hipótesis, no confirmarlas. Las relaciones deben examinarse también dentro de cada grupo, porque la mezcla de poblaciones puede invertir una asociación (paradoja de Simpson).

### Significancia frente a magnitud

Un valor *p* pequeño indica que un efecto es poco compatible con la hipótesis nula, no que sea grande ni importante. Con muestras grandes, diferencias minúsculas resultan significativas. Por eso, toda prueba debe acompañarse de una medida del tamaño del efecto (diferencia de medias, *d* de Cohen o V de Cramér) y de su intervalo de confianza (Wasserstein y Lazar, 2016).

### El ciclo de un proyecto de datos

Un proyecto de analítica parte de una **pregunta** y no de una técnica:

1. Definir el problema y las preguntas de negocio o de investigación.
2. Adquirir los datos (archivos, API, bases de datos) y documentar su origen.
3. Limpiarlos e integrarlos.
4. Explorarlos con estadística descriptiva y visualizaciones.
5. Modelarlos e inferir con técnicas estadísticas o de aprendizaje automático.
6. Comunicar los resultados con tableros, reportes o artículos.

### Estadística descriptiva e inferencial

La **descriptiva** resume la muestra (medidas de tendencia central, dispersión y forma). La **inferencial** generaliza a la población con intervalos de confianza y pruebas de hipótesis. En regresión lineal, los coeficientes estimados por mínimos cuadrados se acompañan de sus errores estándar, sus pruebas de significancia y el coeficiente de determinación $R^2$. Además, se verifican los supuestos de linealidad, homocedasticidad, independencia y normalidad de los residuos.

### Comunicación

Un tablero interactivo permite que el usuario explore los datos por su cuenta (filtros por zona, delito o periodo). Un artículo técnico, en formato IEEE, documenta la metodología para que el análisis sea reproducible.

## Ejecución

```bash
pip install -r modulos/03_datos_y_estadistica/requirements.txt
```

## Autoevaluación

<details><summary>1. ¿Qué diferencia hay entre estadística descriptiva e inferencial?</summary>

La descriptiva resume los datos observados. La inferencial usa la muestra para sacar conclusiones sobre la población, cuantificando la incertidumbre con intervalos de confianza y pruebas de hipótesis.
</details>

<details><summary>2. ¿Por qué un R² alto no garantiza que un modelo de regresión sea adecuado?</summary>

Porque solo mide la proporción de varianza explicada en la muestra. El modelo puede violar los supuestos (residuos con patrón o heterocedásticos), estar sobreajustado o incluir variables sin relación causal. Siempre debe complementarse con el análisis de residuos y con una validación fuera de muestra.
</details>

<details><summary>3. ¿Cuándo conviene una base de datos relacional y cuándo una clave–valor como Redis?</summary>

Una relacional (PostgreSQL, SQL Server) conviene para datos estructurados con relaciones, integridad referencial y consultas complejas. Un almacén clave–valor en memoria, como Redis, conviene para accesos muy rápidos a datos simples, como cachés, sesiones o contadores.
</details>

<details><summary>4. ¿Qué debe documentarse para que un análisis sea reproducible?</summary>

El origen y la fecha de obtención de los datos, todas las transformaciones aplicadas, las versiones del software y los parámetros de los modelos, idealmente en código ejecutable y no solo en texto.
</details>

<details><summary>5. ¿Por qué la correlación global entre dos variables puede tener signo opuesto a la que existe dentro de cada grupo?</summary>

Porque la correlación global mezcla la variación entre grupos con la variación dentro de cada grupo. Si los grupos tienen medias distintas en ambas variables, la diferencia entre grupos puede dominar e invertir el signo (paradoja de Simpson). En los pingüinos, la correlación entre longitud y profundidad del pico es negativa en conjunto y positiva dentro de cada especie.
</details>

<details><summary>6. ¿Qué información aporta la d de Cohen que no aporta el valor p?</summary>

La magnitud de la diferencia en unidades de desviación estándar. El valor *p* depende del tamaño de muestra y solo indica la compatibilidad con la hipótesis nula; la *d* de Cohen permite juzgar si la diferencia es relevante en la práctica.
</details>

## Referencias

- Wickham, H., Çetinkaya-Rundel, M., & Grolemund, G. (2023). *R for Data Science* (2.ª ed.). O'Reilly. https://r4ds.hadley.nz/
- McKinney, W. (2022). *Python for Data Analysis* (3.ª ed.). O'Reilly.
- Montgomery, D. C., Peck, E. A., & Vining, G. G. (2021). *Introduction to Linear Regression Analysis* (6.ª ed.). Wiley.
- Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.
- Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *The Annals of Statistics, 7*(1), 1–26.
- Wasserstein, R. L., & Lazar, N. A. (2016). The ASA statement on p-values: Context, process, and purpose. *The American Statistician, 70*(2), 129–133.

---

[← Módulo 2](../02_matematicas_para_ia/README.md) · [Índice del curso](../../README.md) · [Módulo 5 →](../04_ia_clasica_busqueda_y_evolutivos/README.md)
