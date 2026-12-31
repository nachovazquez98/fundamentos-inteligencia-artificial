# Módulo IV · Aprendizaje de máquina

**Duración:** 10 horas

## Unidad de competencia

> Comprender la importancia y las aplicaciones del Aprendizaje de Máquina, conocer los diferentes tipos de Aprendizaje de Máquina (Supervisado, No Supervisado y Por Refuerzo), dominar el flujo de trabajo en el Aprendizaje de Máquina incluyendo la colección de datos y preproceso, el entrenamiento de modelos, y la validación, prueba y medición del desempeño. Además, aplicar técnicas de Aprendizaje Supervisado como la clasificación y regresión, y técnicas de Aprendizaje No Supervisado como K-means y Hierarchical clustering.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Importancia y aplicaciones
2. Tipos de aprendizaje de máquina: supervisado, no supervisado y por refuerzo
3. Flujo de trabajo: colección de datos y preprocesamiento; entrenamiento de modelos; validación, prueba y medición del desempeño
4. Aprendizaje supervisado: clasificación y regresión
5. Aprendizaje no supervisado: K-means y agrupamiento jerárquico

## Síntesis conceptual

### Tipos de aprendizaje

| Tipo | Datos disponibles | Objetivo | Ejemplo |
|---|---|---|---|
| Supervisado | Entradas con su respuesta correcta | Predecir la respuesta de casos nuevos | Supervivencia de pasajeros del Titanic |
| No supervisado | Solo entradas | Descubrir estructura (grupos, dimensiones) | Segmentación de clientes con K-means |
| Por refuerzo | Interacción con un ambiente y recompensas | Aprender una política de decisión | Agente en un laberinto (Módulo VII) |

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

## Prácticas resueltas

*Pendiente:* solución propia del caso Titanic (véase [HOJA_DE_RUTA.md](../../HOJA_DE_RUTA.md)).

## Material complementario

| Notebook | Contenido |
|---|---|
| [Aprendizaje supervisado y no supervisado con scikit-learn](complementario_aprendizaje_supervisado_y_no_supervisado.ipynb) | Clasificación (regresión logística, K vecinos, árbol de decisión) con validación cruzada estratificada, matriz de confusión y curva ROC; regresión lineal, Ridge y árbol de regresión contra una referencia ingenua; K-means con codo y silueta; agrupamiento jerárquico de Ward con dendrograma; evaluación externa con el índice de Rand ajustado |

Los notebooks complementarios no forman parte de las entregas del Diplomado. Cubren contenidos del plan de estudios oficial que no tienen práctica resuelta en este repositorio. Se publican **con sus salidas**, de modo que pueden leerse en GitHub sin ejecutarlos, y solo usan datos incluidos en las bibliotecas o generados en el propio notebook.

## Ejecución

```bash
pip install -r modulos/04_aprendizaje_de_maquina/requirements.txt
```

## Consideraciones metodológicas

- **Fuga de información** (*data leakage*): los imputadores y escaladores se ajustan solo con el conjunto de entrenamiento. Usar `sklearn.pipeline.Pipeline` lo garantiza.
- La partición debe ser estratificada cuando las clases están desbalanceadas.

## Referencias

- James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). *An Introduction to Statistical Learning* (2.ª ed.). Springer. https://www.statlearning.com/
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2.ª ed.). Springer.
- Pedregosa, F., *et al.* (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
