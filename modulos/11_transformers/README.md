# Módulo 12 · Transformers

El Transformer sustituyó la recurrencia por la atención y es la base de los modelos actuales de lenguaje, visión y voz. Primero se construyen sus componentes con NumPy y después se usan modelos preentrenados de Hugging Face: BERT, Vision Transformer y Whisper.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- implementar la autoatención, explicar cada componente del Transformer y usar modelos preentrenados de Hugging Face.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Los componentes del Transformer desde cero](01_transformer_desde_cero.ipynb) | BPE, atención, multicabeza y bloque codificador |
| 02 | [BERT, Vision Transformer y Whisper](02_bert_vit_whisper_y_hugging_face.ipynb) | Tokenizadores, ajuste fino, visión y voz |

## Conceptos clave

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
| Decodificador | Solo *decoder* | Predicción del siguiente token | GPT, Llama | Generación (Módulo 12) |
| Codificador-decodificador | Ambos | Reconstrucción o traducción | T5, Whisper | Traducción, transcripción |
| Visión | *Encoder* sobre parches de imagen | Clasificación de imágenes | ViT | Visión (Módulo 13) |

## Ejecución

```bash
pip install -r modulos/11_transformers/requirements.txt
```

## Autoevaluación

<details><summary>1. ¿Por qué se divide entre √d_k en la atención?</summary>

Porque la varianza del producto punto crece con la dimensión; sin escalamiento, la softmax se satura en una sola posición y sus gradientes se anulan.
</details>

<details><summary>2. ¿Para qué sirve la codificación posicional?</summary>

Para que el modelo distinga el orden de los tokens: sin ella, la autoatención es equivariante a permutaciones.
</details>

<details><summary>3. ¿En qué se diferencian BERT y GPT?</summary>

BERT es un codificador bidireccional preentrenado con modelo de lenguaje enmascarado, adecuado para comprender y clasificar. GPT es un decodificador causal preentrenado prediciendo el siguiente token, adecuado para generar.
</details>

<details><summary>4. ¿Por qué el ajuste fino de un modelo preentrenado supera a TF-IDF con pocos datos?</summary>

Porque el modelo ya aprendió del preentrenamiento la sintaxis y la semántica del idioma; el ajuste fino solo adapta ese conocimiento a la tarea.
</details>

## Referencias

- Vaswani, A., *et al.* (2017). Attention is all you need. *Advances in Neural Information Processing Systems, 30*. https://arxiv.org/abs/1706.03762
- Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. *NAACL*, 4171–4186.
- Sennrich, R., Haddow, B., & Birch, A. (2016). Neural machine translation of rare words with subword units. *ACL*, 1715–1725.
- Dosovitskiy, A., *et al.* (2021). An image is worth 16x16 words: Transformers for image recognition at scale. *ICLR*.
- Alammar, J. (2018). *The illustrated Transformer*. https://jalammar.github.io/illustrated-transformer/

---

[← Módulo 11](../10_redes_recurrentes/README.md) · [Índice del curso](../../README.md) · [Módulo 13 →](../12_grandes_modelos_de_lenguaje/README.md)
