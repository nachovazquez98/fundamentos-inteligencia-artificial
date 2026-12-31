# Módulo XI · Grandes modelos de lenguaje

**Duración:** 10 horas

## Unidad de competencia

> Dominar la arquitectura GPT en sus diferentes versiones (GPT-1, GPT-2, GPT-3), aplicar ChatGPT, comprender y utilizar PaLM y LlaMA, y conocer otros grandes modelos de lenguaje.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Arquitectura GPT (1, 2 y 3)
2. ChatGPT
3. PaLM
4. LLaMA
5. Otros grandes modelos de lenguaje

## Síntesis conceptual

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

## Prácticas resueltas

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Análisis de una sentencia judicial mediante la API de Gemini](01_api_gemini_sentencia.ipynb) | Extracción de texto de PDF, limpieza y análisis jurídico estructurado con Gemini |
| 02 | [Análisis de una sentencia judicial con un LLM local](02_llm_local_sentencia.ipynb) | El mismo análisis con `llama3.1:8b` vía Ollama |

El [proyecto final](../../proyectos/copiloto_juridico_rag/) extiende estas prácticas a un sistema RAG completo.

## Ejecución

```bash
pip install -r modulos/11_grandes_modelos_de_lenguaje/requirements.txt
ollama pull llama3.1:8b        # solo para la práctica 02
```

- Práctica 01: requiere la variable de entorno `GOOGLE_API_KEY` (véase el [README principal](../../README.md#credenciales-de-api-módulos-xi-y-xii)).
- Práctica 02: requiere [Ollama](https://ollama.com).
- Ambas requieren al menos una sentencia en `datos/sentencias/` (véase [datos/FUENTES.md](../../datos/FUENTES.md)).

## Consideraciones metodológicas

- Las credenciales nunca se escriben en el código. Una llave publicada por error debe revocarse de inmediato.
- Los documentos largos se depuran (encabezados, pies de página) y se reducen a sus secciones relevantes antes de enviarlos al modelo.
- Las salidas del LLM deben verificarse contra el documento fuente, porque el modelo puede generar citas o fundamentos inexistentes.

## Referencias

- Radford, A., Narasimhan, K., Salimans, T., & Sutskever, I. (2018). *Improving language understanding by generative pre-training*. OpenAI.
- Brown, T. B., *et al.* (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems, 33*, 1877–1901.
- Ouyang, L., *et al.* (2022). Training language models to follow instructions with human feedback. *Advances in Neural Information Processing Systems, 35*.
- Touvron, H., *et al.* (2023). LLaMA: Open and efficient foundation language models. *arXiv:2302.13971*.
- Lewis, P., *et al.* (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems, 33*, 9459–9474.
