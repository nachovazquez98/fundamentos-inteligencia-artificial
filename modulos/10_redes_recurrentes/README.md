# Módulo 11 · Redes neuronales recurrentes

Las redes recurrentes procesan secuencias manteniendo una memoria de lo que ya vieron. El módulo compara las redes de Elman, LSTM y GRU, y las aplica a modelos de lenguaje, a series de tiempo financieras y a la traducción automática con atención, el puente hacia los Transformers.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- explicar el gradiente que se desvanece, comparar Elman, LSTM y GRU, y aplicar redes recurrentes a series de tiempo, lenguaje y traducción.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Elman, LSTM y GRU](01_elman_lstm_gru_y_modelos_de_lenguaje.ipynb) | Memoria, modelo de lenguaje y clasificación de texto |
| 02 | [Red LSTM en PyTorch para series de precios](02_lstm_pytorch_acciones.ipynb) | Pronóstico de precios |
| 03 | [LSTM frente a ARIMA mediante *backtesting*](03_lstm_vs_arima_backtesting.ipynb) | Precisión frente a rentabilidad |
| 04 | [*Pipeline* LSTM para la Bolsa Mexicana de Valores](04_pipeline_lstm_bmv.ipynb) | Optuna y persistencia de artefactos |
| 05 | [Traducción automática con LSTM y atención](05_traduccion_lstm_con_atencion.ipynb) | Codificador-decodificador y BLEU |

## Conceptos clave

### Red recurrente simple

Una red recurrente procesa una secuencia $x_1, \dots, x_T$ manteniendo un estado oculto que resume la información anterior:

$$h_t = \tanh(W_x x_t + W_h h_{t-1} + b).$$

En la red de **Elman** la recurrencia proviene de la capa oculta; en la de **Jordan**, de la salida. El entrenamiento se hace con retropropagación a través del tiempo, y en secuencias largas el gradiente tiende a desvanecerse o a explotar.

### LSTM y GRU

La **LSTM** (Hochreiter y Schmidhuber, 1997) agrega una celda de memoria $c_t$ regulada por tres compuertas sigmoides: la de **olvido** decide qué se descarta de $c_{t-1}$, la de **entrada** qué información nueva se incorpora y la de **salida** qué parte de la celda se expone en $h_t$. Como la celda se actualiza de forma aditiva, el gradiente se conserva durante muchos pasos. La **GRU** (Cho *et al.*, 2014) simplifica el diseño con dos compuertas y un rendimiento comparable.

### Codificador-decodificador y atención

En traducción automática, un codificador recurrente resume la oración de origen y un decodificador genera la de destino token por token. Comprimir toda la oración en un solo vector limita el desempeño en oraciones largas. El **mecanismo de atención** (Bahdanau *et al.*, 2015) calcula en cada paso una combinación ponderada de todos los estados del codificador, con pesos que indican qué palabras de origen son relevantes. Esta idea conduce al Transformer (Módulo 11).

### Series de tiempo financieras

Las mismas arquitecturas se aplican al pronóstico de series de precios con ventanas deslizantes. En este dominio, minimizar el error de pronóstico no equivale a maximizar la rentabilidad: el notebook 03 lo muestra con una comparación contra ARIMA mediante *backtesting*.

## Ejecución

```bash
pip install -r modulos/10_redes_recurrentes/requirements.txt
```

Los notebooks 01 a 04 usan PyTorch y el 05 usa TensorFlow/Keras. Se recomienda GPU.

## Consideraciones metodológicas

- En series de tiempo, la partición es cronológica (`TimeSeriesSplit`), nunca aleatoria.
- Los escaladores se ajustan solo con el periodo de entrenamiento para no introducir información futura.
- Un error bajo puede deberse a que el modelo repite el último valor observado; conviene compararlo siempre contra un modelo ingenuo.
- **Aviso.** Las prácticas financieras tienen fines exclusivamente académicos y no son recomendaciones de inversión.

## Autoevaluación

<details><summary>1. ¿Por qué las redes de Elman olvidan en secuencias largas?</summary>

Porque el gradiente se multiplica en cada paso por la jacobiana de la recurrencia; si su norma es menor que 1, decae exponencialmente con la distancia temporal.
</details>

<details><summary>2. ¿Cómo resuelve la LSTM ese problema?</summary>

Con una celda de memoria actualizada de forma aditiva y regulada por compuertas, que permite que el gradiente se conserve durante muchos pasos.
</details>

<details><summary>3. ¿Qué aporta la atención a un traductor codificador-decodificador?</summary>

Permite que el decodificador consulte en cada paso todos los estados del codificador, en lugar de depender de un único vector que resume la oración completa.
</details>

<details><summary>4. ¿Por qué en series de tiempo la partición debe ser cronológica?</summary>

Porque una partición aleatoria permite que el modelo vea datos futuros durante el entrenamiento, lo que infla artificialmente su desempeño.
</details>

## Referencias

- Elman, J. L. (1990). Finding structure in time. *Cognitive Science, 14*(2), 179–211.
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation, 9*(8), 1735–1780.
- Cho, K., *et al.* (2014). Learning phrase representations using RNN encoder-decoder for statistical machine translation. *EMNLP*, 1724–1734.
- Bahdanau, D., Cho, K., & Bengio, Y. (2015). Neural machine translation by jointly learning to align and translate. *ICLR*.
- Papineni, K., Roukos, S., Ward, T., & Zhu, W.-J. (2002). BLEU: A method for automatic evaluation of machine translation. *ACL*, 311–318.
- Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019). Optuna: A next-generation hyperparameter optimization framework. *KDD*, 2623–2631.
- Olah, C. (2015). *Understanding LSTM networks*. https://colah.github.io/posts/2015-08-Understanding-LSTMs/

---

[← Módulo 10](../09_procesamiento_de_lenguaje_natural/README.md) · [Índice del curso](../../README.md) · [Módulo 12 →](../11_transformers/README.md)
