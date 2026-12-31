# Documentación técnica: co-piloto jurídico híbrido

> **Versión documentada: 7.3.** La versión 8, incluida en [copiloto_juridico_rag.ipynb](copiloto_juridico_rag.ipynb), conserva la arquitectura descrita aquí con dos diferencias: el LLM local es `llama3.1:8b` (en lugar de `codellama:7b`) y el modelo de *embeddings* es `sentence-transformers/all-mpnet-base-v2` (en lugar de `paraphrase-multilingual-MiniLM-L12-v2`).

## 1. Resumen del proyecto

**Finalidad:** Crear un sistema co-piloto jurídico híbrido capaz de procesar un gran volumen de resoluciones legales (formato PDF), extraer información relevante, indexarlas para una recuperación eficiente y generar informes analíticos detallados basados en el precedente más similar encontrado para una consulta dada.

**Estrategia:** El sistema emplea un enfoque de Generación Aumentada por Recuperación (RAG) combinado con técnicas robustas de procesamiento de texto:
1.  **Procesamiento de PDFs por Lotes:** Maneja eficientemente numerosos archivos PDF procesándolos en lotes manejables. Incluye muestreo estratégico para documentos largos.
2.  **Limpieza y Extracción Basada en Regex:** Utiliza expresiones regulares específicas para limpiar el ruido (encabezados, pies de página) y extraer las secciones legales centrales (Vistos/Resultandos, Considerandos, Proposiciones/Resolutivos).
3.  **Indexación Vectorial (RAG):** Genera incrustaciones semánticas (representaciones numéricas) del texto limpio y las almacena en una base de datos vectorial (ChromaDB) para búsquedas rápidas de similitud. Los metadatos extraídos de los nombres de archivo (como `materia`) se almacenan conjuntamente.
4.  **Análisis con LLM Local:** Utiliza un Modelo de Lenguaje Grande (LLM) ejecutado localmente (CodeLlama a través de Ollama) para analizar el precedente recuperado y generar informes estructurados, minimizando la dependencia de APIs externas y mejorando la privacidad.

---

## 2. Flujo detallado del proceso

El proyecto opera en tres fases principales: Procesamiento de PDF, Indexación RAG y Análisis RAG.

### Fase 1: procesamiento y agrupación de los PDF

Esta fase convierte documentos PDF crudos en datos de texto limpios y estructurados, almacenados en lotes.

