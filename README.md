# Inteligencia Artificial Aplicada en Python

**Prácticas resueltas y guías de estudio del Diplomado en Inteligencia Artificial del Centro de Investigación en Computación (CIC) del Instituto Politécnico Nacional, edición 2025.**

Este repositorio organiza, conforme al plan de estudios oficial del Diplomado, las prácticas, tareas y el proyecto final desarrollados por el autor como participante. Cada módulo incluye una guía de estudio con la unidad de competencia, el contenido temático, una síntesis conceptual, las prácticas resueltas y referencias bibliográficas.

> **Sobre la autoría.** El plan de estudios, las presentaciones, los apuntes, los enunciados de las prácticas y los notebooks de clase pertenecen al Diplomado y a sus instructores, y **no se reproducen** aquí. La aportación del autor comprende las soluciones a las prácticas y tareas, el proyecto final y las síntesis de estudio. El detalle del material y de su autoría está en [CREDITOS.md](CREDITOS.md).

**Autor de las soluciones:** Ignacio David Vázquez Pérez  
**Titulares del Diplomado:** M. en C. Tania Gisela Alcántara Medina, M. en C. Fernando Javier Aguilar Canto y M. en C. José Alberto Torres León

---

## Plan de estudios

Duración total: 140 horas. Estructura tomada del [plan de estudios oficial del CIC-IPN](https://capacitacion.cic.ipn.mx/sysudep/Archivos/temarios/diplomado_en_inteligencia_artificial_(modalidad_hibrida)_(140_hrs).pdf).

| Módulo | Título | Horas | Prácticas resueltas | Material complementario |
|:---:|---|:---:|:---:|:---:|
| I | [Temas de Python](modulos/01_python/) | 10 | 2 | — |
| II | [Temas esenciales de matemáticas](modulos/02_matematicas/) | 10 | 1 | — |
| III | [Introducción a la inteligencia artificial](modulos/03_introduccion_ia/) | 5 | — | — |
| IV | [Aprendizaje de máquina](modulos/04_aprendizaje_de_maquina/) | 10 | 0 | 1 |
| V | [Introducción a las redes neuronales artificiales](modulos/05_redes_neuronales/) | 5 | 0 | 1 |
| VI | [Redes neuronales convolucionales](modulos/06_redes_convolucionales/) | 20 | 1 | — |
| VII | [Aprendizaje por refuerzo](modulos/07_aprendizaje_por_refuerzo/) | 10 | 2 | — |
| VIII | [Introducción al procesamiento de lenguaje natural](modulos/08_procesamiento_lenguaje_natural/) | 10 | 2 | — |
| IX | [Redes neuronales recurrentes](modulos/09_redes_recurrentes/) | 20 | 4 | — |
| X | [Transformadores](modulos/10_transformadores/) | 20 | 0 | 1 |
| XI | [Grandes modelos de lenguaje](modulos/11_grandes_modelos_de_lenguaje/) | 10 | 2 | — |
| XII | [Arquitecturas multimodales](modulos/12_arquitecturas_multimodales/) | 10 | 2 | — |
| — | [Proyecto final: co-piloto jurídico con RAG](proyectos/copiloto_juridico_rag/) | — | 1 | — |

Las **prácticas resueltas** son las entregas del autor en el Diplomado. El **material complementario** cubre contenidos del plan sin práctica resuelta, no forma parte de esas entregas y se identifica como tal en cada notebook. Todos los módulos cuentan con su guía de estudio, y los pendientes se registran en [HOJA_DE_RUTA.md](HOJA_DE_RUTA.md).

### Secuencia de estudio sugerida

```mermaid
flowchart LR
    I[I Python] --> II[II Matemáticas]
    II --> III[III Introducción a la IA]
    III --> IV[IV Aprendizaje de máquina]
    IV --> V[V Redes neuronales]
    IV --> VII[VII Aprendizaje por refuerzo]
    V --> VI[VI Redes convolucionales]
    V --> VIII[VIII PLN]
    VIII --> IX[IX Redes recurrentes]
    IX --> X[X Transformadores]
    X --> XI[XI Grandes modelos de lenguaje]
    X --> XII[XII Arquitecturas multimodales]
    VI --> VII
    VI --> XII
```

### Acreditación oficial

Según el plan de estudios, cada módulo se acredita con 60 % de prácticas y 40 % de examen, con asistencia mínima del 80 %. El diploma requiere una calificación mínima de ocho en cada módulo y una evaluación satisfactoria del trabajo final ante jurado.

## Proyecto final

[**Co-piloto jurídico híbrido**](proyectos/copiloto_juridico_rag/): un sistema de generación aumentada por recuperación (RAG) que indexa sentencias públicas del Supremo Tribunal de Justicia del Estado de Jalisco, recupera el precedente más similar a una consulta y genera un análisis estructurado con un modelo de lenguaje ejecutado localmente. Integra contenidos de los módulos VIII, X y XI.

## Estructura del repositorio

```
inteligencia-artificial-aplicada/
├── modulos/
│   └── NN_modulo/
│       ├── README.md          guía de estudio del módulo
│       ├── requirements.txt   dependencias del módulo
│       ├── NN_*.ipynb         prácticas resueltas
│       └── complementario_*.ipynb  material complementario
├── proyectos/                 proyecto final
├── datos/FUENTES.md           origen, licencia y descarga de cada conjunto de datos
├── GLOSARIO.md                términos técnicos
├── HOJA_DE_RUTA.md            estado del material y pendientes
└── CREDITOS.md                inventario del material y autoría
```

## Uso

### Google Colab

Los notebooks pueden abrirse en [Google Colab](https://colab.research.google.com/) desde *Archivo → Abrir cuaderno → GitHub*. Para los módulos VI, VII, IX y XII se recomienda activar un entorno con GPU.

### Ejecución local

Cada módulo declara sus dependencias por separado para no instalar simultáneamente TensorFlow y PyTorch.

```bash
git clone https://github.com/nachovazquez98/inteligencia-artificial-aplicada.git
cd inteligencia-artificial-aplicada
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r modulos/01_python/requirements.txt
jupyter lab
```

### Credenciales de API (módulos XI y XII)

Algunas prácticas usan la API de Google Gemini. La llave se obtiene en [Google AI Studio](https://aistudio.google.com/apikey) y se lee desde una variable de entorno; **nunca debe escribirse en el código**.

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

### Datos

Los conjuntos de datos no se incluyen en el repositorio por su tamaño y sus licencias. Los notebooks los descargan automáticamente o [datos/FUENTES.md](datos/FUENTES.md) indica cómo obtenerlos.

## Contribuciones

Se aceptan correcciones mediante *issues* o *pull requests*. Las condiciones para el material nuevo están en [HOJA_DE_RUTA.md](HOJA_DE_RUTA.md).

## Licencia y cita

El código se distribuye bajo licencia MIT y los textos propios bajo CC BY 4.0 ([LICENSE](LICENSE)). Estas licencias no se extienden al material del Diplomado referido en [CREDITOS.md](CREDITOS.md).

> Vázquez Pérez, I. D. (2026). *Inteligencia Artificial Aplicada en Python: prácticas resueltas del Diplomado en Inteligencia Artificial del CIC-IPN* [Repositorio de software]. GitHub. https://github.com/nachovazquez98/inteligencia-artificial-aplicada
