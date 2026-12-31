# Módulo 6 · Redes convolucionales y visión por computadora

Las redes convolucionales llevan las ideas del módulo anterior a las imágenes. El módulo va de una primera red en TensorFlow a la clasificación de dígitos y letras, la evolución de las arquitecturas, la transferencia de aprendizaje, la explicabilidad y las aplicaciones de detección, segmentación y estimación de profundidad.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- explicar las operaciones convolucionales, comparar arquitecturas, aplicar transferencia de aprendizaje e interpretar predicciones con Grad-CAM.
- preparar un conjunto de imágenes, entrenar una red convolucional, aplicar transferencia de aprendizaje y usar un detector de objetos preentrenado.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Primera red profunda en TensorFlow](01_primera_red_profunda.ipynb) | Red densa con Keras |
| 02 | [Red convolucional para MNIST](02_cnn_mnist.ipynb) | Clasificación de dígitos |
| 03 | [Clasificación de letras manuscritas (EMNIST)](03_emnist_letras.ipynb) | CNN para 26 letras |
| 04 | [Arquitecturas, transferencia de aprendizaje y aplicaciones](04_arquitecturas_transferencia_y_aplicaciones.ipynb) | LeNet a DenseNet, Grad-CAM, segmentación, detección y profundidad |
| 05 | [Perros y gatos: preparación de las imágenes](05_perros_y_gatos_preprocesamiento.ipynb) | Lectura y normalización con OpenCV |
| 06 | [Perros y gatos: red convolucional](06_perros_y_gatos_cnn.ipynb) | Entrenamiento y evaluación |
| 07 | [Transferencia de aprendizaje con TensorFlow](07_transferencia_de_aprendizaje_tensorflow.ipynb) | Red preentrenada con pocos datos |
| 08 | [AlexNet con transferencia de aprendizaje en PyTorch](08_alexnet_transferencia_pytorch.ipynb) | Ajuste de las capas finales |
| 09 | [Detección de vehículos con Faster R-CNN](09_deteccion_de_vehiculos_faster_rcnn.ipynb) | Detección en imágenes y video |

`detect_utils.py`, `detect_img.py`, `detect_vid.py`, `coco_names.py` y el *script* para cámara web acompañan el notebook de Faster R-CNN. En `scripts/` hay *scripts* de una convolución programada a mano, de la clasificación de perros y gatos con su ajuste de hiperparámetros, de radiografías de tórax, de componentes electrónicos y de clasificación con AlexNet.

### Reportes

| Reporte | Contenido |
|---|---|
| [AlexNet](reportes/01_alexnet.pdf) | Arquitectura y clasificación con modelos preentrenados |
| [AlexNet con transferencia de aprendizaje](reportes/02_alexnet_transferencia.pdf) | Ajuste a un nuevo conjunto de clases |
| [Detección de vehículos](reportes/03_deteccion_de_vehiculos.pdf) | Faster R-CNN en imágenes y video |

## Conceptos clave

### Motivación

Una red densa aplicada a una imagen de 224 × 224 × 3 necesitaría más de 150 000 pesos por neurona y no aprovecharía la estructura espacial. Las redes convolucionales se basan en dos principios inspirados en la corteza visual (Hubel y Wiesel; neocognitrón de Fukushima):

- **Conectividad local**: cada neurona observa una región pequeña de la imagen.
- **Pesos compartidos**: el mismo filtro recorre toda la imagen, lo que reduce los parámetros y vuelve la detección invariante a la traslación.

### Operaciones

- **Convolución**: un filtro de $k \times k$ se desliza sobre la entrada y produce un mapa de activación. En la práctica, las bibliotecas implementan una correlación cruzada.
- ***Padding*** **y *stride***: controlan el tamaño de la salida, $\lfloor (n + 2p - k)/s \rfloor + 1$.
- ***Pooling***: reduce la resolución, por ejemplo tomando el máximo de cada bloque de 2 × 2.

Las capas iniciales aprenden bordes y texturas; las profundas, partes y objetos. Esa es la jerarquía de representaciones.

### Evolución de las arquitecturas

| Arquitectura | Año | Aporte principal |
|---|:---:|---|
| LeNet-5 | 1998 | Primera CNN práctica (dígitos manuscritos) |
| AlexNet | 2012 | ReLU, *dropout* y GPU; ganó ImageNet por amplio margen |
| VGG16/19 | 2014 | Profundidad con filtros de 3 × 3 uniformes |
| ResNet | 2015 | Conexiones residuales que permiten entrenar más de 100 capas |
| DenseNet | 2017 | Cada capa recibe los mapas de todas las anteriores |

### Transferencia de aprendizaje

Una red preentrenada en ImageNet sirve como extractor de características: se reemplaza su clasificador final y se ajusta (*fine-tuning*) con pocos datos del problema de interés.

### Flujo de un proyecto de visión

1. **Datos.** Las imágenes se leen, se redimensionan a un tamaño fijo, se normalizan y se dividen en entrenamiento, validación y prueba. El aumento de datos (rotaciones, recortes, reflejos) amplía artificialmente el conjunto.
2. **Modelo.** Con muchos datos se puede entrenar una red desde cero. Con pocos, se parte de una red preentrenada (transferencia de aprendizaje).
3. **Entrenamiento.** Se monitorean las curvas de pérdida y exactitud en entrenamiento y validación para detectar el sobreajuste.
4. **Evaluación.** Se reportan las métricas sobre un conjunto de prueba independiente.