1.  **Escanear Directorio:** El script comienza escaneando el directorio especificado (`PDF_DATABASE_PATH`) en busca de todos los archivos que terminen en `.pdf`.
2.  **Agrupación en Lotes (Batching):** Si se encuentran PDFs, se dividen en lotes (tamaño definido por `PDF_BATCH_SIZE`) para gestionar el uso de memoria, especialmente durante la generación de embeddings. El procesamiento ocurre lote por lote.
3.  **Bucle de PDFs:** Dentro de cada lote, el script procesa cada PDF individualmente:
    * **Extracción de Metadatos del Nombre (`parse_metadata_from_filename`):**
        * Se aplica una Regex (`^\d{4}-\d{2}-\d{2}-\d{6}_([a-zA-ZáéíóúñüÁÉÍÓÚÑÜ]+)_(.+)\.pdf$`) al nombre del archivo (ej. `2023-01-20-110821_civil_accion-reivindicatoria.pdf`).
        * Extrae la parte después de la fecha y antes del segundo guion bajo como `materia_principal` (ej. "civil").
        * Extrae el resto del nombre antes de `.pdf` como `delito_o_accion` (ej. "accion reivindicatoria"), limpiando guiones.
        * Si el nombre del archivo no coincide con el patrón, se asignan metadatos predeterminados ("desconocida") y se registra una advertencia.
    * **Extracción de Texto (`extract_text_from_pdf`):**
        * Utiliza la biblioteca `PyPDF2` para leer el contenido del PDF.
        * **Muestreo Estratégico:**
            * **PDFs Cortos (<= `PDF_MAX_PAGES_FULL_READ`, ej. 50 páginas):** Lee todas las páginas.
            * **PDFs Largos (> 50 páginas):** Lee un número objetivo de páginas (`PDF_TARGET_TOTAL_PAGES_SAMPLE`, ej. 40) estratégicamente:
                * Las primeras `PDF_FIXED_START_PAGES` (ej. 10 páginas).
                * Las últimas `PDF_FIXED_END_PAGES` (ej. 15 páginas).
                * Las páginas restantes necesarias (ej. 40 - 10 - 15 = 15) se seleccionan de la **sección media** usando `numpy.linspace`. Esta función genera números de página espaciados uniformemente a lo largo del rango medio (ej. páginas 10 a (Total Páginas - 15)), asegurando una muestra representativa de los argumentos centrales (Considerandos). Estos números se redondean al número de página entero más cercano.
            * Se insertan marcadores (`--- PÁGINA X/Y ---`) en el texto extraído. Los rangos de páginas omitidos también se marcan (`[... X pág(s) omitida(s) ...]`).
        * Maneja errores potenciales como archivo no encontrado o PDFs corruptos.
    * **Limpieza y Extracción de Secciones (`extract_and_clean_legal_text`):**
        * **Paso 1: Eliminación General de Ruido:** Aplica la Regex `RE_NOISE` para eliminar encabezados comunes (ej. "QUINTA SALA"), pies de página ("Documento para versión electrónica."), marcadores de página, etc.
        * **Paso 2: Identificación de Secciones Centrales:** Aplica la Regex `RE_STRUCTURAL_KEYWORDS_NEW` para encontrar la *primera* ocurrencia de encabezados de sección clave (VISTOS, RESULTANDO, CONSIDERANDO, etc., permitiendo ':' o '.' opcionales y espacios entre letras como `V I S T O S`). Esto marca el **inicio** del texto relevante.
        * **Paso 3: Encontrar el Final:**
            * Busca la *última* ocurrencia de una palabra clave conclusiva (RESUELVE, PROPOSICIONES, RESOLUTIVOS) usando `RE_STRUCTURAL_KEYWORDS_NEW`.
            * Luego busca *después* de esta palabra clave el *inicio* del texto repetitivo final (FUNDAMENTACION LEGAL, NOTIFIQUESE, Así lo resolvieron) usando `RE_FINAL_BOILERPLATE_NEW`.
            * La posición *antes* del inicio de este texto repetitivo marca el **final** del texto relevante.
        * **Paso 4: Lógica de Respaldo (Fallback):**
            * Si **no se encuentran palabras clave estructurales**, usa el texto del Paso 1 (ruido general eliminado) e intenta cortarlo justo antes del texto repetitivo final (si se encuentra). Si tampoco se encuentra el texto repetitivo, usa todo el texto prefiltrado (registrando una advertencia).
            * Si se encuentra una palabra clave de inicio pero **no se encuentra una palabra clave conclusiva ni texto repetitivo** después de ella, toma el texto desde la palabra clave de inicio hasta el final del documento prefiltrado.
        * **Paso 5: Limpieza Final:** El texto central extraído se procesa para reemplazar múltiples espacios/saltos de línea con espacios simples, eliminar caracteres no deseados (conservando letras, números, puntuación básica) y convertir a minúsculas.
    * **Almacenar Datos:** Si el texto limpio no está vacío, su ID (nombre de archivo), el texto mismo y los metadatos extraídos (`materia_principal`, `delito_o_accion`) se agregan a una lista temporal para el lote actual.
4.  **Guardar Lote:** Una vez procesados todos los PDFs de un lote, los datos recopilados se guardan como un archivo `.parquet` en el directorio temporal (`BATCH_TEMP_DIR`). Parquet es un formato eficiente de almacenamiento columnar.

### Fase 2: indexación RAG

Esta fase toma los datos de texto limpios de los archivos Parquet y los indexa en la base de datos vectorial.

1.  **Inicializar ChromaDB:** Establece una conexión persistente a la base de datos vectorial usando `chromadb.PersistentClient` en la ruta especificada (`DB_PATH`). Obtiene o crea una colección llamada `sentencias_judiciales`.
2.  **Cargar Lotes Parquet:** Itera a través de los archivos `.parquet` generados en la Fase 1.
3.  **Generar Embeddings (`generate_embeddings_in_batches`):**
    * Para cada lote de textos cargados desde Parquet, utiliza el modelo `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`.
    * El modelo y el tokenizador se cargan usando `transformers.AutoTokenizer` y `transformers.AutoModel`.
    * **Preferencia de GPU:** Verifica si CUDA (GPU NVIDIA) está disponible (`torch.cuda.is_available()`). Si es así, el modelo se mueve a la GPU (`.to(device)`) para un procesamiento significativamente más rápido. De lo contrario, utiliza la CPU. Los tensores de entrada también se mueven al dispositivo apropiado.
    * Los textos se tokenizan, se procesan por el modelo, y los embeddings resultantes (vectores) se promedian y convierten en arrays de NumPy. Se incluye manejo de errores (como falta de memoria CUDA).
