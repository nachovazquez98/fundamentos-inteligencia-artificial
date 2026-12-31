# Guía de estudio

Esta guía indica cómo recorrer el curso: qué se necesita saber antes de empezar, en qué orden estudiar, cuánto tiempo dedicar y cómo comprobar el propio avance.

## 1. Requisitos previos

| Área | Nivel esperado | Si hace falta repasar |
|---|---|---|
| Programación | Variables, condicionales, ciclos y funciones en cualquier lenguaje | Módulo 1, notebook 01 |
| Python | Deseable, no indispensable | Módulo 1 completo |
| Matemáticas | Álgebra de bachillerato; nociones de derivadas y matrices | Módulo 2 |
| Probabilidad y estadística | Media, varianza y probabilidad condicional | Módulo 3 |
| Inglés | Lectura técnica, para la documentación de las bibliotecas | — |

Para los módulos 7 a 13 se recomienda una GPU, propia o en Google Colab.

## 2. Cómo está organizado cada módulo

1. **Guía del módulo** (`README.md`): léala primero. Presenta los objetivos, la ruta de notebooks y los conceptos clave.
2. **Notebooks**, en el orden numerado. Cada uno indica su objetivo y sus datos, y termina con enlaces al anterior y al siguiente. Se recomienda ejecutar las celdas en orden y modificar los parámetros para ver su efecto.
3. **Autoevaluación**: al final de la guía hay preguntas de repaso con respuesta oculta. Intente responderlas antes de abrir la respuesta. Si falla más de una, vuelva a los conceptos clave del módulo.
4. **Ejercicios propuestos**: al final de varios notebooks. Son la mejor forma de consolidar lo aprendido. El módulo 6 incluye además *ejercicios opcionales* en forma de notebooks completos.

## 3. Rutas de estudio

### Ruta completa (≈ 133 horas, 15 semanas a 9 horas por semana)

| Semana | Módulos | Actividad principal |
|:---:|---|---|
| 1 | 1 | Python, NumPy, pandas y Matplotlib |
| 2 | 2 | Álgebra lineal, cálculo y optimización |
| 3 | 3 | Análisis exploratorio y estadística inferencial |
| 4–5 | 4 | Agentes, búsqueda y algoritmos evolutivos |
| 6–7 | 5 | Flujo de aprendizaje de máquina, SVM y selección de modelos |
| 8–9 | 6 | Del perceptrón a la retropropagación; transición a Keras |
| 10 | 7 | Redes convolucionales, transferencia de aprendizaje y detección |
| 11 | 8 | Q-Learning y Deep Q-Learning |
| 12 | 9 | Preprocesamiento de texto, n-gramas y *embeddings* |
| 13 | 10 | Redes recurrentes y atención |
| 14 | 11 | Transformers |
| 15 | 12 y 13 | Modelos de lenguaje, multimodales y generativos |

### Rutas cortas

| Objetivo | Módulos | Horas |
|---|---|:---:|
| **Fundamentos de aprendizaje automático** | 1, 2, 3, 5, 6 | ≈ 50 |
| **Visión por computadora** | 1, 2, 5, 6, 7 | ≈ 57 |
| **Modelos de lenguaje** | 1, 5, 6, 9, 10, 11, 12 | ≈ 71 |
| **Búsqueda y optimización** | 2, 4 | ≈ 23 |

## 4. Cuándo hacer cada práctica

- **Cada notebook es una práctica.** Termínelo antes de pasar al siguiente: los módulos posteriores reutilizan funciones y conceptos de los anteriores.
- **Notebooks "desde cero".** Los módulos 6 (perceptrón multicapa) y 11 (Transformer) implementan los algoritmos con NumPy antes de usar las bibliotecas. No los omita: son los que explican qué ocurre dentro de las herramientas.
- **Notebooks con GPU.** Los de entrenamiento largo (Deep Q-Learning en el módulo 8, LSTM de mercado en el módulo 10 y difusión estable en el módulo 13) pueden ejecutarse primero con menos épocas o episodios.

## 5. Cómo comprobar el avance

Al terminar cada módulo, usted debería poder:

1. responder sin ayuda las preguntas de la autoevaluación;
2. explicar con sus palabras cada concepto de la sección *Conceptos clave*;
3. resolver al menos uno de los ejercicios propuestos en los notebooks del módulo.

Si alguno de los tres no se cumple, conviene repasar el módulo antes de avanzar.

## 6. Recursos de apoyo

- [GLOSARIO.md](GLOSARIO.md): definiciones breves de los términos técnicos, con el módulo en que aparecen.
- [datos/FUENTES.md](datos/FUENTES.md): origen y licencia de cada conjunto de datos.
- Las referencias de cada guía remiten a los artículos originales y a libros de texto de acceso abierto cuando existen.

---

[Inicio del curso](README.md) · [Módulo 1 →](modulos/01_fundamentos_de_python/README.md)
