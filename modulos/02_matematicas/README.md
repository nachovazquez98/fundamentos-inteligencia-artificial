# Módulo II · Temas esenciales de matemáticas

**Duración:** 10 horas

## Unidad de competencia

> Comprender la notación Sigma, manejar funciones y conjuntos, aplicar el Cálculo Diferencial Multivariable, utilizar conceptos de Álgebra Lineal y realizar Optimización numérica.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Notación sigma
2. Funciones y conjuntos
3. Cálculo diferencial multivariable
4. Álgebra lineal
5. Optimización numérica

## Síntesis conceptual

Casi todo el aprendizaje automático consiste en resolver un problema de optimización: dado un modelo $f(x;\theta)$ con parámetros $\theta$, se buscan los valores que minimizan una función de pérdida $L(\theta)$ calculada sobre los datos.

- El **álgebra lineal** da la representación: los datos son matrices, los parámetros son vectores y matrices, y una capa de una red neuronal es una transformación lineal seguida de una función no lineal.
- El **cálculo multivariable** da la herramienta: el gradiente $\nabla L(\theta)$ apunta en la dirección de mayor crecimiento de la pérdida.
- La **optimización numérica** da el procedimiento. El descenso de gradiente actualiza iterativamente

$$\theta_{t+1} = \theta_t - \eta \, \nabla L(\theta_t),$$

donde $\eta$ es la tasa de aprendizaje. Si $\eta$ es demasiado grande, el método diverge; si es demasiado pequeña, converge con lentitud.

Este mismo esquema, aplicado a millones de parámetros y con gradientes calculados por retropropagación, es el que entrena las redes de los módulos V a XII.

## Prácticas resueltas

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Optimización numérica: proyección poblacional](01_optimizacion_numerica.ipynb) | Formulación de la función de error, cálculo del gradiente y ajuste de un modelo de crecimiento por descenso de gradiente |

*Pendiente:* notebook de repaso de conjuntos, funciones, vectores, matrices y probabilidad (véase [HOJA_DE_RUTA.md](../../HOJA_DE_RUTA.md)).

## Ejecución

```bash
pip install -r modulos/02_matematicas/requirements.txt
```

## Consideraciones metodológicas

- Antes de optimizar conviene escalar las variables: si sus magnitudes son muy distintas, la superficie de error queda mal condicionada y el descenso de gradiente se vuelve lento o inestable.
- La convergencia se verifica graficando la pérdida contra el número de iteraciones.
- El gradiente analítico puede validarse con una aproximación por diferencias finitas.

## Referencias

- Deisenroth, M. P., Faisal, A. A., & Ong, C. S. (2020). *Mathematics for Machine Learning*. Cambridge University Press. https://mml-book.github.io/
- Nocedal, J., & Wright, S. J. (2006). *Numerical Optimization* (2.ª ed.). Springer.
- Boyd, S., & Vandenberghe, L. (2004). *Convex Optimization*. Cambridge University Press.
