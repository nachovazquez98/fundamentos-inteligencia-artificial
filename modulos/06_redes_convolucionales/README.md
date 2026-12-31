# Módulo VI · Redes neuronales convolucionales

**Duración:** 20 horas

## Unidad de competencia

> Comprender el modelo jerárquico de la visión, dominar las operaciones básicas en redes neuronales convolucionales incluyendo la convolución, correlación cruzada, padding, stride y submuestreo (pooling), conocer las arquitecturas de redes neuronales convolucionales como LeNet5, AlexNet, VGG16, VGG19, ResNet y DenseNet, aplicar estas redes en diversas tareas como la clasificación de imágenes, extracción de características, segmentación semántica, detección de profundidad y la red YOLO, y finalmente, entender la explicabilidad en redes convolucionales.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Modelo jerárquico de la visión
2. Operaciones básicas: convolución y correlación cruzada; *padding* y *stride*; submuestreo (*pooling*)
3. Arquitecturas LeNet-5, AlexNet, VGG16 y VGG19
4. Conexiones residuales: ResNet y DenseNet
5. Aplicaciones: clasificación de imágenes, extracción de características, segmentación semántica, detección de profundidad y YOLO
6. Explicabilidad en redes convolucionales

## Síntesis conceptual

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

## Prácticas resueltas

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Clasificación de letras manuscritas (EMNIST)](01_emnist_letras.ipynb) | Carga de EMNIST *letters*, normalización, CNN con capas convolucionales, *max pooling* y *dropout*; evaluación sobre 26 clases |

*Pendientes:* autoencoder convolucional y transferencia de aprendizaje (véase [HOJA_DE_RUTA.md](../../HOJA_DE_RUTA.md)).

## Ejecución

```bash
pip install -r modulos/06_redes_convolucionales/requirements.txt
```

Se recomienda GPU.

## Consideraciones metodológicas

- Los píxeles se normalizan al intervalo [0, 1].
- Las imágenes de EMNIST vienen transpuestas respecto a MNIST, y las etiquetas de *letters* van de 1 a 26.
- La curva de pérdida de validación permite detectar el sobreajuste; el *dropout*, el aumento de datos y la detención temprana lo mitigan.

## Referencias

- LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE, 86*(11), 2278–2324.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems, 25*.
- Simonyan, K., & Zisserman, A. (2015). Very deep convolutional networks for large-scale image recognition. *ICLR*.
- He, K., Zhang, X., Ren, S., & Sun, J. (2016). Deep residual learning for image recognition. *CVPR*, 770–778.
- Cohen, G., Afshar, S., Tapson, J., & van Schaik, A. (2017). EMNIST: An extension of MNIST to handwritten letters. *arXiv:1702.05373*.
