# Módulo 9 · Aprendizaje por refuerzo

El aprendizaje por refuerzo cambia la pregunta: en lugar de aprender de ejemplos etiquetados, un agente aprende de las consecuencias de sus acciones. Se parte del Q-Learning tabular en un laberinto y se llega a una red convolucional que juega videojuegos de Atari, con lo que se conectan los agentes del módulo 5 y las redes convolucionales del módulo 8.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- formular un problema como proceso de decisión de Markov e implementar Q-Learning y Deep Q-Learning.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Q-Learning en un laberinto](01_q_learning_laberinto.ipynb) | Generalización y recurso limitado |
| 02 | [Deep Q-Learning en Atari](02_deep_q_learning_atari.ipynb) | *Donkey Kong* y *Ms. Pac-Man* |

## Conceptos clave

### Formulación

El problema se modela como un **proceso de decisión de Markov** $(S, A, P, R, \gamma)$. En cada instante, el agente observa un estado $s_t$, elige una acción $a_t$, recibe una recompensa $r_{t+1}$ y pasa a $s_{t+1}$. Su objetivo es encontrar una política $\pi(a \mid s)$ que maximice el retorno descontado

$$G_t = \sum_{k=0}^{\infty} \gamma^k r_{t+k+1}, \qquad 0 \le \gamma < 1.$$

### Q-Learning

La función de valor acción-estado $Q(s,a)$ estima el retorno esperado al tomar $a$ en $s$ y seguir después la política óptima. Q-Learning (Watkins y Dayan, 1992) la aprende sin conocer el modelo del ambiente, con la actualización

$$Q(s,a) \leftarrow Q(s,a) + \alpha \left[ r + \gamma \max_{a'} Q(s',a') - Q(s,a) \right].$$

Para equilibrar **exploración** y **explotación** se usa una política $\varepsilon$-*greedy*: con probabilidad $\varepsilon$ se elige una acción aleatoria, y $\varepsilon$ decrece durante el entrenamiento.

### Deep Q-Learning

Cuando el espacio de estados es demasiado grande para una tabla, como los fotogramas de un videojuego, $Q(s,a)$ se aproxima con una red neuronal convolucional. Mnih *et al.* (2015) estabilizaron este entrenamiento con dos técnicas:

- **Memoria de repetición** (*experience replay*): las transiciones se almacenan y se muestrean al azar, lo que rompe la correlación temporal.
- **Red objetivo**: una copia de la red, actualizada con menor frecuencia, calcula el término $\max_{a'} Q(s',a')$.

## Ejecución

```bash
pip install -r modulos/08_aprendizaje_por_refuerzo/requirements.txt
```

El notebook 01 se ejecuta en CPU; el 02 requiere GPU y entrenamientos largos; para pruebas se recomienda reducir el número de episodios.

## Consideraciones metodológicas

- El diseño de la función de recompensa determina el comportamiento aprendido: el agente optimiza la señal que se le da, no la intención de quien la diseñó.
- El decaimiento de $\varepsilon$ debe permitir suficiente exploración antes de pasar a explotar.
- Los resultados de referencia en Atari se obtienen con decenas de millones de pasos; los entrenamientos breves solo ilustran la tendencia.

## Autoevaluación

<details><summary>1. ¿Qué representa el factor de descuento γ?</summary>

El peso relativo de las recompensas futuras frente a las inmediatas. Con γ cercano a 1, el agente planifica a largo plazo; con γ cercano a 0, se vuelve miope.
</details>

<details><summary>2. ¿Por qué se necesita exploración?</summary>

Porque sin ella el agente solo repite las acciones que ya conoce y puede no descubrir nunca otras mejores.
</details>

<details><summary>3. ¿Para qué sirve la memoria de repetición en DQN?</summary>

Para entrenar con muestras aleatorias de experiencias pasadas, lo que rompe la correlación entre transiciones consecutivas y estabiliza el aprendizaje.
</details>

<details><summary>4. ¿Por qué Q-Learning tabular no generaliza a un laberinto nuevo?</summary>

Porque aprende un valor por cada par estado–acción del laberinto específico; en otro laberinto, los mismos estados tienen consecuencias distintas.
</details>

## Referencias

- Sutton, R. S., & Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2.ª ed.). MIT Press. http://incompleteideas.net/book/the-book-2nd.html
- Watkins, C. J. C. H., & Dayan, P. (1992). Q-learning. *Machine Learning, 8*, 279–292.
- Mnih, V., *et al.* (2015). Human-level control through deep reinforcement learning. *Nature, 518*, 529–533.
- Towers, M., *et al.* (2024). Gymnasium: A standard interface for reinforcement learning environments. *arXiv:2407.17032*.

---

[← Módulo 8](../07_redes_convolucionales_y_vision/README.md) · [Índice del curso](../../README.md) · [Módulo 10 →](../09_procesamiento_de_lenguaje_natural/README.md)