4.  **Añadir a ChromaDB:** Los embeddings generados, los textos limpios originales (como documentos), los metadatos correspondientes (`materia_principal`, `delito_o_accion`) y los nombres de archivo PDF (como IDs únicos) se añaden a la colección de ChromaDB usando `collection.add()`.

### Fase 3: análisis RAG y generación de informes

Esta fase maneja las consultas del usuario, encuentra precedentes relevantes y genera informes analíticos usando el LLM.

1.  **Recibir Consulta:** Toma una consulta de texto describiendo un nuevo escenario legal (ej. `nuevo_caso_texto_ejemplo`).
2.  **Generar Embedding de Consulta:** Utiliza el *mismo* modelo sentence transformer (como en la Fase 2) para convertir el texto de la consulta del usuario en un vector embedding.
3.  **Búsqueda por Similitud:** Consulta la colección de ChromaDB (`collection.query()`) usando el embedding de la consulta para encontrar el único documento semánticamente más similar (el precedente) basándose en la distancia vectorial (usualmente similitud coseno o distancia L2).
4.  **Recuperar Datos:** Extrae el ID (nombre de archivo), el texto limpio completo (`most_similar_doc_text`) y los metadatos (`metadata_similar_doc`) del precedente recuperado.
5.  **Seleccionar Prompts:** Basándose en la `materia_principal` de los metadatos del documento recuperado (ej. "penal", "civil"), selecciona el par apropiado de prompts: `PROMPT_EXTRACCION_...` y `PROMPT_REPORTE_...`. Si la materia es desconocida, se usan prompts predeterminados.
6.  **Extracción de Hechos (Llamada 1 al LLM):**
    * **Verificar Longitud:** Determina si el texto del documento recuperado excede la ventana máxima de contexto permitida (`MAX_CONTEXT_CHARS_PER_CHUNK`).
    * **Map-Reduce (Si es Largo):**
        * El texto largo se divide en fragmentos más pequeños (chunks).
        * El script itera a través de cada fragmento, enviándolo al LLM local (CodeLlama vía `call_local_llm`) junto con el **prompt de extracción** seleccionado (`PROMPT_EXTRACCION_...`).
        * El LLM extrae hechos clave de *cada fragmento*.
        * Los hechos extraídos de todos los fragmentos se combinan en un solo bloque de texto.
    * **Extracción Directa (Si es Corto):**
        * El texto recuperado completo se envía al LLM con el **prompt de extracción**.
        * El LLM extrae hechos clave del texto completo.
7.  **Generación de Informe (Llamada 2 al LLM):**
    * Los hechos extraídos combinados (del paso 6) se insertan en el **prompt de reporte** seleccionado (`PROMPT_REPORTE_...`).
    * Este prompt completo se envía al LLM local (`call_local_llm`).
    * El LLM genera un informe estructurado y detallado basado en los hechos proporcionados y la estructura del prompt.
8.  **Formatear y Mostrar Salida:** El informe generado se formatea en Markdown, se le antepone información sobre el precedente utilizado (ID, Materia, Acción/Delito), y luego se muestra o imprime.

---

## 3. Consideraciones para la ejecución local

Se tomaron varias decisiones de diseño específicamente para permitir la ejecución de este proceso potencialmente intensivo en recursos en una máquina local (como una laptop):

