# Módulo 2 · Matemáticas para la inteligencia artificial

Casi todo el aprendizaje automático se reduce a representar datos como matrices y a minimizar una función de error. Este módulo reúne el álgebra lineal, el cálculo multivariable y la optimización, tanto analítica como numérica, que se usan en el resto del curso, y los aplica a un problema real de ajuste de curvas.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- traducir expresiones con notación sigma a código vectorizado, interpretar matrices como transformaciones, calcular gradientes y elegir un método de optimización.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Álgebra lineal, cálculo multivariable y optimización](01_algebra_lineal_calculo_y_optimizacion.ipynb) | Notación sigma, matrices, eigenvalores, gradiente, hessiana y cuatro optimizadores |
| 02 | [Optimización clásica: puntos estacionarios](02_optimizacion_clasica.ipynb) | Máximos y mínimos analíticos con SymPy |
| 03 | [Optimización numérica: proyección poblacional](03_optimizacion_proyeccion_poblacional.ipynb) | Ajuste de un modelo logístico por descenso de gradiente |

## Conceptos clave

Casi todo el aprendizaje automático consiste en resolver un problema de optimización: dado un modelo $f(x;\theta)$ con parámetros $\theta$, se buscan los valores que minimizan una función de pérdida $L(\theta)$ calculada sobre los datos.

- El **álgebra lineal** da la representación: los datos son matrices, los parámetros son vectores y matrices, y una capa de una red neuronal es una transformación lineal seguida de una función no lineal.
- El **cálculo multivariable** da la herramienta: el gradiente $\nabla L(\theta)$ apunta en la dirección de mayor crecimiento de la pérdida.
- La **optimización numérica** da el procedimiento. El descenso de gradiente actualiza iterativamente

$$\theta_{t+1} = \theta_t - \eta \, \nabla L(\theta_t),$$

donde $\eta$ es la tasa de aprendizaje. Si $\eta$ es demasiado grande, el método diverge; si es demasiado pequeña, converge con lentitud.

Este mismo esquema, aplicado a millones de parámetros y con gradientes calculados por retropropagación, es el que entrena las redes de los módulos 6 a 13.

## Ejecución

```bash
pip install -r modulos/02_matematicas_para_ia/requirements.txt
```

## Consideraciones metodológicas

- Antes de optimizar conviene escalar las variables: si sus magnitudes son muy distintas, la superficie de error queda mal condicionada y el descenso de gradiente se vuelve lento o inestable.
- La convergencia se verifica graficando la pérdida contra el número de iteraciones.
- El gradiente analítico puede validarse con una aproximación por diferencias finitas.

## Autoevaluación

<details><summary>1. ¿Qué indica un determinante igual a cero?</summary>

Que la transformación colapsa el espacio a una dimensión menor: la matriz no es invertible y el sistema $A\mathbf{x} = \mathbf{b}$ no tiene solución única.
</details>

<details><summary>2. ¿Qué representan los eigenvectores de una matriz de covarianza?</summary>

Las direcciones de máxima varianza de los datos; sus eigenvalores son la varianza en cada dirección. Es la base del PCA.
</details>

<details><summary>3. ¿Por qué el descenso de gradiente es lento en un problema mal condicionado?</summary>

Porque la curvatura difiere mucho entre direcciones: una tasa de aprendizaje estable en la dirección pronunciada avanza muy poco en la plana. El momento y los métodos de segundo orden compensan esa diferencia.
</details>

<details><summary>4. ¿Por qué no se usa el método de Newton para entrenar redes neuronales grandes?</summary>

Porque requiere calcular e invertir la hessiana, de tamaño $n \times n$ en el número de parámetros, lo que es inviable con millones de parámetros.
</details>

## Referencias

- Deisenroth, M. P., Faisal, A. A., & Ong, C. S. (2020). *Mathematics for Machine Learning*. Cambridge University Press. https://mml-book.github.io/
- Nocedal, J., & Wright, S. J. (2006). *Numerical Optimization* (2.ª ed.). Springer.
- Boyd, S., & Vandenberghe, L. (2004). *Convex Optimization*. Cambridge University Press.

---

[← Módulo 1](../01_fundamentos_de_python/README.md) · [Índice del curso](../../README.md) · [Módulo 4 →](../03_datos_y_estadistica/README.md)
