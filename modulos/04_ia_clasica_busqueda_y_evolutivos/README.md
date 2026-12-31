# Módulo 5 · IA clásica: agentes, búsqueda y algoritmos evolutivos

La inteligencia artificial clásica resuelve problemas buscando en un espacio de posibilidades. Este módulo presenta la idea de agente racional y los algoritmos de búsqueda en espacios de estados (anchura, costo uniforme y A*). Después la extiende a la búsqueda en espacios de soluciones con algoritmos evolutivos (genéticos, enjambre de partículas y evolución diferencial), que optimizan sin necesidad de gradientes.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- definir la inteligencia artificial, situar sus etapas históricas y describir un agente con el esquema PEAS.
- describir un agente con el esquema PEAS y clasificar su ambiente.
- formular un problema como espacio de estados.
- elegir una estrategia de búsqueda según sus propiedades y demostrar la admisibilidad de una heurística.
- implementar los cuatro algoritmos, diseñar un protocolo experimental para compararlos y elegir el adecuado según el problema.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Agentes racionales y búsqueda en espacios de estados](01_agentes_y_busqueda.ipynb) | PEAS, BFS, costo uniforme y A* |
| 02 | [Funciones de prueba para optimización](02_funciones_de_prueba.ipynb) | Sphere, Rosenbrock, Rastrigin y otras |
| 03 | [Algoritmo genético binario](03_algoritmo_genetico_binario.ipynb) | El problema de las monedas |
| 04 | [Algoritmo genético continuo](04_algoritmo_genetico_continuo.ipynb) | Cuatro funciones en 2, 4 y 8 dimensiones |
| 05 | [Optimización por enjambre de partículas](05_enjambre_de_particulas.ipynb) | Mismo protocolo experimental |
| 06 | [Evolución diferencial](06_evolucion_diferencial.ipynb) | Mismo protocolo experimental |
| 07 | [Camino más corto con un algoritmo genético](07_camino_mas_corto_con_algoritmo_genetico.ipynb) | Grafo de 100 nodos frente a Dijkstra |

### Reportes

| Reporte | Contenido |
|---|---|
| [Evaluación de sistemas inteligentes](reportes/01_evaluacion_de_sistemas_inteligentes.pdf) | Prueba de sistemas inteligentes en línea y análisis de su tipo de agente y ambiente |
| [Bases de la inteligencia artificial](reportes/02_bases_de_la_inteligencia_artificial.pdf) | Repaso conceptual |
| [Introducción a los algoritmos evolutivos](reportes/03_introduccion_a_los_algoritmos_evolutivos.pdf) | Definición, componentes y pseudocódigo |
| [Introducción a los algoritmos genéticos](reportes/04_introduccion_a_los_algoritmos_geneticos.pdf) | Representación, selección, cruza y mutación |

