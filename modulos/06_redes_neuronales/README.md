# Módulo 7 · Redes neuronales: del perceptrón al perceptrón multicapa

Las redes neuronales se construyen aquí desde sus piezas más simples: el perceptrón, Adaline y la neurona logística, hasta el perceptrón multicapa entrenado con retropropagación. Casi todo se programa desde cero con NumPy, y el módulo termina con la transición a TensorFlow y Keras, para que nada de lo que hacen las bibliotecas de los módulos siguientes resulte una caja negra.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- implementar una red densa desde cero, derivar su retropropagación y diagnosticar su entrenamiento.
- implementar desde cero el perceptrón, Adaline y un perceptrón multicapa, explicar sus diferencias y evaluarlos con particiones y validación cruzada.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Algoritmo de aprendizaje del perceptrón](01_perceptron_compuertas_logicas.ipynb) | Neurona de McCulloch-Pitts y compuertas lógicas |
| 02 | [Perceptrón simple: OR y XOR con ruido](02_perceptron_or_y_xor.ipynb) | El límite de la separabilidad lineal |
| 03 | [Adaline: descenso de gradiente estocástico y por lotes](03_adaline_sgd_y_bgd.ipynb) | SGD frente a BGD |
| 04 | [Neurona logística para clasificación](04_neurona_logistica.ipynb) | Detección de diabetes |
| 05 | [Perceptrón multicapa desde cero](05_perceptron_multicapa_desde_cero.ipynb) | Retropropagación, verificación del gradiente y tasa de aprendizaje |
| 06 | [Retropropagación en un perceptrón multicapa configurable](06_retropropagacion_configurable.ipynb) | Número arbitrario de capas y neuronas |
| 07 | [Perceptrón multicapa sobre Iris con validación cruzada](07_mlp_iris_y_validacion.ipynb) | *Leave-one-out* y *leave-k-out* |
| 08 | [Red de funciones de base radial](08_red_de_base_radial.ipynb) | Centros con K-means y salida por mínimos cuadrados |
| 09 | [Primera red profunda en TensorFlow](09_primera_red_profunda.ipynb) | Del código propio a las bibliotecas |
| 10 | [Regresión con una red neuronal en Keras](10_regresion_con_keras.ipynb) | Rendimiento de combustible (*Auto MPG*) |

En `scripts/` hay versiones en forma de *script* del perceptrón y del perceptrón multicapa, incluida una en Keras. Los datos están en `datos/`.

### Ejercicios opcionales

Prácticas adicionales que refuerzan la ruta principal con otros conjuntos de datos y variantes de los mismos algoritmos.

| # | Notebook | Contenido |
|:---:|---|---|
| E1 | [Perceptrón aplicado a la detección de sobrepeso](ejercicio_01_perceptron_sobrepeso.ipynb) | Datos de peso y estatura |
| E2 | [Particiones de entrenamiento y prueba](ejercicio_02_particiones_de_entrenamiento.ipynb) | Variabilidad entre particiones |
| E3 | [Clasificación lineal con descenso de gradiente estocástico](ejercicio_03_sgd_clasificacion.ipynb) | Clasificador implementado como clase |
| E4 | [Red neuronal multicapa](ejercicio_04_red_neuronal_multicapa.ipynb) | XOR, círculos, lunas y grupos |
| E5 | [Perceptrón multicapa en dos dimensiones](ejercicio_05_mlp_clasificacion_binaria_2d.ipynb) | Fronteras de decisión |

### Reportes

| Reporte | Contenido |
|---|---|
| [Algoritmo del perceptrón](reportes/01_algoritmo_del_perceptron.pdf) | Modelo de McCulloch-Pitts y regla de aprendizaje |
| [Métricas de aprendizaje profundo](reportes/02_metricas_de_aprendizaje_profundo.pdf) | Métricas de clasificación y su interpretación |

## Conceptos clave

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

### Del perceptrón a Adaline

La **regla del perceptrón** (Rosenblatt, 1958) corrige los pesos solo cuando la predicción binaria es incorrecta: $\mathbf{w} \leftarrow \mathbf{w} + \eta(y - \hat y)\mathbf{x}$. Converge en un número finito de pasos si las clases son linealmente separables (teorema de convergencia), y no converge en caso contrario: por eso falla en XOR.

**Adaline** (Widrow y Hoff, 1960) minimiza el error cuadrático de la salida **lineal**, antes de la función escalón: $J(\mathbf{w}) = \frac{1}{2}\sum_i (y_i - \mathbf{w}^\top\mathbf{x}_i)^2$. Al ser una función diferenciable y convexa, permite el descenso de gradiente:

- **Por lotes (BGD):** actualiza con el gradiente de todo el conjunto; avanza con suavidad, pero cada paso es costoso.
- **Estocástico (SGD):** actualiza con un ejemplo a la vez; es ruidoso, pero mucho más rápido por época y puede escapar de mesetas.

La **neurona logística** sustituye la salida lineal por la sigmoide y el error cuadrático por la entropía cruzada, con lo que su salida se interpreta como probabilidad.

