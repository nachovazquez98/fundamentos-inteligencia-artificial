# Módulo 3 · Algoritmos evolutivos y optimización

Los algoritmos evolutivos optimizan sin gradientes: una población de soluciones evoluciona por selección, recombinación y mutación. El módulo complementa la optimización numérica del módulo 2 con algoritmos genéticos, enjambre de partículas y evolución diferencial, comparados con un protocolo experimental común.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- implementar los cuatro algoritmos, diseñar un protocolo experimental para compararlos y elegir el adecuado según el problema.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Optimización clásica: puntos estacionarios](01_optimizacion_clasica.ipynb) | Máximos y mínimos con SymPy |
| 02 | [Funciones de prueba](02_funciones_de_prueba.ipynb) | Sphere, Rosenbrock, Rastrigin y otras |
| 03 | [Algoritmo genético binario](03_algoritmo_genetico_binario.ipynb) | El problema de las monedas |
| 04 | [Algoritmo genético continuo](04_algoritmo_genetico_continuo.ipynb) | Cuatro funciones en 2, 4 y 8 dimensiones |
| 05 | [Optimización por enjambre de partículas](05_enjambre_de_particulas.ipynb) | Mismo protocolo experimental |
| 06 | [Evolución diferencial](06_evolucion_diferencial.ipynb) | Mismo protocolo experimental |
| 07 | [Proyecto: camino más corto con un algoritmo genético](07_proyecto_camino_mas_corto.ipynb) | Grafo de 100 nodos frente a Dijkstra |

### Reportes

| Reporte | Contenido |
|---|---|
| [Introducción a los algoritmos evolutivos](reportes/01_introduccion_a_los_algoritmos_evolutivos.pdf) | Definición, componentes y pseudocódigo |
| [Introducción a los algoritmos genéticos](reportes/02_introduccion_a_los_algoritmos_geneticos.pdf) | Representación, selección, cruza y mutación |
| [Bases de la inteligencia artificial](reportes/03_bases_de_la_inteligencia_artificial.pdf) | Repaso conceptual |

Las implementaciones de este módulo también están publicadas en el repositorio [Introduccion_algoritmos_geneticos](https://github.com/nachovazquez98/Introduccion_algoritmos_geneticos).

## Conceptos clave

### Cuándo usar algoritmos evolutivos

El descenso de gradiente (Módulo 2) necesita una función diferenciable y puede quedar atrapado en mínimos locales. Los **algoritmos evolutivos** son métodos estocásticos basados en **poblaciones** que solo requieren evaluar la función objetivo. Por eso se aplican a funciones no diferenciables, discontinuas o multimodales, y a problemas combinatorios.

### Esquema común

1. Inicializar una población de soluciones candidatas.
2. Evaluar la aptitud (*fitness*) de cada individuo.
3. Seleccionar a los mejores para reproducirse.
4. Generar descendientes mediante recombinación y mutación.
5. Reemplazar la población y repetir hasta cumplir un criterio de paro.

El equilibrio entre **exploración** (diversidad) y **explotación** (refinar las mejores soluciones) es el problema central, como en el aprendizaje por refuerzo (Módulo 7).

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
pip install -r modulos/13_algoritmos_evolutivos/requirements.txt
```

## Autoevaluación

<details><summary>1. ¿Por qué se ejecuta cada algoritmo varias veces sobre la misma función?</summary>

Porque son estocásticos: dos ejecuciones con semillas distintas dan resultados distintos. Para comparar algoritmos se reporta la distribución del resultado (media, desviación estándar, mejor y peor caso) sobre varias ejecuciones, no una sola.
</details>

<details><summary>2. ¿Qué ocurre si la tasa de mutación es demasiado alta o demasiado baja?</summary>

Demasiado alta: la búsqueda se vuelve aleatoria y se destruyen las buenas soluciones. Demasiado baja: la población pierde diversidad y converge prematuramente a un óptimo local.
</details>

<details><summary>3. ¿Por qué la función de Rastrigin es difícil para los métodos de gradiente?</summary>

Porque tiene un número enorme de mínimos locales distribuidos regularmente. Un método de gradiente queda atrapado en el más cercano al punto inicial, mientras que una población distribuida puede explorar varias regiones a la vez.
</details>

<details><summary>4. ¿Por qué Dijkstra es una mejor elección que un algoritmo genético para el camino más corto en un grafo con pesos positivos?</summary>

Porque Dijkstra resuelve el problema de forma exacta y en tiempo polinomial. Un algoritmo evolutivo solo aporta valor cuando no existe un algoritmo exacto eficiente, por ejemplo con restricciones adicionales o con varios objetivos; el proyecto sirve para comparar ambos enfoques.
</details>

## Referencias

- Simon, D. (2013). *Evolutionary Optimization Algorithms*. Wiley.
- Holland, J. H. (1975). *Adaptation in Natural and Artificial Systems*. University of Michigan Press.
- Kennedy, J., & Eberhart, R. (1995). Particle swarm optimization. *ICNN*, 1942–1948.
- Storn, R., & Price, K. (1997). Differential evolution: A simple and efficient heuristic for global optimization over continuous spaces. *Journal of Global Optimization, 11*, 341–359.

---

[← Módulo 12](../12_modelos_multimodales_y_generativos/README.md) · [Índice del curso](../../README.md) · [Módulo 5 →](../14_analitica_de_datos/README.md)
