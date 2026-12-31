# Módulo 10 · Procesamiento de lenguaje natural

El lenguaje requiere convertir texto en números. Este módulo cubre el preprocesamiento de texto, las representaciones dispersas como TF-IDF, los modelos de lenguaje de n-gramas y los *embeddings* de palabras, con aplicaciones a la clasificación de sentimiento.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- preprocesar texto, construir representaciones dispersas y densas, y evaluar un modelo de lenguaje.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Preprocesamiento y clasificación de reseñas (IMDb)](01_preprocesamiento_y_clasificacion_imdb.ipynb) | Limpieza, TF-IDF y clasificadores |
| 02 | [Clasificación de sentimiento en tweets](02_clasificacion_de_sentimiento_tweets.ipynb) | Tres clases sobre textos cortos |
| 03 | [Modelos de n-gramas, word2vec y GloVe](03_ngramas_word2vec_y_glove.ipynb) | Perplejidad y *embeddings* sobre *Don Quijote* |

## Conceptos clave

### Preprocesamiento

El texto crudo se normaliza antes de modelarlo. Las operaciones habituales son: conversión a minúsculas; eliminación de URL, menciones, signos y caracteres especiales; expansión de contracciones; tratamiento de emojis; tokenización; eliminación de palabras vacías (*stopwords*); y reducción morfológica por *stemming* o lematización. La selección de operaciones depende de la tarea: en análisis de sentimiento, por ejemplo, eliminar la negación cambia el significado.

### Representaciones dispersas

- **Bolsa de palabras**: cada documento es un vector de frecuencias sobre el vocabulario y se pierde el orden.
- **N-gramas**: secuencias de *n* tokens consecutivos que recuperan parte del contexto local ("no bueno").
- **TF-IDF**: pondera la frecuencia de un término en el documento por la rareza del término en el corpus:

$$\text{tfidf}(t,d) = \text{tf}(t,d) \cdot \log\frac{N}{\text{df}(t)}.$$

### Representaciones densas

Los *word embeddings* asignan a cada palabra un vector de dimensión baja (de 100 a 300) en el que la cercanía geométrica refleja similitud semántica, siguiendo la hipótesis distribucional: el significado de una palabra se infiere de los contextos en que aparece.

- **word2vec** (Mikolov *et al.*, 2013) aprende los vectores prediciendo una palabra a partir de su contexto (CBOW) o el contexto a partir de la palabra (*skip-gram*).
- **GloVe** (Pennington *et al.*, 2014) factoriza la matriz global de coocurrencias.

Estas representaciones son la base de la capa de *embedding* de los módulos 10 y 11.

## Ejecución

```bash
pip install -r modulos/09_procesamiento_de_lenguaje_natural/requirements.txt
```

## Consideraciones metodológicas

- El vectorizador (vocabulario e IDF) se ajusta solo con el conjunto de entrenamiento.
- Las listas genéricas de *stopwords* incluyen negaciones; conviene revisarlas en tareas de sentimiento.
- Cuando las clases están desbalanceadas, se reporta F1 macro además de la exactitud.

## Autoevaluación

<details><summary>1. ¿Por qué TF-IDF reduce el peso de las palabras muy frecuentes?</summary>

Porque el factor IDF es pequeño para los términos que aparecen en casi todos los documentos, que aportan poca información para distinguirlos.
</details>

<details><summary>2. ¿Qué mide la perplejidad de un modelo de lenguaje?</summary>

El número efectivo de opciones entre las que el modelo duda en cada paso; es la exponencial de la entropía cruzada media sobre texto no visto. Menor es mejor.
</details>

<details><summary>3. ¿Por qué un trigrama puede tener peor perplejidad que un bigrama?</summary>

Porque con pocos datos la mayoría de las secuencias de tres palabras nunca se observaron, y sus probabilidades estimadas son poco fiables (dispersión de datos).
</details>

<details><summary>4. ¿En qué se diferencian word2vec y GloVe?</summary>

word2vec aprende de ventanas de contexto locales con una tarea de predicción; GloVe ajusta los vectores para reproducir el logaritmo de la matriz global de coocurrencias.
</details>

## Referencias

- Jurafsky, D., & Martin, J. H. (2025). *Speech and Language Processing* (3.ª ed., borrador). https://web.stanford.edu/~jurafsky/slp3/
- Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013). Efficient estimation of word representations in vector space. *arXiv:1301.3781*.
- Pennington, J., Socher, R., & Manning, C. D. (2014). GloVe: Global vectors for word representation. *EMNLP*, 1532–1543.
- Maas, A. L., *et al.* (2011). Learning word vectors for sentiment analysis. *ACL*, 142–150.

---

[← Módulo 9](../08_aprendizaje_por_refuerzo/README.md) · [Índice del curso](../../README.md) · [Módulo 11 →](../10_redes_recurrentes/README.md)
