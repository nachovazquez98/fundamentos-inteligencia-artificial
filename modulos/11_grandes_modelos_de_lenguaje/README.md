# Módulo 11 · Grandes modelos de lenguaje

Los grandes modelos de lenguaje son decodificadores Transformer entrenados a escala. El módulo explica cómo generan texto token por token, cómo se decodifica esa salida y en qué se distingue un modelo base de un asistente. Después se usan modelos por API y en ejecución local para analizar documentos, la base del proyecto integrador.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- explicar cómo genera texto un LLM, elegir una estrategia de decodificación, consumir modelos por API o localmente y diseñar un sistema RAG.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [GPT por dentro](01_gpt_decodificacion_e_instrucciones.ipynb) | Siguiente token, decodificación e instrucciones |
| 02 | [Análisis de una sentencia con la API de Gemini](02_api_gemini_sentencia.ipynb) | LLM por API |
| 03 | [Análisis de una sentencia con un LLM local](03_llm_local_sentencia.ipynb) | Ollama y privacidad |

## Conceptos clave

### De GPT a los asistentes conversacionales

Los modelos GPT son decodificadores Transformer entrenados para predecir el siguiente token sobre corpus muy grandes. Al pasar de GPT-1 (117 millones de parámetros) a GPT-3 (175 mil millones) apareció el **aprendizaje en contexto**: el modelo resuelve tareas nuevas a partir de instrucciones y de unos cuantos ejemplos dentro del *prompt*, sin reentrenarse (Brown *et al.*, 2020). Los asistentes como ChatGPT añaden un ajuste fino con instrucciones y aprendizaje por refuerzo con retroalimentación humana (RLHF).

### Modelos por API y modelos locales

| Criterio | API (Gemini, GPT) | Local (Llama vía Ollama) |
|---|---|---|
| Calidad | Estado del arte | Depende del tamaño del modelo y de su cuantización |
| Costo | Por token procesado | Hardware propio |
| Confidencialidad | Los datos se envían a un tercero | Los datos no salen del equipo |

En documentos sensibles, como expedientes judiciales, la ejecución local reduce riesgos de confidencialidad.

### Generación aumentada por recuperación (RAG)

Un LLM no conoce documentos privados ni posteriores a su entrenamiento, y su ventana de contexto es limitada. RAG (Lewis *et al.*, 2020) desacopla el conocimiento del modelo en dos fases:

1. **Recuperación**: los documentos se fragmentan, se representan con *embeddings* y se indexan en una base vectorial. Ante una consulta, se recuperan los fragmentos más similares, normalmente por similitud coseno.
2. **Generación**: el LLM responde condicionado a los fragmentos recuperados, lo que reduce las alucinaciones y permite citar las fuentes.

## Ejecución

```bash
pip install -r modulos/11_grandes_modelos_de_lenguaje/requirements.txt
```

- Notebook 02: requiere la variable de entorno `GOOGLE_API_KEY` (véase el [README principal](../../README.md#credenciales-de-api)).
- Notebook 03: requiere [Ollama](https://ollama.com).
- Los notebooks 02 y 03 requieren al menos una sentencia en `datos/sentencias/` (véase [datos/FUENTES.md](../../datos/FUENTES.md)).

## Consideraciones metodológicas

- Las credenciales nunca se escriben en el código. Una llave publicada por error debe revocarse de inmediato.
- Los documentos largos se depuran (encabezados, pies de página) y se reducen a sus secciones relevantes antes de enviarlos al modelo.
- Las salidas del LLM deben verificarse contra el documento fuente, porque el modelo puede generar citas o fundamentos inexistentes.

## Autoevaluación

<details><summary>1. ¿Por qué la decodificación voraz produce texto repetitivo?</summary>

Porque siempre elige el token más probable, y las secuencias que se repiten se refuerzan a sí mismas: una vez que aparece un patrón, repetirlo se vuelve lo más probable.
</details>

<details><summary>2. ¿Qué cambia entre un modelo base y uno instruccional?</summary>

El instruccional recibe un ajuste supervisado con pares instrucción–respuesta y, a menudo, RLHF; aprende a responder a la instrucción en lugar de solo continuar el texto.
</details>

<details><summary>3. ¿Qué problema resuelve RAG?</summary>

Permite que un LLM responda sobre documentos que no conoce, recuperando los fragmentos relevantes y dándoselos como contexto, lo que reduce las alucinaciones.
</details>

<details><summary>4. ¿Cuándo conviene un LLM local en lugar de uno por API?</summary>

Cuando los datos son confidenciales, cuando se requiere control total del modelo o cuando el costo por uso sería alto; a cambio, se acepta una menor calidad o la necesidad de hardware propio.
</details>

## Referencias

- Radford, A., Narasimhan, K., Salimans, T., & Sutskever, I. (2018). *Improving language understanding by generative pre-training*. OpenAI.
- Brown, T. B., *et al.* (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems, 33*, 1877–1901.
- Ouyang, L., *et al.* (2022). Training language models to follow instructions with human feedback. *Advances in Neural Information Processing Systems, 35*.
- Touvron, H., *et al.* (2023). LLaMA: Open and efficient foundation language models. *arXiv:2302.13971*.
- Lewis, P., *et al.* (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems, 33*, 9459–9474.

---

[← Módulo 10](../10_transformers/README.md) · [Índice del curso](../../README.md) · [Módulo 12 →](../12_modelos_multimodales_y_generativos/README.md)
