# Glosario

Términos técnicos ordenados por área. Entre paréntesis se indica el módulo del plan de estudios en que se introducen.

## Fundamentos y aprendizaje de máquina

| Término | Definición |
|---|---|
| **Función de pérdida** | Función que cuantifica la discrepancia entre las predicciones del modelo y los valores observados; el entrenamiento la minimiza. (II) |
| **Descenso de gradiente** | Método iterativo que actualiza los parámetros en sentido opuesto al gradiente de la pérdida. (II) |
| **Tasa de aprendizaje** | Magnitud de cada actualización del descenso de gradiente. (II) |
| **Aprendizaje supervisado** | Aprendizaje a partir de pares entrada–respuesta para predecir la respuesta de casos nuevos. (IV) |
| **Aprendizaje no supervisado** | Descubrimiento de estructura (grupos, dimensiones latentes) en datos sin etiquetar. (IV) |
| **Generalización** | Capacidad de un modelo de mantener su desempeño con datos que no vio durante el entrenamiento. (IV) |
| **Sobreajuste** | Ajuste excesivo a los datos de entrenamiento, incluido su ruido, en detrimento de la generalización. (IV) |
| **Validación cruzada** | Estimación del desempeño fuera de muestra mediante particiones sucesivas de los datos. (IV) |
| **Hiperparámetro** | Parámetro de configuración que se fija antes del entrenamiento, como la tasa de aprendizaje o el número de capas. (IV) |
| **Fuga de información** | Uso, durante el entrenamiento, de información que no estaría disponible al predecir; produce estimaciones de desempeño optimistas. (IV) |

## Redes neuronales

| Término | Definición |
|---|---|
| **Función de activación** | Transformación no lineal aplicada a la salida de una neurona (ReLU, sigmoide, tanh, softmax). (V) |
| **Retropropagación** | Cálculo eficiente del gradiente de la pérdida respecto a todos los pesos mediante la regla de la cadena. (V) |
| **Época** | Pasada completa por el conjunto de entrenamiento. (V) |
| **Convolución** | Operación que desliza un filtro de pesos compartidos sobre la entrada para detectar patrones locales. (VI) |
| ***Pooling*** | Submuestreo que reduce la resolución espacial de un mapa de activación. (VI) |
| **Conexión residual** | Atajo que suma la entrada de un bloque a su salida y facilita el entrenamiento de redes profundas. (VI) |
| **Transferencia de aprendizaje** | Reutilización de un modelo preentrenado como punto de partida para una tarea nueva. (VI) |
| ***Dropout*** | Regularización que desactiva aleatoriamente neuronas durante el entrenamiento. (VI) |

## Aprendizaje por refuerzo

| Término | Definición |
|---|---|
| **Proceso de decisión de Markov** | Formalización del problema mediante estados, acciones, probabilidades de transición, recompensas y un factor de descuento. (VII) |
| **Política** | Regla que asigna una acción, o una distribución sobre acciones, a cada estado. (VII) |
| **Función Q** | Retorno esperado al tomar una acción en un estado y seguir después la política óptima. (VII) |
| **Factor de descuento (γ)** | Peso relativo de las recompensas futuras frente a las inmediatas. (VII) |
| **ε-*greedy*** | Política que explora con probabilidad ε y explota la mejor acción conocida en caso contrario. (VII) |
| **Memoria de repetición** | Almacenamiento de transiciones para entrenar con muestras aleatorias y no correlacionadas. (VII) |

## Procesamiento de lenguaje natural

| Término | Definición |
|---|---|
| **Token** | Unidad mínima en que se segmenta un texto: palabra, subpalabra o signo. (VIII) |
| **Lematización** | Reducción de una forma flexionada a su lema ("corriendo" → "correr"). (VIII) |
| **N-grama** | Secuencia de *n* tokens consecutivos. (VIII) |
| **TF-IDF** | Ponderación de un término por su frecuencia en el documento y su rareza en el corpus. (VIII) |
| ***Embedding*** | Representación vectorial densa en la que la proximidad geométrica refleja similitud semántica. (VIII) |
| **LSTM** | Red recurrente con celda de memoria y compuertas que conserva información a largo plazo. (IX) |
| **Atención** | Mecanismo que pondera la relevancia de cada elemento de la entrada para producir cada elemento de la salida. (IX) |
| **BLEU** | Métrica de traducción automática basada en la coincidencia de n-gramas con traducciones de referencia. (IX) |
| **Tokenización por subpalabras** | Segmentación con vocabulario de fragmentos de palabra (BPE, WordPiece, Unigram). (X) |
| **Autoatención** | Atención en la que consultas, claves y valores provienen de la misma secuencia. (X) |
| **Codificación posicional** | Vector que se suma a cada *embedding* para indicar la posición del token. (X) |
| **LLM** | Modelo de lenguaje de gran escala basado en Transformer y entrenado para predecir el siguiente token. (XI) |
| **Aprendizaje en contexto** | Capacidad de un LLM de resolver una tarea a partir de instrucciones y ejemplos dados en el *prompt*. (XI) |
| **RAG** | Generación aumentada por recuperación: se condiciona la respuesta del LLM a fragmentos recuperados de una base documental. (XI) |
| **Base de datos vectorial** | Sistema que indexa *embeddings* y responde consultas por similitud. (XI) |
| **Alucinación** | Contenido generado por un LLM que es plausible pero falso o no sustentado en la fuente. (XI) |

## Arquitecturas multimodales

| Término | Definición |
|---|---|
| **CLIP** | Modelo que aprende un espacio de representación común para imágenes y texto. (XII) |
| **GAN** | Red generativa adversaria: un generador y un discriminador se entrenan en competencia. (XII) |
| **Modelo de difusión** | Modelo generativo que aprende a revertir un proceso gradual de adición de ruido. (XII) |
| **Difusión latente** | Difusión en el espacio latente de un autoencoder; es la base de Stable Diffusion. (XII) |
| ***Inpainting*** | Regeneración de una región de una imagen delimitada por una máscara. (XII) |
