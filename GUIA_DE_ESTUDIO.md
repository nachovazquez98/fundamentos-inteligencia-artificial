# Guía de estudio

Esta guía indica cómo recorrer el curso: qué se necesita saber antes de empezar, en qué orden estudiar, cuánto tiempo dedicar y cómo comprobar el propio avance.

## 1. Requisitos previos

| Área | Nivel esperado | Si hace falta repasar |
|---|---|---|
| Programación | Variables, condicionales, ciclos y funciones en cualquier lenguaje | Módulo 1, notebook 01 |
| Python | Deseable, no indispensable | Módulo 1 completo |
| Matemáticas | Álgebra de bachillerato; nociones de derivadas y matrices | Módulo 2 |
| Probabilidad | Media, varianza y probabilidad condicional | Referencias del módulo 4 |
| Inglés | Lectura técnica, para la documentación de las bibliotecas | — |

Para los módulos 6 a 12 se recomienda una GPU, propia o en Google Colab.

## 2. Cómo está organizado cada módulo

1. **Guía del módulo** (`README.md`): léala primero. Presenta los objetivos, la ruta de notebooks y los conceptos clave.
2. **Notebooks**, en el orden numerado. Cada uno indica su objetivo y sus datos, y termina con enlaces al anterior y al siguiente. Se recomienda ejecutar las celdas en orden y modificar los parámetros para ver su efecto.
3. **Autoevaluación**: al final de la guía hay preguntas de repaso con respuesta oculta. Intente responderlas antes de abrir la respuesta. Si falla más de una, vuelva a los conceptos clave del módulo.
4. **Ejercicios propuestos**: al final de varios notebooks. Son la mejor forma de consolidar lo aprendido.

## 3. Rutas de estudio

### Ruta completa (≈ 143 horas, 16 semanas a 9 horas por semana)

| Semana | Módulos | Actividad principal |
|:---:|---|---|
| 1 | 1 | Python, NumPy, pandas y Matplotlib |
| 2 | 2 | Álgebra lineal, cálculo y optimización |
| 3 | 3 y 13 (notebooks 01 a 03) | Agentes, búsqueda y primeros algoritmos de optimización sin gradiente |
| 4–5 | 4 | Flujo de aprendizaje de máquina, SVM y selección de modelos |
| 6–7 | 5 | Del perceptrón a la retropropagación |
| 8–9 | 6 | Redes convolucionales, transferencia de aprendizaje y detección |
| 10 | 7 | Q-Learning y Deep Q-Learning |
| 11 | 8 | Preprocesamiento de texto, n-gramas y *embeddings* |
| 12 | 9 | Redes recurrentes y atención |
| 13 | 10 | Transformers |
| 14 | 11 y 12 | Modelos de lenguaje, multimodales y generativos |
| 15 | 13 (notebooks 04 a 07) y 14 | Algoritmos evolutivos y analítica de datos |
| 16 | Proyecto integrador | Co-piloto jurídico con RAG |

### Rutas cortas

| Objetivo | Módulos | Horas |
|---|---|:---:|
| **Fundamentos de aprendizaje automático** | 1, 2, 4, 5 | ≈ 42 |
| **Visión por computadora** | 1, 2, 4, 5, 6 | ≈ 58 |
| **Modelos de lenguaje y RAG** | 1, 4, 5, 8, 9, 10, 11 y proyecto integrador | ≈ 72 |
| **Optimización** | 2, 3, 13 | ≈ 23 |

## 4. Cuándo hacer cada práctica

- **Cada notebook es una práctica.** Termínelo antes de pasar al siguiente: los módulos posteriores reutilizan funciones y conceptos de los anteriores.
- **Notebooks "desde cero".** Los módulos 5 (perceptrón multicapa) y 10 (Transformer) implementan los algoritmos con NumPy antes de usar las bibliotecas. No los omita: son los que explican qué ocurre dentro de las herramientas.
- **Notebooks con GPU.** Los de entrenamiento largo (Deep Q-Learning en el módulo 7, LSTM de mercado en el módulo 9 y difusión estable en el módulo 12) pueden ejecutarse primero con menos épocas o episodios.
- **Proyecto integrador.** Abórdelo al terminar el módulo 11, cuando ya domine el preprocesamiento de texto, los *embeddings* y el uso de LLMs.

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
