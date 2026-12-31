# Módulo 1 · Fundamentos de Python

El curso empieza por las herramientas: Python, NumPy, pandas y Matplotlib son el lenguaje común de todos los módulos siguientes. Aquí se practica la lógica de programación, la manipulación vectorizada de datos y la organización del código en clases, con la misma interfaz que usan las bibliotecas de aprendizaje automático.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- manipular datos con NumPy y pandas, escribir funciones y clases, y comunicar resultados con Matplotlib.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Ejercicios de lógica de programación](01_logica_de_programacion.ipynb) | Condicionales, ciclos y funciones |
| 02 | [Manipulación de datos con NumPy y pandas](02_numpy_y_pandas.ipynb) | Arreglos, operaciones vectorizadas y tablas |
| 03 | [Programación orientada a objetos y visualización](03_clases_y_matplotlib.ipynb) | Clases, herencia y los tipos de gráfica más usados en IA |

## Conceptos clave

Python es el lenguaje de referencia en inteligencia artificial por la madurez de sus bibliotecas científicas. Para el resto del curso conviene dominar dos ideas.

**Programación vectorizada.** NumPy representa los datos como arreglos `ndarray` homogéneos y aplica las operaciones sobre todos sus elementos a la vez, con implementaciones compiladas. Una expresión como `a * 2 + b` sustituye a un ciclo explícito, es más eficiente y se acerca a la notación matemática. Todo el procesamiento posterior de imágenes, texto y redes neuronales descansa en esta representación.

**Datos tabulares.** pandas agrega sobre NumPy la estructura `DataFrame`: columnas con nombre y tipo, índices y operaciones de selección, filtrado, agregación y unión. Es la herramienta habitual para explorar y preparar datos antes de modelarlos.

## Ejecución

```bash
pip install -r modulos/01_fundamentos_de_python/requirements.txt
```

## Consideraciones metodológicas

- Se prefieren las operaciones vectorizadas sobre los ciclos explícitos.
- En pandas, las asignaciones sobre subconjuntos deben hacerse con `.loc[filas, columnas]` para no modificar copias implícitas (`SettingWithCopyWarning`).
- Para que los resultados sean reproducibles, se fija la semilla del generador aleatorio (`np.random.default_rng(semilla)`).

## Autoevaluación

<details><summary>1. ¿Por qué una operación vectorizada de NumPy es más rápida que un ciclo de Python?</summary>

Porque se ejecuta en código compilado sobre un bloque contiguo de memoria, sin la sobrecarga de interpretar cada iteración ni de manejar objetos de Python por elemento.
</details>

<details><summary>2. ¿Qué devuelve `fit` en la convención de scikit-learn y por qué?</summary>

Devuelve el propio objeto (`self`), lo que permite encadenar llamadas como `modelo.fit(X, y).predict(X_nuevo)`.
</details>

<details><summary>3. ¿Qué diferencia hay entre `df.loc` y `df.iloc`?</summary>

`loc` selecciona por etiquetas de índice y de columna; `iloc`, por posiciones enteras.
</details>

<details><summary>4. ¿Por qué conviene usar la interfaz orientada a objetos de Matplotlib (`fig, ax = plt.subplots()`)?</summary>

Porque hace explícito sobre qué ejes se dibuja cada elemento, lo que evita errores en figuras con varias gráficas y facilita reutilizar el código.
</details>

## Referencias

- Harris, C. R., *et al.* (2020). Array programming with NumPy. *Nature, 585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2
- McKinney, W. (2022). *Python for Data Analysis* (3.ª ed.). O'Reilly. https://wesmckinney.com/book/
- Documentación oficial: [NumPy](https://numpy.org/doc/stable/user/absolute_beginners.html) · [pandas](https://pandas.pydata.org/docs/user_guide/10min.html) · [Matplotlib](https://matplotlib.org/stable/users/index.html)

---

[← Inicio](../../README.md) · [Índice del curso](../../README.md) · [Módulo 2 →](../02_matematicas_para_ia/README.md)
