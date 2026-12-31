# Módulo I · Temas de Python

**Duración:** 10 horas

## Unidad de competencia

> Dominar los conceptos básicos de Python, manejar variables y tipos de datos, aplicar sentencias de control de flujo, implementar funciones y clases, utilizar la librería Numpy para el manejo de arrays y cálculos matemáticos, y emplear la librería Matplotlib para la visualización de datos.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Conceptos básicos
2. Variables y tipos de datos
3. Sentencias de control de flujo
4. Funciones
5. Clases
6. Librería NumPy
7. Librería Matplotlib

## Síntesis conceptual

Python es el lenguaje de referencia en inteligencia artificial por la madurez de sus bibliotecas científicas. Para el resto del Diplomado conviene dominar dos ideas.

**Programación vectorizada.** NumPy representa los datos como arreglos `ndarray` homogéneos y aplica las operaciones sobre todos sus elementos a la vez, con implementaciones compiladas. Una expresión como `a * 2 + b` sustituye a un ciclo explícito, es más eficiente y se acerca a la notación matemática. Todo el procesamiento posterior de imágenes, texto y redes neuronales descansa en esta representación.

**Datos tabulares.** pandas agrega sobre NumPy la estructura `DataFrame`: columnas con nombre y tipo, índices y operaciones de selección, filtrado, agregación y unión. Es la herramienta habitual para explorar y preparar datos antes de modelarlos.

## Prácticas resueltas

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Manipulación de datos con NumPy y pandas](01_numpy_y_pandas.ipynb) | Creación de matrices aleatorias, operaciones elementales, construcción y filtrado de un `DataFrame`, conversión entre estructuras |
| 02 | [Ejercicios de lógica de programación](02_logica_de_programacion.ipynb) | Condicionales, ciclos y funciones |

## Ejecución

```bash
pip install -r modulos/01_python/requirements.txt
```

## Consideraciones metodológicas

- Se prefieren las operaciones vectorizadas sobre los ciclos explícitos.
- En pandas, las asignaciones sobre subconjuntos deben hacerse con `.loc[filas, columnas]` para no modificar copias implícitas (`SettingWithCopyWarning`).
- Para que los resultados sean reproducibles, se fija la semilla del generador aleatorio (`np.random.default_rng(semilla)`).

## Referencias

- Harris, C. R., *et al.* (2020). Array programming with NumPy. *Nature, 585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2
- McKinney, W. (2022). *Python for Data Analysis* (3.ª ed.). O'Reilly. https://wesmckinney.com/book/
- Documentación oficial: [NumPy](https://numpy.org/doc/stable/user/absolute_beginners.html) · [pandas](https://pandas.pydata.org/docs/user_guide/10min.html) · [Matplotlib](https://matplotlib.org/stable/users/index.html)
