# Módulo 6 · Aprendizaje de máquina

Con las herramientas, las matemáticas y la estadística listas, se aborda el aprendizaje a partir de datos. El módulo recorre el flujo completo de un proyecto: partición, preprocesamiento, comparación de modelos con validación cruzada, métricas y búsqueda de hiperparámetros, desde la regresión lineal hasta las máquinas de soporte vectorial.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- aplicar el flujo completo de aprendizaje supervisado y no supervisado, elegir métricas y evitar la fuga de información.
- plantear y resolver una SVM, elegir su núcleo e hiperparámetros con validación cruzada, y explicar las predicciones de un modelo.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Aprendizaje supervisado y no supervisado](01_aprendizaje_supervisado_y_no_supervisado.ipynb) | Clasificación, regresión, K-means y agrupamiento jerárquico |
| 02 | [Regresión lineal simple](02_regresion_lineal_simple.ipynb) | Ajuste e interpretación con scikit-learn |
| 03 | [Regresión múltiple y selección de variables](03_regresion_multiple_y_seleccion_de_variables.ipynb) | Selección de variables y explicación con SHAP |
| 04 | [Regresión y clasificadores con métricas de evaluación](04_clasificadores_y_metricas.ipynb) | Seguros de automóvil y diabetes |
| 05 | [Máquinas de soporte vectorial desde cero](05_svm_desde_cero.ipynb) | Problema dual con CVXOPT y núcleos |
| 06 | [SVM, PCA y explicabilidad con SHAP](06_svm_pca_y_shap.ipynb) | Diagnóstico de cáncer de mama |
| 07 | [Búsqueda de hiperparámetros con *pipelines*](07_busqueda_de_hiperparametros.ipynb) | Búsqueda en cuadrícula sobre la base *Zoo* |

`SVM.py` y `plotting.py` son módulos auxiliares del notebook de SVM desde cero; los datos están en `datos/`.

## Conceptos clave

### Tipos de aprendizaje

| Tipo | Datos disponibles | Objetivo | Ejemplo |
|---|---|---|---|
| Supervisado | Entradas con su respuesta correcta | Predecir la respuesta de casos nuevos | Supervivencia de pasajeros del Titanic |
| No supervisado | Solo entradas | Descubrir estructura (grupos, dimensiones) | Segmentación de clientes con K-means |
| Por refuerzo | Interacción con un ambiente y recompensas | Aprender una política de decisión | Agente en un laberinto (Módulo 8) |

### Flujo de trabajo

1. Definición del problema y de la variable objetivo.
2. Colección de datos y análisis exploratorio.
3. Preprocesamiento: imputación de faltantes, codificación de variables categóricas y escalamiento.
4. Partición en conjuntos de entrenamiento, validación y prueba.
5. Entrenamiento y selección de modelos.
6. Evaluación final sobre el conjunto de prueba, que no se usó en ninguna decisión previa.

### Generalización

El objetivo no es ajustar perfectamente los datos de entrenamiento, sino **generalizar** a datos nuevos. Un modelo demasiado simple no capta el patrón (*subajuste*); uno demasiado flexible memoriza el ruido (*sobreajuste*). La validación cruzada de *k* particiones estima el desempeño fuera de muestra y orienta la elección de hiperparámetros.

### Métricas

- **Clasificación**: exactitud, precisión, exhaustividad (*recall*), F1 y área bajo la curva ROC. Con clases desbalanceadas, la exactitud por sí sola es engañosa.
- **Regresión**: error cuadrático medio (MSE), su raíz (RMSE), error absoluto medio (MAE) y $R^2$.

### Máquinas de soporte vectorial

Una SVM busca el hiperplano que separa las clases con el **máximo margen**. Con margen suave, el problema primal es

$$\min_{\mathbf{w}, b, \boldsymbol\xi}\ \tfrac{1}{2}\lVert\mathbf{w}\rVert^2 + C\sum_i \xi_i \quad \text{s.a.}\quad y_i(\mathbf{w}^\top\mathbf{x}_i + b) \ge 1 - \xi_i,\ \ \xi_i \ge 0,$$

donde $C$ controla el equilibrio entre margen y errores. Su **problema dual** depende de los datos solo a través de productos punto $\mathbf{x}_i^\top\mathbf{x}_j$. Al sustituirlos por una función núcleo $K(\mathbf{x}_i, \mathbf{x}_j)$, polinomial o gaussiana, la SVM aprende fronteras no lineales sin calcular explícitamente la transformación (*kernel trick*). El dual es un problema de programación cuadrática, que en el notebook 05 se resuelve con CVXOPT. Solo los **vectores de soporte**, con multiplicador $\alpha_i > 0$, definen la frontera.

