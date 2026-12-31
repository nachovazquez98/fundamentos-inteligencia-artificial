# Inteligencia Artificial Aplicada en Python

**Un curso práctico y abierto, en español, que recorre la inteligencia artificial desde Python y las matemáticas básicas hasta los modelos de lenguaje, la visión por computadora y los modelos generativos.**

El curso está organizado en 14 módulos y un proyecto integrador. Cada módulo tiene:

- **una guía** con objetivos, ruta de estudio, conceptos clave, autoevaluación y referencias;
- **una serie de notebooks** en orden de estudio, cada uno con su objetivo, sus datos y enlaces al notebook anterior y al siguiente.

Antes de empezar, conviene leer la [**guía de estudio**](GUIA_DE_ESTUDIO.md), que indica los requisitos previos, el orden recomendado y el tiempo estimado.

**Autor:** Ignacio David Vázquez Pérez

---

## Ruta del curso

| Módulo | Tema | Notebooks | Horas estimadas |
|:---:|---|:---:|:---:|
| 1 | [Fundamentos de Python](modulos/01_fundamentos_de_python/) | 3 | 6 |
| 2 | [Matemáticas para la inteligencia artificial](modulos/02_matematicas_para_ia/) | 2 | 8 |
| 3 | [Introducción a la IA: agentes y búsqueda](modulos/03_introduccion_ia_agentes_y_busqueda/) | 1 | 5 |
| 4 | [Aprendizaje de máquina](modulos/04_aprendizaje_de_maquina/) | 6 | 12 |
| 5 | [Redes neuronales: del perceptrón al perceptrón multicapa](modulos/05_redes_neuronales/) | 14 | 16 |
| 6 | [Redes convolucionales y visión por computadora](modulos/06_redes_convolucionales_y_vision/) | 9 | 16 |
| 7 | [Aprendizaje por refuerzo](modulos/07_aprendizaje_por_refuerzo/) | 2 | 8 |
| 8 | [Procesamiento de lenguaje natural](modulos/08_procesamiento_de_lenguaje_natural/) | 3 | 8 |
| 9 | [Redes neuronales recurrentes](modulos/09_redes_recurrentes/) | 5 | 12 |
| 10 | [Transformers](modulos/10_transformers/) | 2 | 10 |
| 11 | [Grandes modelos de lenguaje](modulos/11_grandes_modelos_de_lenguaje/) | 3 | 8 |
| 12 | [Modelos multimodales y generativos](modulos/12_modelos_multimodales_y_generativos/) | 3 | 8 |
| 13 | [Algoritmos evolutivos y optimización](modulos/13_algoritmos_evolutivos/) | 7 | 10 |
| 14 | [Analítica de datos](modulos/14_analitica_de_datos/) | 1 | 6 |
| — | [Proyecto integrador: co-piloto jurídico con RAG](proyectos/copiloto_juridico_rag/) | 1 | 10 |
| | **Total** | **62** | **≈ 143** |

```mermaid
flowchart LR
    M1[1 Python] --> M2[2 Matemáticas] --> M3[3 Agentes y búsqueda] --> M4[4 Aprendizaje de máquina]
    M4 --> M5[5 Redes neuronales] --> M6[6 Visión]
    M5 --> M8[8 Lenguaje natural] --> M9[9 Recurrentes] --> M10[10 Transformers]
    M10 --> M11[11 LLMs] --> P[Proyecto integrador]
    M10 --> M12[12 Multimodales]
    M6 --> M7[7 Refuerzo]
    M6 --> M12
    M3 --> M7
    M2 --> M13[13 Evolutivos]
    M4 --> M14[14 Analítica de datos]
```

## Proyecto integrador

[**Co-piloto jurídico híbrido**](proyectos/copiloto_juridico_rag/): un sistema de generación aumentada por recuperación (RAG) que indexa sentencias públicas, recupera el precedente más similar a una consulta y genera un análisis estructurado con un modelo de lenguaje ejecutado localmente. Integra los módulos 8, 10 y 11.

## Uso

### Google Colab

Los notebooks pueden abrirse en [Google Colab](https://colab.research.google.com/) desde *Archivo → Abrir cuaderno → GitHub*. Para los módulos 6, 7, 9, 10, 11 y 12 se recomienda activar un entorno con GPU.

### Ejecución local

Cada módulo declara sus dependencias por separado, para no instalar todo a la vez.

```bash
git clone https://github.com/nachovazquez98/inteligencia-artificial-aplicada.git
cd inteligencia-artificial-aplicada
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r modulos/01_fundamentos_de_python/requirements.txt
jupyter lab
```

Probado con Python 3.12. Los notebooks que usan modelos preentrenados los descargan la primera vez en `datos/descargas/`, una carpeta que no se versiona.

### Credenciales de API

Algunos notebooks de los módulos 11 y 12 usan la API de Google Gemini. La llave se obtiene en [Google AI Studio](https://aistudio.google.com/apikey) y se lee desde una variable de entorno; **nunca debe escribirse en el código**.

```bash
export GOOGLE_API_KEY="..."          # Linux / macOS
$env:GOOGLE_API_KEY="..."            # Windows (PowerShell)
```

En Colab se registra en el panel *Secrets* con el nombre `GOOGLE_API_KEY`:

```python
import os
from google.colab import userdata
os.environ["GOOGLE_API_KEY"] = userdata.get("GOOGLE_API_KEY")
```

## Estructura del repositorio

```
inteligencia-artificial-aplicada/
├── GUIA_DE_ESTUDIO.md       por dónde empezar, rutas y calendario
├── modulos/
│   └── NN_tema/
│       ├── README.md        guía del módulo: objetivos, ruta, conceptos y autoevaluación
│       ├── NN_*.ipynb       notebooks en orden de estudio
│       ├── requirements.txt dependencias del módulo
│       └── datos/ reportes/ scripts/   (cuando aplica)
├── proyectos/               proyecto integrador
├── datos/FUENTES.md         origen, licencia y descarga de cada conjunto de datos
├── GLOSARIO.md              términos técnicos
├── HOJA_DE_RUTA.md          mejoras previstas
└── CREDITOS.md              autoría, fuentes y agradecimientos
```

## Sobre este material

La organización del curso toma como referencia el plan de estudios del Diplomado en Inteligencia Artificial del CIC-IPN, sin seguirlo al pie de la letra. Reúne trabajo propio realizado en distintos cursos y material escrito para completar el recorrido. La procedencia de cada notebook, así como la autoría del material de terceros en que se apoya, se detalla en [CREDITOS.md](CREDITOS.md).

## Contribuciones

Se aceptan correcciones mediante *issues* o *pull requests*. Las mejoras previstas están en [HOJA_DE_RUTA.md](HOJA_DE_RUTA.md).

## Licencia y cita

El código se distribuye bajo licencia MIT y los textos propios bajo CC BY 4.0 ([LICENSE](LICENSE)). Estas licencias no se extienden al material de terceros referido en [CREDITOS.md](CREDITOS.md).

> Vázquez Pérez, I. D. (2026). *Inteligencia Artificial Aplicada en Python* [Curso abierto]. GitHub. https://github.com/nachovazquez98/inteligencia-artificial-aplicada
