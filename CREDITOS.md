# Créditos y autoría del material

Este documento distingue entre el material del Diplomado, que pertenece a la institución y a sus instructores, y la aportación propia del autor de este repositorio. La autoría se asignó solo cuando había evidencia en el propio material: portadas, metadatos del archivo o encabezados de los notebooks. Cuando no la había, el material se atribuye de forma genérica al Diplomado.

## 1. Institución

**Diplomado en Inteligencia Artificial** (modalidad híbrida, 140 horas), edición 2025
Departamento de Diplomados y Extensión Profesional
Centro de Investigación en Computación, Instituto Politécnico Nacional

Plan de estudios: [capacitacion.cic.ipn.mx](https://capacitacion.cic.ipn.mx/sysudep/Archivos/temarios/diplomado_en_inteligencia_artificial_(modalidad_hibrida)_(140_hrs).pdf). Los títulos, las unidades de competencia y los contenidos temáticos que aparecen en las guías de cada módulo se citan de este documento.

### Titulares del Diplomado

- M. en C. Tania Gisela Alcántara Medina
- M. en C. Fernando Javier Aguilar Canto
- M. en C. José Alberto Torres León

*Fuente: guía oficial "Reporte final del participante en el Diplomado en Inteligencia Artificial".*

## 2. Material del Diplomado con autoría identificada

Ninguno de estos materiales se reproduce en el repositorio; solo se citan como referencia.

| Material | Módulo | Autor | Evidencia |
|---|:---:|---|---|
| *Apuntes de RNNs*, partes 1 y 2 | IX | José Alberto Torres León | Metadatos del PDF ("Curso Redes Avanzadas") |
| *Word2Vectors*, proyecto del Diplomado 2025 | VIII | José Alberto Torres León | Metadatos del PDF |
| Presentación *Transformadores* (12 de julio de 2025) | X | Fernando Aguilar Canto | Portada de la presentación |
| *Transformers*, parte 1: corpus y tokenización (2 de septiembre de 2025) | X–XI | Alan Badillo Salas | Portada de la presentación |
| *Transformers*, parte 2: RNN, LSTM y GRU (4 de septiembre de 2025) | X–XI | Alan Badillo Salas | Portada de la presentación |
| Prácticas 1 a 9: tokenización simple, BPE, WordPiece, Unigram, *embeddings*, RoBERTa, n-gramas, LSTM bidireccional y *embeddings* con LSTM | X | Alan Badillo Salas | Encabezado "Profesor: Alan Badillo Salas" |
| Sesiones de clase: *transformers*, APIs de OpenAI y Gemini, Stable Diffusion, generación y edición de imágenes | X–XII | Alan Badillo Salas | Repositorio del instructor |
| Lineamientos *Proyecto con integración IA* | XI | Alan Badillo Salas | Repositorio del instructor |

El material de Alan Badillo Salas es público en [github.com/dragonnomada/ipn-cic-diplomado-ia-2025](https://github.com/dragonnomada/ipn-cic-diplomado-ia-2025).

> Las presentaciones de Alan Badillo Salas indican "Módulo 11" para Transformers, mientras que en el plan oficial ese tema es el Módulo X. Este repositorio sigue la numeración del plan oficial.

## 3. Material del Diplomado sin autoría identificada

Estos materiales no indican autor en el documento ni en sus metadatos. Se atribuyen al Diplomado y tampoco se reproducen.

| Material | Módulo |
|---|:---:|
| Notebooks de matemáticas (conjuntos, funciones, vectores, matrices, probabilidad) | II |
| Documento *Complejidad algorítmica* | I–II |
| Ejercicio básico de NumPy y pandas; notebook del Titanic | I, IV |
| Presentación *Redes neuronales convolucionales: general* | VI |
| Notebooks *Historia de las ConvNets*, CIFAR-10, *Autoencoder* y *Transferencia de aprendizaje en ConvNets* | VI |
| Lineamientos del proyecto *AutoEncoder convolucional Simpsons* | VI |
| Plantilla de tarea *Atari Pac-Man RL* | VII |
| Clase de NLP (julio de 2025): preprocesamiento de texto con *Disaster Tweets* y *Ejercicio práctico: Explorando opiniones sobre películas* | VIII |
| Notebooks *Traducción automática LSTM (Diplomado 2025)* y *Clasificación de textos con RNN* | IX |
| Notebooks *Transformer sencillo* y *Traducción automática con Transformer* | X |
| Guía *Reporte final del participante* | Proyecto final |

**Las autoras y los autores de estos materiales pueden solicitar la atribución correspondiente mediante un *issue* en este repositorio.**

## 4. Aportación propia

Elaborado por **Ignacio David Vázquez Pérez**:

- Las soluciones a las prácticas y tareas incluidas en `modulos/`. El encabezado de cada notebook indica el ejercicio del que proviene.
- Las extensiones propias del Módulo IX: comparación LSTM–ARIMA con *backtesting* y *pipeline* para la Bolsa Mexicana de Valores.
- El proyecto final *Co-piloto jurídico híbrido* y su documentación técnica.
- El *scraper* de sentencias del STJ de Jalisco ([repositorio](https://github.com/nachovazquez98/Web-scraping-de-las-sentencias-del-Supremo-Tribunal-de-Justicia-del-Estado-de-Jalisco)).
- Las guías de estudio de cada módulo (salvo las secciones citadas del plan oficial), el glosario y la organización del repositorio.
- El material complementario de los módulos IV, V y X (archivos `complementario_*.ipynb`). No forma parte de las entregas del Diplomado.

Algunas soluciones reutilizan fragmentos del código base que se proporcionó en clase. En esos casos el encabezado del notebook lo indica.

## 5. Datos y código de terceros

| Recurso | Uso |
|---|---|
| [Duchanoy/BolsaDeValores](https://github.com/Duchanoy/BolsaDeValores) | Series de precios de la práctica 01 del Módulo IX |
| Sentencias, versiones públicas del [STJ de Jalisco](https://www.stjjalisco.gob.mx/) | Prácticas del Módulo XI y proyecto final |
| IMDb, EMNIST, Tweet Sentiment Extraction, Tatoeba, Yahoo Finance, Gymnasium/ALE | Ver [datos/FUENTES.md](datos/FUENTES.md) |

## 6. Material excluido

No se incluyen las entregas de otros participantes del Diplomado ni ningún archivo que contenga datos personales de terceros.