### Selección de modelos

- Un ***pipeline*** encadena preprocesamiento y modelo, de modo que la validación cruzada ajuste cada paso solo con los datos de entrenamiento de cada partición.
- La **búsqueda en cuadrícula** evalúa por validación cruzada todas las combinaciones de una rejilla de hiperparámetros; la búsqueda aleatoria es más eficiente cuando pocos hiperparámetros importan.
- **SHAP** (Lundberg y Lee, 2017) atribuye a cada variable su contribución a una predicción individual con base en los valores de Shapley de la teoría de juegos.

## Ejecución

```bash
pip install -r modulos/05_aprendizaje_de_maquina/requirements.txt
```

## Consideraciones metodológicas

- **Fuga de información** (*data leakage*): los imputadores y escaladores se ajustan solo con el conjunto de entrenamiento. Usar `sklearn.pipeline.Pipeline` lo garantiza.
- La partición debe ser estratificada cuando las clases están desbalanceadas.

## Autoevaluación

<details><summary>1. ¿Por qué se reserva un conjunto de prueba que no interviene en ninguna decisión?</summary>

Para obtener una estimación no sesgada del desempeño en datos nuevos. Si se usa para elegir modelos o hiperparámetros, el error medido resulta optimista.
</details>

<details><summary>2. ¿Cuándo es engañosa la exactitud?</summary>

Cuando las clases están desbalanceadas: predecir siempre la clase mayoritaria puede dar una exactitud alta sin detectar ningún caso de la minoritaria.
</details>

<details><summary>3. ¿Qué mide el coeficiente de silueta?</summary>

Qué tan cerca está cada punto de su propio grupo en comparación con el grupo vecino más próximo; varía de −1 a 1, y los valores altos indican grupos compactos y separados.
</details>

<details><summary>4. ¿Por qué un agrupamiento puede no coincidir con las clases reales?</summary>

Porque solo encuentra estructura geométrica. Si dos clases se superponen en el espacio de las variables, como *versicolor* y *virginica*, ningún algoritmo de agrupamiento las separará sin información adicional.
</details>

<details><summary>5. ¿Qué efecto tiene aumentar el hiperparámetro C de una SVM?</summary>

Penaliza más los errores de clasificación en entrenamiento: el margen se estrecha y el modelo se ajusta más a los datos, lo que aumenta el riesgo de sobreajuste. Un $C$ pequeño permite más errores a cambio de un margen más amplio y mayor regularización.
</details>

<details><summary>6. ¿Por qué el problema dual permite usar núcleos?</summary>

Porque en el dual los datos solo aparecen en productos punto $\mathbf{x}_i^\top\mathbf{x}_j$. Basta con reemplazarlos por $K(\mathbf{x}_i, \mathbf{x}_j) = \phi(\mathbf{x}_i)^\top\phi(\mathbf{x}_j)$ para trabajar implícitamente en un espacio de mayor dimensión, sin calcular $\phi$.
</details>

<details><summary>7. ¿Por qué el escalador debe ir dentro del pipeline durante la búsqueda de hiperparámetros?</summary>

Para que en cada partición de la validación cruzada se ajuste solo con los datos de entrenamiento. Si se escala antes con todo el conjunto, la información de los datos de validación se filtra al modelo y la estimación del desempeño resulta optimista.
</details>

<details><summary>8. ¿Qué responde un valor SHAP?</summary>

Cuánto contribuyó cada variable a desplazar una predicción individual respecto a la predicción promedio del modelo. Las contribuciones de todas las variables suman exactamente esa diferencia.
</details>

## Referencias

- James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). *An Introduction to Statistical Learning* (2.ª ed.). Springer. https://www.statlearning.com/
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2.ª ed.). Springer.
- Pedregosa, F., *et al.* (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
- Cortes, C., & Vapnik, V. (1995). Support-vector networks. *Machine Learning, 20*, 273–297.
- Schölkopf, B., & Smola, A. J. (2002). *Learning with Kernels*. MIT Press.
- Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. *NeurIPS, 30*.
- Bergstra, J., & Bengio, Y. (2012). Random search for hyper-parameter optimization. *Journal of Machine Learning Research, 13*, 281–305.

---

[← Módulo 5](../04_ia_clasica_busqueda_y_evolutivos/README.md) · [Índice del curso](../../README.md) · [Módulo 7 →](../06_redes_neuronales/README.md)