Las implementaciones evolutivas también están publicadas en el repositorio [Introduccion_algoritmos_geneticos](https://github.com/nachovazquez98/Introduccion_algoritmos_geneticos).

## Conceptos clave

### Concepto

Russell y Norvig (2021) agrupan las definiciones de inteligencia artificial en dos ejes: si se busca **pensar** o **actuar**, y si el criterio de éxito es **imitar al ser humano** o **actuar racionalmente**. El enfoque dominante hoy es el del *agente racional*: un sistema que percibe su entorno y elige las acciones que maximizan una medida de desempeño.

### Etapas históricas

| Periodo | Hitos |
|---|---|
| 1943–1956 | Neurona de McCulloch y Pitts (1943); prueba de Turing (1950); propuesta del taller de Dartmouth (1955), donde se acuña el término, y su celebración (1956) |
| 1956–1974 | Razonamiento simbólico y búsqueda; perceptrón de Rosenblatt (1958) |
| 1974–1980 | Primer "invierno" de la IA, por limitaciones de cómputo y de los modelos |
| 1980–1987 | Sistemas expertos; retropropagación (Rumelhart, Hinton y Williams, 1986) |
| 1987–1993 | Segundo "invierno", tras el declive comercial de los sistemas expertos |
| 1993–2011 | Aprendizaje estadístico: máquinas de soporte vectorial, métodos de ensamble |
| 2012– | Aprendizaje profundo: AlexNet (2012), Transformer (2017), grandes modelos de lenguaje y modelos generativos |

### Conceptos básicos

- **IA simbólica**: el conocimiento se representa con reglas explícitas.
- **IA conexionista o subsimbólica**: el conocimiento se aprende a partir de datos con modelos parametrizados.
- **Aprendizaje automático**: rama de la IA que estudia algoritmos que mejoran su desempeño con la experiencia.
- **Aprendizaje profundo**: aprendizaje automático con redes neuronales de muchas capas.

### Agentes y ambientes

Un agente percibe su ambiente mediante sensores y actúa sobre él mediante actuadores. La **función del agente** asigna una acción a cada secuencia de percepciones, y el **programa del agente** la implementa. Russell y Norvig distinguen cuatro diseños de complejidad creciente:

| Tipo de agente | Decide con base en | Ejemplo |
|---|---|---|
| Reactivo simple | La percepción actual, mediante reglas condición–acción | Aspiradora que limpia si detecta suciedad |
| Reactivo basado en modelos | Un estado interno que resume la historia | Aspiradora que recuerda qué celdas ya limpió |
| Basado en objetivos | Las consecuencias futuras de sus acciones respecto a una meta | Robot que planifica una ruta |
| Basado en utilidad | Una medida de qué tan deseable es cada estado | Vehículo autónomo que equilibra tiempo, seguridad y consumo |

Los ambientes se caracterizan por ser total o parcialmente observables, deterministas o estocásticos, episódicos o secuenciales, estáticos o dinámicos, discretos o continuos, y de uno o varios agentes. Esta clasificación determina qué técnica es adecuada: la búsqueda clásica supone ambientes observables y deterministas; el aprendizaje por refuerzo (Módulo 8), ambientes estocásticos con dinámica desconocida.

### Búsqueda

Un problema de búsqueda se define por un estado inicial, las acciones disponibles, un modelo de transición, una prueba de meta y una función de costo. Las estrategias se comparan con cuatro criterios: **completitud** (si encuentra solución cuando existe), **optimalidad**, **complejidad temporal** y **complejidad espacial**.

| Estrategia | Completa | Óptima | Memoria |
|---|:---:|:---:|---|
| Anchura | Sí | Con costos unitarios | $O(b^d)$ |
| Profundidad | No (en espacios infinitos) | No | $O(bm)$ |
| Costo uniforme | Sí | Sí | $O(b^{1 + C^*/\varepsilon})$ |
| A* con heurística admisible | Sí | Sí | Exponencial en el peor caso |

donde $b$ es el factor de ramificación, $d$ la profundidad de la solución más superficial, $m$ la profundidad máxima y $C^*$ el costo óptimo.

### Cuándo usar algoritmos evolutivos

El descenso de gradiente (Módulo 2) necesita una función diferenciable y puede quedar atrapado en mínimos locales. Los **algoritmos evolutivos** son métodos estocásticos basados en **poblaciones** que solo requieren evaluar la función objetivo. Por eso se aplican a funciones no diferenciables, discontinuas o multimodales, y a problemas combinatorios.

### Esquema común

1. Inicializar una población de soluciones candidatas.
2. Evaluar la aptitud (*fitness*) de cada individuo.
3. Seleccionar a los mejores para reproducirse.
4. Generar descendientes mediante recombinación y mutación.
5. Reemplazar la población y repetir hasta cumplir un criterio de paro.

El equilibrio entre **exploración** (diversidad) y **explotación** (refinar las mejores soluciones) es el problema central, como en el aprendizaje por refuerzo (Módulo 8).

| Algoritmo | Representación | Operador característico |
|---|---|---|
| Genético binario | Cadenas de bits | Cruza de un punto y mutación por inversión de bits |
| Genético continuo | Vectores reales | Cruza aritmética y mutación gaussiana |
| Enjambre de partículas (PSO) | Posición y velocidad | $\mathbf{v} \leftarrow \omega\mathbf{v} + c_1 r_1(\mathbf{p}_{\text{mejor}} - \mathbf{x}) + c_2 r_2(\mathbf{g}_{\text{mejor}} - \mathbf{x})$ |
| Evolución diferencial | Vectores reales | Mutación por diferencias: $\mathbf{v} = \mathbf{x}_{r_1} + F(\mathbf{x}_{r_2} - \mathbf{x}_{r_3})$ |

### Funciones de prueba

Las funciones Sphere (unimodal y convexa), Rosenbrock (valle estrecho y curvo), Rastrigin (muy multimodal) y Quartic (con ruido) permiten comparar algoritmos en condiciones controladas y con distintas dimensiones.

## Ejecución

```bash
pip install -r modulos/04_ia_clasica_busqueda_y_evolutivos/requirements.txt
```

## Ejercicios propuestos

1. **Agente reactivo para el mundo de la aspiradora.** Programe un agente reactivo simple para un mundo de dos celdas y compárelo con un agente basado en modelos, midiendo el desempeño como celdas limpias por unidad de tiempo.
2. **Búsqueda no informada.** Formule como espacio de estados un rompecabezas deslizante de 8 piezas y resuélvalo con búsqueda en anchura y en profundidad limitada; compare los estados expandidos.
3. **Búsqueda informada.** Resuelva el mismo rompecabezas con A* usando como heurísticas el número de piezas fuera de lugar y la distancia de Manhattan, y explique cuál domina a la otra.

## Autoevaluación

<details><summary>1. ¿Qué es un agente racional?</summary>

Un sistema que, para cada secuencia de percepciones, elige la acción que maximiza el valor esperado de su medida de desempeño, dado su conocimiento.
</details>

<details><summary>2. ¿Qué diferencia a la IA simbólica de la conexionista?</summary>

La simbólica representa el conocimiento con reglas y símbolos explícitos; la conexionista lo aprende de los datos en los parámetros de modelos como las redes neuronales.
</details>

<details><summary>3. ¿Qué causó los inviernos de la IA?</summary>

Expectativas que superaron lo que la tecnología podía cumplir: limitaciones de cómputo, de datos y de los modelos, seguidas de recortes de financiamiento.
</details>

<details><summary>4. ¿Por qué BFS no siempre encuentra el camino de menor costo?</summary>

Porque minimiza el número de pasos, no el costo acumulado. Con costos distintos por acción, el costo uniforme o A* sí garantizan el óptimo.
</details>

<details><summary>5. ¿Por qué un agente reactivo simple puede quedar atrapado en ciclos infinitos?</summary>

Porque decide solo con la percepción actual. Si dos situaciones distintas producen la misma percepción, aplica la misma regla en ambas y puede repetir indefinidamente la misma secuencia de acciones. Un estado interno (agente basado en modelos) o la aleatorización de las acciones rompen el ciclo.
</details>

<details><summary>6. ¿En qué condiciones la búsqueda en anchura es óptima?</summary>

Cuando todas las acciones tienen el mismo costo, ya que encuentra primero la solución con menos pasos. Con costos distintos, la solución más corta no es necesariamente la más barata; el costo uniforme sí es óptimo en ese caso.
</details>

<details><summary>7. ¿Qué significa que una heurística sea admisible y por qué importa?</summary>

Que nunca sobreestima el costo real hasta la meta: $h(n) \le h^*(n)$. Con una heurística admisible, A* (en búsqueda en árbol) garantiza encontrar la solución óptima. La distancia de Manhattan es admisible en el rompecabezas deslizante porque cada pieza necesita al menos esa cantidad de movimientos.
</details>

<details><summary>8. ¿Por qué la búsqueda en profundidad usa mucha menos memoria que la búsqueda en anchura?</summary>

Porque solo almacena el camino actual y los hermanos no explorados de cada nodo en ese camino, lo que requiere $O(bm)$ memoria. La búsqueda en anchura debe guardar toda la frontera, cuyo tamaño crece como $O(b^d)$.
</details>

<details><summary>9. ¿Por qué se ejecuta cada algoritmo varias veces sobre la misma función?</summary>

Porque son estocásticos: dos ejecuciones con semillas distintas dan resultados distintos. Para comparar algoritmos se reporta la distribución del resultado (media, desviación estándar, mejor y peor caso) sobre varias ejecuciones, no una sola.
</details>

<details><summary>10. ¿Qué ocurre si la tasa de mutación es demasiado alta o demasiado baja?</summary>

Demasiado alta: la búsqueda se vuelve aleatoria y se destruyen las buenas soluciones. Demasiado baja: la población pierde diversidad y converge prematuramente a un óptimo local.
</details>

<details><summary>11. ¿Por qué la función de Rastrigin es difícil para los métodos de gradiente?</summary>

Porque tiene un número enorme de mínimos locales distribuidos regularmente. Un método de gradiente queda atrapado en el más cercano al punto inicial, mientras que una población distribuida puede explorar varias regiones a la vez.
</details>

<details><summary>12. ¿Por qué Dijkstra es una mejor elección que un algoritmo genético para el camino más corto en un grafo con pesos positivos?</summary>

Porque Dijkstra resuelve el problema de forma exacta y en tiempo polinomial. Un algoritmo evolutivo solo aporta valor cuando no existe un algoritmo exacto eficiente, por ejemplo con restricciones adicionales o con varios objetivos; el proyecto sirve para comparar ambos enfoques.
</details>

## Referencias

- Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4.ª ed.). Pearson.
- Turing, A. M. (1950). Computing machinery and intelligence. *Mind, 59*(236), 433–460.
- McCarthy, J., Minsky, M. L., Rochester, N., & Shannon, C. E. (1955). *A proposal for the Dartmouth summer research project on artificial intelligence*.
- McCulloch, W. S., & Pitts, W. (1943). A logical calculus of the ideas immanent in nervous activity. *Bulletin of Mathematical Biophysics, 5*, 115–133.
- Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4.ª ed.), caps. 2 a 4. Pearson.
- Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. *IEEE Transactions on Systems Science and Cybernetics, 4*(2), 100–107.
- Simon, D. (2013). *Evolutionary Optimization Algorithms*. Wiley.
- Holland, J. H. (1975). *Adaptation in Natural and Artificial Systems*. University of Michigan Press.
- Kennedy, J., & Eberhart, R. (1995). Particle swarm optimization. *ICNN*, 1942–1948.
- Storn, R., & Price, K. (1997). Differential evolution: A simple and efficient heuristic for global optimization over continuous spaces. *Journal of Global Optimization, 11*, 341–359.

---

[← Módulo 4](../03_datos_y_estadistica/README.md) · [Índice del curso](../../README.md) · [Módulo 6 →](../05_aprendizaje_de_maquina/README.md)