* **Procesamiento por Lotes:** Procesar PDFs y generar embeddings en lotes (`PDF_BATCH_SIZE`) evita cargar demasiados datos en memoria a la vez, previniendo cuelgues, especialmente en sistemas con RAM o VRAM limitadas.
* **Preferencia de GPU para Embeddings:** El script verifica explícitamente y utiliza una GPU habilitada para CUDA si está disponible. Esto acelera drásticamente el paso de generación de embeddings, que suele ser el cuello de botella. Si no se encuentra una GPU compatible, recurre a la CPU, permitiendo la ejecución en cualquier máquina, aunque más lentamente.
* **LLM Local (Ollama + CodeLlama):** En lugar de depender de APIs de LLM basadas en la nube (que pueden generar costos y preocupaciones de privacidad), el sistema utiliza Ollama para ejecutar el modelo `codellama:7b` localmente. Esto mantiene todo el procesamiento de datos autocontenido en la máquina del usuario. El modelo de 7B parámetros es un buen compromiso entre capacidad y requisitos de recursos para ejecución local.
* **BD Vectorial Persistente:** ChromaDB se configura para ejecutarse en modo persistente (`PersistentClient`), guardando el índice en disco (`DB_PATH`). Esto significa que la fase de indexación (Fase 2) solo necesita ejecutarse una vez (o incrementalmente a medida que se agregan nuevos PDFs), y los análisis posteriores (Fase 3) pueden comenzar rápidamente cargando el índice existente.
* **Muestreo Estratégico:** Para PDFs muy largos, leer solo un subconjunto de páginas reduce significativamente el tiempo de procesamiento en la Fase 1 sin perder la información más crítica (introducción y conclusión).

---

## 4. Algoritmos y técnicas empleados

* **Expresiones Regulares (Regex):** Utilizadas extensamente para:
    * Extraer metadatos de nombres de archivo.
    * Eliminar ruido (encabezados, pies de página, números de página) del texto extraído.
    * Identificar y aislar secciones estructurales clave (Vistos, Considerandos, Proposiciones/Resolutivos) basándose en patrones de palabras clave específicas.
* **Análisis de PDF (`PyPDF2`):** Biblioteca utilizada para abrir, leer y extraer contenido de texto de archivos PDF página por página.
* **Muestreo Estratégico (`numpy.linspace`):** Función matemática utilizada para seleccionar números de página distribuidos uniformemente de la sección media de documentos largos para un procesamiento eficiente.
* **Embeddings de Oraciones (`sentence-transformers`):** Una biblioteca construida sobre Hugging Face Transformers, utilizada con el modelo `paraphrase-multilingual-MiniLM-L12-v2` para convertir texto en representaciones vectoriales densas (embeddings) que capturan el significado semántico.
* **Base de Datos Vectorial (`ChromaDB`):** Una base de datos vectorial de código abierto utilizada para almacenar los embeddings de texto y los metadatos asociados. Permite búsquedas eficientes de vecinos más cercanos para encontrar documentos semánticamente similares a una consulta.
* **Generación Aumentada por Recuperación (RAG):** El paradigma central de IA. En lugar de que el LLM genere texto desde cero, el sistema primero *recupera* información relevante (el precedente más similar) de la base de datos vectorial y luego proporciona esta información al LLM como contexto para *generar* una salida más informada y precisa (el informe de análisis).
* **Map-Reduce:** Una técnica adaptada para manejar documentos más largos que la ventana de contexto del LLM. El documento se mapea en fragmentos más pequeños, cada uno procesado individualmente por el LLM (paso de extracción), y los resultados luego se reducen (combinan) antes del paso final de generación.
* **Inferencia Local de LLM (`Ollama` + `codellama:7b`):** Ollama sirve el modelo CodeLlama 7B localmente, permitiendo que el script de Python interactúe con él a través de solicitudes HTTP simples (`requests.post`) para las tareas de extracción de hechos y generación de informes.

Esta combinación de técnicas permite al "Co-piloto Jurídico Híbrido" procesar, comprender y analizar eficientemente grandes colecciones de documentos legales de forma local.

---

## 5. Diagrama del flujo del proceso

```mermaid
flowchart LR
    A[PDF de sentencias] --> B[Fase 1: procesamiento<br/>limpieza, muestreo y lotes]
    B --> C[(Archivos Parquet)]
    C --> D[Fase 2: indexación<br/>embeddings y ChromaDB]
    D --> E[(Base de datos vectorial)]
    Q[Consulta] --> F[Fase 3: análisis RAG<br/>búsqueda y LLM]
    E --> F
    F --> G[Informe]
```

El diagrama resume las tres fases: procesamiento y depuración de los documentos, indexación en una base de datos vectorial y uso de esa base junto con un LLM para responder consultas.