### Perceptrón multicapa

Las capas ocultas con activaciones no lineales permiten fronteras de decisión no lineales. La **retropropagación** calcula los gradientes capa por capa con la regla de la cadena: el término de error de la capa $l$ es $\delta^{(l)} = (W^{(l+1)\top}\delta^{(l+1)}) \odot \sigma'(z^{(l)})$.

### Redes de base radial

Una red de base radial tiene una capa oculta de funciones gaussianas $\phi_j(\mathbf{x}) = \exp(-\lVert\mathbf{x} - \mathbf{c}_j\rVert^2 / 2\sigma^2)$ y una salida lineal. Los centros $\mathbf{c}_j$ se obtienen con K-means y los pesos de salida, por mínimos cuadrados, sin retropropagación.

## Ejecución

```bash
pip install -r modulos/06_redes_neuronales/requirements.txt
```

## Consideraciones metodológicas

- Con activaciones sigmoides en redes profundas, el gradiente tiende a desvanecerse; por eso en capas ocultas se prefiere ReLU.
- La inicialización de pesos (Glorot, He) y la normalización de las entradas influyen mucho en la convergencia.

## Autoevaluación

<details><summary>1. ¿Por qué se necesitan activaciones no lineales en las capas ocultas?</summary>

Porque una composición de transformaciones lineales es lineal: sin no linealidades, una red de muchas capas equivale a una sola capa lineal.
</details>

<details><summary>2. ¿Para qué sirve la verificación numérica del gradiente?</summary>

Para comprobar que la retropropagación está bien implementada, comparándola con una aproximación por diferencias finitas. Un error relativo pequeño (menor que $10^{-6}$) indica que es correcta.
</details>

<details><summary>3. ¿Qué ocurre con una tasa de aprendizaje demasiado alta?</summary>

La pérdida oscila o diverge, porque cada actualización sobrepasa el mínimo.
</details>

<details><summary>4. ¿Por qué la salida sigmoide se combina con la entropía cruzada?</summary>

Porque su gradiente respecto a la preactivación se simplifica a $\hat y - y$, lo que evita la saturación del gradiente que produciría el error cuadrático.
</details>

<details><summary>5. ¿Cuál es la diferencia esencial entre la regla del perceptrón y la de Adaline?</summary>

El perceptrón actualiza con el error de la salida **binaria** (después del escalón) y solo cuando se equivoca. Adaline actualiza con el error de la salida **continua** (antes del escalón), lo que define una función de costo diferenciable y permite usar descenso de gradiente incluso cuando las clases no son separables.
</details>

<details><summary>6. ¿Por qué un perceptrón simple no puede resolver XOR?</summary>

Porque su frontera de decisión es un hiperplano. Los puntos de XOR no pueden separarse con una sola recta: (0,1) y (1,0) quedan en diagonales opuestas respecto a (0,0) y (1,1).
</details>

<details><summary>7. ¿Cuándo conviene SGD y cuándo BGD?</summary>

BGD es adecuado para conjuntos pequeños, donde el gradiente exacto es barato y la convergencia es suave. SGD, o su variante por mini-lotes, se prefiere con conjuntos grandes, porque cada actualización es barata y el ruido ayuda a escapar de mesetas y mínimos poco profundos.
</details>

<details><summary>8. ¿Qué ventaja tiene la validación leave-one-out y cuál es su costo?</summary>

Usa casi todos los datos para entrenar en cada iteración, por lo que su estimación del error tiene poco sesgo; es útil con conjuntos pequeños como Iris. Su costo es entrenar $n$ modelos, y su estimación puede tener varianza alta.
</details>

<details><summary>9. ¿Por qué una red de base radial no necesita retropropagación?</summary>

Porque separa el entrenamiento en dos etapas: los centros se fijan de forma no supervisada (K-means) y, con ellos fijos, la salida es lineal en los pesos, por lo que estos se obtienen resolviendo un problema de mínimos cuadrados.
</details>

## Referencias

- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press. https://www.deeplearningbook.org/
- Cybenko, G. (1989). Approximation by superpositions of a sigmoidal function. *Mathematics of Control, Signals and Systems, 2*(4), 303–314.
- Hornik, K. (1991). Approximation capabilities of multilayer feedforward networks. *Neural Networks, 4*(2), 251–257.
- Rosenblatt, F. (1958). The perceptron: A probabilistic model for information storage and organization in the brain. *Psychological Review, 65*(6), 386–408.
- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature, 323*, 533–536.
- Widrow, B., & Hoff, M. E. (1960). Adaptive switching circuits. *IRE WESCON Convention Record, 4*, 96–104.
- Haykin, S. (2009). *Neural Networks and Learning Machines* (3.ª ed.). Pearson.
- Broomhead, D. S., & Lowe, D. (1988). Multivariable functional interpolation and adaptive networks. *Complex Systems, 2*, 321–355.

---

[← Módulo 6](../05_aprendizaje_de_maquina/README.md) · [Índice del curso](../../README.md) · [Módulo 8 →](../07_redes_convolucionales_y_vision/README.md)
