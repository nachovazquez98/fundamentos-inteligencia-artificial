# Módulo V · Introducción a las redes neuronales artificiales

**Duración:** 5 horas

## Unidad de competencia

> Comprender los modelos de neurona artificial, conocer las diferentes funciones de activación y dominar el entrenamiento de redes neuronales densas.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Modelos de neurona artificial
2. Funciones de activación
3. Entrenamiento de redes neuronales densas

## Síntesis conceptual

### Neurona artificial

Una neurona calcula una combinación lineal de sus entradas y le aplica una función de activación $\sigma$:

$$y = \sigma\left(\sum_{i=1}^{n} w_i x_i + b\right) = \sigma(\mathbf{w}^\top \mathbf{x} + b).$$

El perceptrón de Rosenblatt (1958) usa una función escalón y solo separa clases linealmente separables. Al apilar neuronas en capas con activaciones no lineales se obtiene el **perceptrón multicapa**, que, con una sola capa oculta suficientemente amplia, puede aproximar con precisión arbitraria cualquier función continua sobre un dominio compacto (teorema de aproximación universal; Cybenko, 1989; Hornik, 1991).

### Funciones de activación

| Función | Expresión | Uso habitual |
|---|---|---|
| Sigmoide | $1/(1+e^{-z})$ | Salida de clasificación binaria |
| Tangente hiperbólica | $\tanh(z)$ | Capas ocultas de redes recurrentes |
| ReLU | $\max(0, z)$ | Capas ocultas de redes profundas |
| Softmax | $e^{z_k}/\sum_j e^{z_j}$ | Salida de clasificación multiclase |

### Entrenamiento

1. **Propagación hacia adelante**: se calcula la salida y la pérdida (entropía cruzada para clasificación, error cuadrático para regresión).
2. **Retropropagación**: se obtiene el gradiente de la pérdida respecto a cada peso aplicando la regla de la cadena capa por capa (Rumelhart *et al.*, 1986).
3. **Actualización**: un optimizador (descenso de gradiente estocástico, Adam) ajusta los pesos con lotes de datos (*mini-batches*).

Una pasada completa por los datos de entrenamiento es una **época**.

## Prácticas resueltas

Los contenidos de este módulo se aplican en las prácticas de los módulos VI y IX.

## Material complementario

| Notebook | Contenido |
|---|---|
| [Perceptrón multicapa desde cero](complementario_perceptron_multicapa_desde_cero.ipynb) | Funciones de activación y sus derivadas; limitación del perceptrón en XOR; implementación en NumPy de la propagación hacia adelante, la retropropagación y el descenso de gradiente por mini-lotes; verificación numérica del gradiente; clasificación no lineal (*two moons*); comparación con scikit-learn; efecto de la tasa de aprendizaje |

Los notebooks complementarios no forman parte de las entregas del Diplomado. Cubren contenidos del plan de estudios oficial que no tienen práctica resuelta en este repositorio. Se publican **con sus salidas**, de modo que pueden leerse en GitHub sin ejecutarlos, y solo usan datos incluidos en las bibliotecas o generados en el propio notebook.

## Ejecución

```bash
pip install -r modulos/05_redes_neuronales/requirements.txt
```

## Consideraciones metodológicas

- Con activaciones sigmoides en redes profundas, el gradiente tiende a desvanecerse; por eso en capas ocultas se prefiere ReLU.
- La inicialización de pesos (Glorot, He) y la normalización de las entradas influyen mucho en la convergencia.

## Referencias

- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press. https://www.deeplearningbook.org/
- Cybenko, G. (1989). Approximation by superpositions of a sigmoidal function. *Mathematics of Control, Signals and Systems, 2*(4), 303–314.
- Hornik, K. (1991). Approximation capabilities of multilayer feedforward networks. *Neural Networks, 4*(2), 251–257.
- Rosenblatt, F. (1958). The perceptron: A probabilistic model for information storage and organization in the brain. *Psychological Review, 65*(6), 386–408.
- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature, 323*, 533–536.
