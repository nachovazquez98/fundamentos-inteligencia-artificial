# Hoja de ruta

Estado del material respecto al plan de estudios oficial y trabajo pendiente.

## Estado por módulo

| Módulo | Guía de estudio | Prácticas resueltas | Pendiente |
|---|:---:|:---:|---|
| I · Temas de Python | Completa | 2 | Práctica de clases y visualización con Matplotlib |
| II · Matemáticas | Completa | 1 | Práctica de álgebra lineal y cálculo multivariable |
| III · Introducción a la IA | Completa | — | No aplica (módulo conceptual) |
| IV · Aprendizaje de máquina | Completa | 0 | Solución propia del caso Titanic; práctica de K-means y agrupamiento jerárquico |
| V · Redes neuronales | Completa | 0 | Perceptrón multicapa implementado con NumPy |
| VI · Redes convolucionales | Completa | 1 | Autoencoder convolucional (Simpsons); transferencia de aprendizaje |
| VII · Aprendizaje por refuerzo | Completa | 2 | — |
| VIII · PLN | Completa | 2 | Práctica de word2vec y GloVe |
| IX · Redes recurrentes | Completa | 4 | Clasificación de texto con RNN; simplificar las prácticas 02 y 03 |
| X · Transformadores | Completa | 0 | Tokenización comparada; Transformer para clasificación; traducción con Transformer |
| XI · Grandes modelos de lenguaje | Completa | 2 | Práctica de ingeniería de *prompts* con salidas estructuradas |
| XII · Arquitecturas multimodales | Completa | 2 | Práctica con CLIP |

## Pendientes generales

- [ ] Ejecutar todos los notebooks en un entorno limpio y verificar que se reproducen.
- [ ] Agregar al inicio de cada notebook un enlace para abrirlo en Colab.
- [ ] Confirmar con los instructores la autoría del material listado en la sección 3 de [CREDITOS.md](CREDITOS.md).
- [ ] Revisar que los identificadores de los modelos de la API de Gemini sigan vigentes.

## Lineamientos para el material nuevo

1. **Autoría.** El material del Diplomado (presentaciones, apuntes, enunciados y notebooks de clase) no se reproduce. Las prácticas nuevas son soluciones propias y citan el ejercicio de origen en su encabezado.
2. **Estructura.** Cada notebook incluye título, módulo, objetivo, datos y autoría, y sigue la secuencia intuición → formulación → implementación → resultados → discusión.
3. **Credenciales.** Las llaves de API se leen con `os.environ[...]` y nunca se escriben en el código.
4. **Datos personales.** No se publican imágenes de terceros ni salidas que contengan datos sensibles.
5. **Datos.** Los conjuntos de datos se descargan desde el notebook o se documentan en [datos/FUENTES.md](datos/FUENTES.md).
