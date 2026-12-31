# Glosario

Términos técnicos ordenados por área. Entre paréntesis se indica el módulo del curso en que se introduce cada término.

## Fundamentos y aprendizaje de máquina

| Término | Definición |
|---|---|
| **Función de pérdida** | Función que cuantifica la discrepancia entre las predicciones del modelo y los valores observados; el entrenamiento la minimiza. (2) |
| **Descenso de gradiente** | Método iterativo que actualiza los parámetros en sentido opuesto al gradiente de la pérdida. (2) |
| **Tasa de aprendizaje** | Magnitud de cada actualización del descenso de gradiente. (2) |
| **Aprendizaje supervisado** | Aprendizaje a partir de pares entrada–respuesta para predecir la respuesta de casos nuevos. (5) |
| **Aprendizaje no supervisado** | Descubrimiento de estructura (grupos, dimensiones latentes) en datos sin etiquetar. (5) |
| **Generalización** | Capacidad de un modelo de mantener su desempeño con datos que no vio durante el entrenamiento. (5) |
| **Sobreajuste** | Ajuste excesivo a los datos de entrenamiento, incluido su ruido, en detrimento de la generalización. (5) |
| **Validación cruzada** | Estimación del desempeño fuera de muestra mediante particiones sucesivas de los datos. (5) |
| **Hiperparámetro** | Parámetro de configuración que se fija antes del entrenamiento, como la tasa de aprendizaje o el número de capas. (5) |
| **Fuga de información** | Uso, durante el entrenamiento, de información que no estaría disponible al predecir; produce estimaciones de desempeño optimistas. (5) |

## Redes neuronales

| Término | Definición |
|---|---|
| **Función de activación** | Transformación no lineal aplicada a la salida de una neurona (ReLU, sigmoide, tanh, softmax). (6) |
| **Retropropagación** | Cálculo eficiente del gradiente de la pérdida respecto a todos los pesos mediante la regla de la cadena. (6) |
| **Época** | Pasada completa por el conjunto de entrenamiento. (6) |
| **Convolución** | Operación que desliza un filtro de pesos compartidos sobre la entrada para detectar patrones locales. (7) |
| ***Pooling*** | Submuestreo que reduce la resolución espacial de un mapa de activación. (7) |
| **Conexión residual** | Atajo que suma la entrada de un bloque a su salida y facilita el entrenamiento de redes profundas. (7) |
| **Transferencia de aprendizaje** | Reutilización de un modelo preentrenado como punto de partida para una tarea nueva. (7) |
| ***Dropout*** | Regularización que desactiva aleatoriamente neuronas durante el entrenamiento. (7) |

## Aprendizaje por refuerzo

| Término | Definición |
|---|---|
| **Proceso de decisión de Markov** | Formalización del problema mediante estados, acciones, probabilidades de transición, recompensas y un factor de descuento. (8) |
| **Política** | Regla que asigna una acción, o una distribución sobre acciones, a cada estado. (8) |
| **Función Q** | Retorno esperado al tomar una acción en un estado y seguir después la política óptima. (8) |
| **Factor de descuento (γ)** | Peso relativo de las recompensas futuras frente a las inmediatas. (8) |
| **ε-*greedy*** | Política que explora con probabilidad ε y explota la mejor acción conocida en caso contrario. (8) |
| **Memoria de repetición** | Almacenamiento de transiciones para entrenar con muestras aleatorias y no correlacionadas. (8) |

## Procesamiento de lenguaje natural

| Término | Definición |
|---|---|
| **Token** | Unidad mínima en que se segmenta un texto: palabra, subpalabra o signo. (9) |
| **Lematización** | Reducción de una forma flexionada a su lema ("corriendo" → "correr"). (9) |
| **N-grama** | Secuencia de *n* tokens consecutivos. (9) |
| **TF-IDF** | Ponderación de un término por su frecuencia en el documento y su rareza en el corpus. (9) |
| ***Embedding*** | Representación vectorial densa en la que la proximidad geométrica refleja similitud semántica. (9) |
| **LSTM** | Red recurrente con celda de memoria y compuertas que conserva información a largo plazo. (10) |
| **Atención** | Mecanismo que pondera la relevancia de cada elemento de la entrada para producir cada elemento de la salida. (10) |
| **BLEU** | Métrica de traducción automática basada en la coincidencia de n-gramas con traducciones de referencia. (10) |
| **Tokenización por subpalabras** | Segmentación con vocabulario de fragmentos de palabra (BPE, WordPiece, Unigram). (11) |
| **Autoatención** | Atención en la que consultas, claves y valores provienen de la misma secuencia. (11) |
| **Codificación posicional** | Vector que se suma a cada *embedding* para indicar la posición del token. (11) |
| **LLM** | Modelo de lenguaje de gran escala basado en Transformer y entrenado para predecir el siguiente token. (12) |
| **Aprendizaje en contexto** | Capacidad de un LLM de resolver una tarea a partir de instrucciones y ejemplos dados en el *prompt*. (12) |
| **RAG** | Generación aumentada por recuperación: se condiciona la respuesta del LLM a fragmentos recuperados de una base documental. (12) |
| **Base de datos vectorial** | Sistema que indexa *embeddings* y responde consultas por similitud. (12) |
| **Alucinación** | Contenido generado por un LLM que es plausible pero falso o no sustentado en la fuente. (12) |

## Arquitecturas multimodales

| Término | Definición |
|---|---|
| **CLIP** | Modelo que aprende un espacio de representación común para imágenes y texto. (13) |
| **GAN** | Red generativa adversaria: un generador y un discriminador se entrenan en competencia. (13) |
| **Modelo de difusión** | Modelo generativo que aprende a revertir un proceso gradual de adición de ruido. (13) |
| **Difusión latente** | Difusión en el espacio latente de un autoencoder; es la base de Stable Diffusion. (13) |
| ***Inpainting*** | Regeneración de una región de una imagen delimitada por una máscara. (13) |
