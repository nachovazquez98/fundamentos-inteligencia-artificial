# Módulo 5 · Analítica de datos

El curso cierra con el ciclo completo de un proyecto de datos: adquisición y almacenamiento, análisis exploratorio, estadística inferencial, modelado y comunicación de resultados con tableros y artículos técnicos.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- llevar un conjunto de datos desde su adquisición hasta un producto de comunicación, y justificar estadísticamente sus conclusiones.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Regresión lineal simple](01_regresion_lineal_simple.ipynb) | Ajuste e interpretación con scikit-learn |

### Reportes

| # | Reporte | Contenido |
|:---:|---|---|
| 01 | [Análisis de artículos](reportes/01_analisis_de_articulos.pdf) | Revisión crítica de artículos de investigación |
| 02 | [Actividad 2](reportes/02_actividad_2.pdf) | Identidad académica y registro ORCID |
| 03 | [Computación cuántica y clásica](reportes/03_computacion_cuantica_y_clasica.pdf) | Comparación de paradigmas de cómputo |
| 04 | [MySQL en una máquina virtual](reportes/04_mysql_en_maquina_virtual.pdf) | Instalación y administración remota |
| 05 | [Agrupamiento y clasificación](reportes/05_agrupamiento_y_clasificacion.pdf) | Técnicas de aprendizaje automático |
| 06 | [Diagnosis de redes móviles](reportes/06_diagnosis_de_redes_moviles.pdf) | Análisis de un sistema de diagnosis |
| 07 | [Estadística inferencial](reportes/07_estadistica_inferencial.pdf) | Técnicas de estadística inferencial |
| 08 | [Regresión lineal en R](reportes/08_regresion_lineal_en_r.pdf) | Ajuste y diagnóstico con R Markdown |
| 09 | [Regresión lineal múltiple](reportes/09_regresion_lineal_multiple.pdf) | Modelo con varias variables explicativas |
| 10 | [Carga de datos desde bases de datos](reportes/10_carga_de_datos_desde_bases_de_datos.pdf) | SQLite, PostgreSQL, SQL Server y Redis desde Python |
| 11 | [Curso básico de Tableau Desktop](reportes/11_actividad_20.pdf) | Fundamentos de visualización con Tableau |
| 12 | [Artículo: tablero de criminalidad en la ZMG](reportes/12_articulo_dashboard_criminalidad_zmg.pdf) | Proyecto final en formato de artículo IEEE |
| 13 | [Reporte: tablero de criminalidad en la ZMG](reportes/13_reporte_dashboard_criminalidad_zmg.pdf) | Documentación técnica del proyecto final |

El código del proyecto final, un tablero de incidencia delictiva en la Zona Metropolitana de Guadalajara, está en el repositorio [crime_rate_zmg](https://github.com/nachovazquez98/crime_rate_zmg).

## Conceptos clave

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
pip install -r modulos/14_analitica_de_datos/requirements.txt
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

## Referencias

- Wickham, H., Çetinkaya-Rundel, M., & Grolemund, G. (2023). *R for Data Science* (2.ª ed.). O'Reilly. https://r4ds.hadley.nz/
- McKinney, W. (2022). *Python for Data Analysis* (3.ª ed.). O'Reilly.
- Montgomery, D. C., Peck, E. A., & Vining, G. G. (2021). *Introduction to Linear Regression Analysis* (6.ª ed.). Wiley.

---

[← Módulo 3](../13_algoritmos_evolutivos/README.md) · [Índice del curso](../../README.md) · [Proyecto integrador →](../../proyectos/copiloto_juridico_rag/README.md)
