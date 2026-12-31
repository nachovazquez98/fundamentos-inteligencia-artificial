# Módulo X · Transformadores

**Duración:** 20 horas

## Unidad de competencia

> Dominar la arquitectura Transformer original, aplicar el MusicTransformer, comprender y utilizar BERT en sus diferentes versiones (BERT original, RoBERTa, DistilBERT, BETO), manejar el Vision Transformer y Whisper, y conocer HuggingFace y otras arquitecturas transformer.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Arquitectura Transformer original
2. MusicTransformer
3. BERT: original, RoBERTa, DistilBERT y BETO
4. Vision Transformer
5. Whisper
6. Hugging Face y otras arquitecturas Transformer

## Síntesis conceptual

### Tokenización

Antes de modelar, el texto se segmenta en unidades de subpalabra para tener un vocabulario finito sin palabras desconocidas. Los algoritmos más usados son **BPE**, que fusiona iterativamente los pares de símbolos más frecuentes; **WordPiece**, que fusiona según la verosimilitud del corpus (lo usa BERT); y **Unigram**, que parte de un vocabulario amplio y lo poda probabilísticamente (lo usa SentencePiece).

### Autoatención

El Transformer (Vaswani *et al.*, 2017) prescinde de la recurrencia. Cada token se proyecta en tres vectores: consulta $Q$, clave $K$ y valor $V$. La representación de salida es una combinación de los valores, ponderada por la compatibilidad entre consultas y claves:

$$\text{Attention}(Q,K,V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V.$$

Con la **atención multicabeza** se calculan varias atenciones en paralelo para captar relaciones distintas. Como el mecanismo no distingue el orden de los tokens, se suma una **codificación posicional** a los *embeddings*. Cada bloque combina atención, una red densa, conexiones residuales y normalización de capa.

Frente a las redes recurrentes, el cálculo se paraleliza por completo y relaciona directamente posiciones distantes. Por eso escala a modelos de miles de millones de parámetros.

### Familias de modelos

| Familia | Componente | Preentrenamiento | Ejemplos | Uso |
|---|---|---|---|---|
| Codificador | Solo *encoder* | Modelo de lenguaje enmascarado | BERT, RoBERTa, DistilBERT, BETO | Clasificación, extracción |
| Decodificador | Solo *decoder* | Predicción del siguiente token | GPT, Llama | Generación (Módulo XI) |
| Codificador-decodificador | Ambos | Reconstrucción o traducción | T5, Whisper | Traducción, transcripción |
| Visión | *Encoder* sobre parches de imagen | Clasificación de imágenes | ViT | Visión (Módulo XII) |

## Prácticas resueltas

*Pendientes:* Transformer entrenado para clasificación de texto, traducción con Transformer y ajuste fino de BERT (véase [HOJA_DE_RUTA.md](../../HOJA_DE_RUTA.md)).

## Material complementario

| Notebook | Contenido |
|---|---|
| [Los componentes del Transformer desde cero](complementario_transformer_desde_cero.ipynb) | Tokenización BPE; codificación posicional sinusoidal; atención escalada por producto punto y justificación del factor $1/\sqrt{d_k}$; máscara causal; atención multicabeza; bloque codificador con conexiones residuales y normalización de capa; conteo de parámetros; equivariancia a permutaciones. Implementado solo con NumPy |

Los notebooks complementarios no forman parte de las entregas del Diplomado. Cubren contenidos del plan de estudios oficial que no tienen práctica resuelta en este repositorio. Se publican **con sus salidas**, de modo que pueden leerse en GitHub sin ejecutarlos, y solo usan datos incluidos en las bibliotecas o generados en el propio notebook.

Las prácticas de clase del instructor Alan Badillo Salas son públicas en [dragonnomada/ipn-cic-diplomado-ia-2025](https://github.com/dragonnomada/ipn-cic-diplomado-ia-2025).

## Ejecución

```bash
pip install -r modulos/10_transformadores/requirements.txt
```

## Referencias

- Vaswani, A., *et al.* (2017). Attention is all you need. *Advances in Neural Information Processing Systems, 30*. https://arxiv.org/abs/1706.03762
- Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. *NAACL*, 4171–4186.
- Sennrich, R., Haddow, B., & Birch, A. (2016). Neural machine translation of rare words with subword units. *ACL*, 1715–1725.
- Dosovitskiy, A., *et al.* (2021). An image is worth 16x16 words: Transformers for image recognition at scale. *ICLR*.
- Alammar, J. (2018). *The illustrated Transformer*. https://jalammar.github.io/illustrated-transformer/
