# Módulo IX · Redes neuronales recurrentes

**Duración:** 20 horas

## Unidad de competencia

> Comprender conceptos básicos del modelo de red neuronal recurrente, incluyendo a las redes de Elman y Jordan, dominar las redes LSTM y GRU, aplicar modelos de lenguaje, estudiar redes recurrentes con atención y utilizar estas técnicas en aplicaciones como la clasificación de texto y la traducción automática.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Redes de Elman y Jordan
2. LSTM
3. GRU
4. Modelos de lenguaje
5. Redes recurrentes con atención
6. Aplicaciones: clasificación de texto y traducción automática

## Síntesis conceptual

### Red recurrente simple

Una red recurrente procesa una secuencia $x_1, \dots, x_T$ manteniendo un estado oculto que resume la información anterior:

$$h_t = \tanh(W_x x_t + W_h h_{t-1} + b).$$

En la red de **Elman** la recurrencia proviene de la capa oculta; en la de **Jordan**, de la salida. El entrenamiento se hace con retropropagación a través del tiempo, y en secuencias largas el gradiente tiende a desvanecerse o a explotar.

### LSTM y GRU

La **LSTM** (Hochreiter y Schmidhuber, 1997) agrega una celda de memoria $c_t$ regulada por tres compuertas sigmoides: la de **olvido** decide qué se descarta de $c_{t-1}$, la de **entrada** qué información nueva se incorpora y la de **salida** qué parte de la celda se expone en $h_t$. Como la celda se actualiza de forma aditiva, el gradiente se conserva durante muchos pasos. La **GRU** (Cho *et al.*, 2014) simplifica el diseño con dos compuertas y un rendimiento comparable.

### Codificador-decodificador y atención

En traducción automática, un codificador recurrente resume la oración de origen y un decodificador genera la de destino token por token. Comprimir toda la oración en un solo vector limita el desempeño en oraciones largas. El **mecanismo de atención** (Bahdanau *et al.*, 2015) calcula en cada paso una combinación ponderada de todos los estados del codificador, con pesos que indican qué palabras de origen son relevantes. Esta idea conduce al Transformer (Módulo X).

### Series de tiempo financieras

Las mismas arquitecturas se aplican al pronóstico de series de precios con ventanas deslizantes. En este dominio, minimizar el error de pronóstico no equivale a maximizar la rentabilidad: la práctica 02 lo muestra con una comparación contra ARIMA mediante *backtesting*.

## Prácticas resueltas

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Red LSTM en PyTorch para series de precios](01_rnn_lstm_pytorch_acciones.ipynb) | Implementación de una LSTM en PyTorch con pérdida MSLE y pronóstico de precios |
| 02 | [Comparación de LSTM y ARIMA mediante *backtesting*](02_lstm_vs_arima_backtesting.ipynb) | Ingeniería de variables, optimización con Optuna, evaluación por error y por rentabilidad de estrategias |
| 03 | [*Pipeline* LSTM para la Bolsa Mexicana de Valores](03_pipeline_lstm_bmv.ipynb) | Emisoras del S&P/BMV IPC, validación temporal, tabla de recomendaciones y persistencia de artefactos |
| 04 | [Traducción automática inglés–español con LSTM y atención](04_traduccion_lstm_con_atencion.ipynb) | Codificador-decodificador con atención, inferencia paso a paso y evaluación BLEU |

Las prácticas 02 y 03 son extensiones propias de la tarea del módulo.

## Ejecución

```bash
pip install -r modulos/09_redes_recurrentes/requirements.txt
```

Las prácticas 01 a 03 usan PyTorch y la 04 usa TensorFlow/Keras. Se recomienda GPU.

## Consideraciones metodológicas

- En series de tiempo, la partición es cronológica (`TimeSeriesSplit`), nunca aleatoria.
- Los escaladores se ajustan solo con el periodo de entrenamiento para no introducir información futura.
- Un error bajo puede deberse a que el modelo repite el último valor observado; conviene compararlo siempre contra un modelo ingenuo.
- **Aviso.** Las prácticas financieras tienen fines exclusivamente académicos y no son recomendaciones de inversión.

## Referencias

- Elman, J. L. (1990). Finding structure in time. *Cognitive Science, 14*(2), 179–211.
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation, 9*(8), 1735–1780.
- Cho, K., *et al.* (2014). Learning phrase representations using RNN encoder-decoder for statistical machine translation. *EMNLP*, 1724–1734.
- Bahdanau, D., Cho, K., & Bengio, Y. (2015). Neural machine translation by jointly learning to align and translate. *ICLR*.
- Papineni, K., Roukos, S., Ward, T., & Zhu, W.-J. (2002). BLEU: A method for automatic evaluation of machine translation. *ACL*, 311–318.
- Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019). Optuna: A next-generation hyperparameter optimization framework. *KDD*, 2623–2631.
- Olah, C. (2015). *Understanding LSTM networks*. https://colah.github.io/posts/2015-08-Understanding-LSTMs/
