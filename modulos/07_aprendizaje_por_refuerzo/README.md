# Módulo VII · Aprendizaje por refuerzo

**Duración:** 10 horas

## Unidad de competencia

> Dominar los fundamentos básicos del aprendizaje por refuerzo, aplicar el enfoque de optimización, implementar el Q-Learning y el Deep Q-Learning, y conocer las aplicaciones y el panorama actual del Aprendizaje por Refuerzo.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Fundamentos básicos del aprendizaje por refuerzo
2. Enfoque de optimización
3. Q-Learning
4. Deep Q-Learning
5. Aplicaciones y panorama del aprendizaje por refuerzo

## Síntesis conceptual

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

## Prácticas resueltas

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Q-Learning en un laberinto](01_q_learning_laberinto.ipynb) | Implementación tabular de Q-Learning, prueba de generalización en un laberinto distinto y restricción de energía |
| 02 | [Deep Q-Learning en ambientes de Atari](02_deep_q_learning_atari.ipynb) | DQN convolucional con memoria de repetición en *Donkey Kong* y *Ms. Pac-Man* (Gymnasium); grabación de episodios |

![Curva de aprendizaje del agente DQN](img/curva_aprendizaje_dqn.png)

*Figura 1. Recompensa por episodio del agente DQN en* Donkey Kong. *La alta varianza entre episodios es característica de este método.*

## Ejecución

```bash
pip install -r modulos/07_aprendizaje_por_refuerzo/requirements.txt
```

La práctica 01 se ejecuta en CPU. La 02 requiere GPU y entrenamientos largos; para pruebas se recomienda reducir el número de episodios.

## Consideraciones metodológicas

- El diseño de la función de recompensa determina el comportamiento aprendido: el agente optimiza la señal que se le da, no la intención de quien la diseñó.
- El decaimiento de $\varepsilon$ debe permitir suficiente exploración antes de pasar a explotar.
- Los resultados de referencia en Atari se obtienen con decenas de millones de pasos; los entrenamientos breves solo ilustran la tendencia.

## Referencias

- Sutton, R. S., & Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2.ª ed.). MIT Press. http://incompleteideas.net/book/the-book-2nd.html
- Watkins, C. J. C. H., & Dayan, P. (1992). Q-learning. *Machine Learning, 8*, 279–292.
- Mnih, V., *et al.* (2015). Human-level control through deep reinforcement learning. *Nature, 518*, 529–533.
- Towers, M., *et al.* (2024). Gymnasium: A standard interface for reinforcement learning environments. *arXiv:2407.17032*.
