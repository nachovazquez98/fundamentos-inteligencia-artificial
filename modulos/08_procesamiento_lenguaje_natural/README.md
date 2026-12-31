# Módulo VIII · Introducción al procesamiento de lenguaje natural

**Duración:** 10 horas

## Unidad de competencia

> Dominar el preprocesamiento de texto en el Procesamiento de Lenguaje Natural introductorio, aplicar el concepto de n-gramas, y manejar los Word embeddings utilizando técnicas como word2vec y GloVe.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Preprocesamiento de texto
2. N-gramas
3. *Word embeddings*: word2vec y GloVe

## Síntesis conceptual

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

Estas representaciones son la base de la capa de *embedding* de los módulos IX y X.

## Prácticas resueltas

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Preprocesamiento y clasificación de reseñas (IMDb)](01_preprocesamiento_y_clasificacion_imdb.ipynb) | Análisis exploratorio, limpieza, nubes de palabras, TF-IDF y comparación de clasificadores por F1 |
| 02 | [Clasificación de sentimiento en tweets](02_clasificacion_de_sentimiento_tweets.ipynb) | Mismo flujo con textos cortos y tres clases; regresión logística y Naive Bayes multinomial |

## Ejecución

```bash
pip install -r modulos/08_procesamiento_lenguaje_natural/requirements.txt
python -m nltk.downloader stopwords wordnet punkt
```

## Consideraciones metodológicas

- El vectorizador (vocabulario e IDF) se ajusta solo con el conjunto de entrenamiento.
- Las listas genéricas de *stopwords* incluyen negaciones; conviene revisarlas en tareas de sentimiento.
- Cuando las clases están desbalanceadas, se reporta F1 macro además de la exactitud.

## Referencias

- Jurafsky, D., & Martin, J. H. (2025). *Speech and Language Processing* (3.ª ed., borrador). https://web.stanford.edu/~jurafsky/slp3/
- Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013). Efficient estimation of word representations in vector space. *arXiv:1301.3781*.
- Pennington, J., Socher, R., & Manning, C. D. (2014). GloVe: Global vectors for word representation. *EMNLP*, 1532–1543.
- Maas, A. L., *et al.* (2011). Learning word vectors for sentiment analysis. *ACL*, 142–150.