### AlexNet

AlexNet (Krizhevsky *et al.*, 2012) ganó ImageNet 2012 con un margen amplio. Combinó cinco capas convolucionales y tres densas con ReLU, *dropout*, aumento de datos y entrenamiento en GPU, y con ello inició la era del aprendizaje profundo. En la transferencia de aprendizaje se conservan sus capas convolucionales y se reemplaza la última capa densa por una con el número de clases del nuevo problema.

### Detección de objetos con Faster R-CNN

Faster R-CNN (Ren *et al.*, 2015) es un detector de **dos etapas**. Una *Region Proposal Network* comparte las características convolucionales con el detector y propone regiones candidatas; después, una cabeza de clasificación y regresión asigna la clase y ajusta la caja de cada región. Con una columna ligera como MobileNetV3 puede aproximarse al tiempo real. Se contrasta con los detectores de una etapa (YOLO, SSD) del notebook del módulo 6.

## Ejecución

```bash
pip install -r modulos/06_redes_convolucionales_y_vision/requirements.txt
```

Se recomienda GPU.
Los conjuntos de imágenes (perros y gatos, radiografías) no se incluyen por su tamaño; cada notebook indica cómo obtenerlos. Se recomienda GPU.

## Consideraciones metodológicas

- Los píxeles se normalizan al intervalo [0, 1].
- Las imágenes de EMNIST vienen transpuestas respecto a MNIST, y las etiquetas de *letters* van de 1 a 26.
- La curva de pérdida de validación permite detectar el sobreajuste; el *dropout*, el aumento de datos y la detención temprana lo mitigan.

## Autoevaluación

<details><summary>1. ¿Qué ventajas tienen los pesos compartidos de una convolución?</summary>

Reducen drásticamente el número de parámetros y hacen que el mismo detector funcione en cualquier posición de la imagen (equivariancia a la traslación).
</details>

<details><summary>2. ¿Qué problema resuelven las conexiones residuales?</summary>

La degradación del entrenamiento en redes muy profundas: el atajo permite que el gradiente fluya directamente y que cada bloque aprenda solo una corrección de su entrada.
</details>

<details><summary>3. ¿Cuándo conviene la transferencia de aprendizaje?</summary>

Cuando hay pocos datos etiquetados para el problema de interés y existe un modelo preentrenado en un dominio visual parecido.
</details>

<details><summary>4. ¿Qué muestra Grad-CAM y qué no?</summary>

Muestra qué regiones de la imagen influyen más en la predicción de una clase. No muestra por qué el modelo asocia esas regiones con la clase, ni garantiza que la predicción sea correcta.
</details>

<details><summary>5. ¿Qué capas de una red preentrenada conviene ajustar cuando se tienen pocos datos?</summary>

Solo las finales. Las primeras capas aprenden características genéricas (bordes, texturas) útiles para casi cualquier problema visual; las últimas, características específicas de las clases originales. Con pocos datos se congelan las primeras y se reentrenan las finales. Con más datos se puede ajustar toda la red con una tasa de aprendizaje baja.
</details>

<details><summary>6. ¿Qué indica que la exactitud de entrenamiento siga subiendo mientras la de validación se estanca o baja?</summary>

Sobreajuste: el modelo memoriza el conjunto de entrenamiento. Se mitiga con aumento de datos, *dropout*, regularización, detención temprana o un modelo más pequeño.
</details>

<details><summary>7. ¿En qué se diferencian Faster R-CNN y YOLO?</summary>

Faster R-CNN es un detector de dos etapas: primero propone regiones y después las clasifica, lo que suele dar mayor precisión. YOLO es de una sola etapa: predice cajas y clases en una pasada sobre una rejilla, lo que lo hace más rápido y adecuado para tiempo real.
</details>

<details><summary>8. ¿Por qué se normalizan las imágenes con la media y desviación de ImageNet al usar una red preentrenada?</summary>

Porque la red aprendió sus pesos con entradas normalizadas de esa forma. Usar otra escala desplaza la distribución de las activaciones y degrada el desempeño de las características transferidas.
</details>

## Referencias

- LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE, 86*(11), 2278–2324.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems, 25*.
- Simonyan, K., & Zisserman, A. (2015). Very deep convolutional networks for large-scale image recognition. *ICLR*.
- He, K., Zhang, X., Ren, S., & Sun, J. (2016). Deep residual learning for image recognition. *CVPR*, 770–778.
- Cohen, G., Afshar, S., Tapson, J., & van Schaik, A. (2017). EMNIST: An extension of MNIST to handwritten letters. *arXiv:1702.05373*.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *NeurIPS, 25*.
- Ren, S., He, K., Girshick, R., & Sun, J. (2015). Faster R-CNN: Towards real-time object detection with region proposal networks. *NeurIPS, 28*.
- Howard, A., *et al.* (2019). Searching for MobileNetV3. *ICCV*, 1314–1324.
- Yosinski, J., Clune, J., Bengio, Y., & Lipson, H. (2014). How transferable are features in deep neural networks? *NeurIPS, 27*.

---

[← Módulo 5](../05_redes_neuronales/README.md) · [Índice del curso](../../README.md) · [Módulo 7 →](../07_aprendizaje_por_refuerzo/README.md)
