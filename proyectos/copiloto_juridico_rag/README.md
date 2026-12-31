# Proyecto final · Co-piloto jurídico híbrido

**Análisis de precedentes legales mediante RAG y LLMs locales**

Proyecto final del Diplomado en Inteligencia Artificial (CIC-IPN, 2025), elaborado por Ignacio David Vázquez Pérez y presentado conforme a los lineamientos del *Reporte final del participante*.

**Resumen.** El sistema recibe la descripción de un caso (por ejemplo, "robo calificado con violencia"), recupera entre las sentencias públicas del Supremo Tribunal de Justicia del Estado de Jalisco la más similar y genera un análisis estructurado con un modelo de lenguaje ejecutado localmente. Integra contenidos de los módulos VIII (preprocesamiento de texto), X (*embeddings* y Transformers) y XI (LLMs y RAG).

## Arquitectura

```mermaid
flowchart LR
    A[PDFs de sentencias] --> B[Extracción y limpieza]
    B --> C[Embeddings<br/>all-mpnet-base-v2]
    C --> D[(ChromaDB)]
    Q[Consulta] --> E[Embedding de la consulta]
    E --> D
    D -->|precedente más similar| F[LLM local<br/>Llama 3.1 8B vía Ollama]
    F --> G[Informe estructurado]
```

1. **Adquisición.** Descarga de las versiones públicas de las sentencias mediante *web scraping*.
2. **Preprocesamiento.** Extracción del texto de cada PDF, eliminación de encabezados y pies de página con expresiones regulares y aislamiento de las secciones sustantivas (Resultandos, Considerandos, Resolutivos). En documentos extensos se leen las páginas iniciales y finales y una muestra uniforme de las intermedias.
3. **Indexación.** Cada sentencia se representa con un *embedding* (`sentence-transformers/all-mpnet-base-v2`) y se almacena en ChromaDB junto con sus metadatos (materia y tipo de delito o acción).
4. **Recuperación.** La consulta se transforma en *embedding* y se recupera el precedente más similar.
5. **Generación.** El precedente se analiza con `llama3.1:8b` mediante Ollama, con un *prompt* que solicita hechos, fundamentos y sentido de la resolución.

Todo el procesamiento ocurre en el equipo local, sin transmitir documentos a servicios externos.

## Archivos

| Archivo | Descripción |
|---|---|
| [copiloto_juridico_rag.ipynb](copiloto_juridico_rag.ipynb) | Implementación completa (versión 8) |
| [documentacion_tecnica.md](documentacion_tecnica.md) | Documentación técnica de cada fase (versión 7.3; las diferencias con la versión 8 se indican al inicio del documento) |

## Ejecución

```bash
pip install -r modulos/11_grandes_modelos_de_lenguaje/requirements.txt
ollama pull llama3.1:8b
python -m spacy download es_core_news_sm
```

1. Obtener las sentencias con el [*scraper*](https://github.com/nachovazquez98/Web-scraping-de-las-sentencias-del-Supremo-Tribunal-de-Justicia-del-Estado-de-Jalisco) o con la celda "FASE 0" del notebook, y guardarlas en `datos/sentencias/`.
2. Ejecutar el notebook en orden. La primera ejecución genera los *embeddings*; las siguientes los leen de la caché.

## Alcance y limitaciones

- Es un trabajo académico y no constituye asesoría jurídica. Las salidas del modelo deben verificarse contra la sentencia fuente.
- Recupera un único precedente por consulta. Como trabajo futuro se propone recuperar varios fragmentos (*chunking*) y reordenarlos (*re-ranking*).
- Aunque las sentencias son públicas, tratan asuntos sensibles; ni los PDFs ni las salidas del notebook se publican en este repositorio.

## Autoría

Diseño, implementación y documentación: Ignacio David Vázquez Pérez. Los lineamientos del proyecto corresponden al Diplomado; véase [CREDITOS.md](../../CREDITOS.md).
