# Fundamentos de Inteligencia Artificial

**Un curso práctico y abierto, en español, que recorre la inteligencia artificial desde Python y las matemáticas básicas hasta los modelos de lenguaje, la visión por computadora y los modelos generativos.**

El curso está organizado en 13 módulos. Cada módulo tiene:

- **una guía** con objetivos, ruta de estudio, conceptos clave, autoevaluación y referencias;
- **una serie de notebooks** en orden de estudio, cada uno con su objetivo, sus datos y enlaces al notebook anterior y al siguiente.

Antes de empezar, conviene leer la [**guía de estudio**](GUIA_DE_ESTUDIO.md), que indica los requisitos previos, el orden recomendado y el tiempo estimado.

**Autor:** Ignacio David Vázquez Pérez

---

## Ruta del curso

| Módulo | Tema | Notebooks | Horas estimadas |
|:---:|---|:---:|:---:|
| 1 | [Fundamentos de Python](modulos/01_fundamentos_de_python/) | 3 | 6 |
| 2 | [Matemáticas para la inteligencia artificial](modulos/02_matematicas_para_ia/) | 3 | 9 |
| 3 | [Datos y estadística](modulos/03_datos_y_estadistica/) | 2 | 8 |
| 4 | [IA clásica: agentes, búsqueda y algoritmos evolutivos](modulos/04_ia_clasica_busqueda_y_evolutivos/) | 7 | 14 |
| 5 | [Aprendizaje de máquina](modulos/05_aprendizaje_de_maquina/) | 7 | 13 |
| 6 | [Redes neuronales: del perceptrón al perceptrón multicapa](modulos/06_redes_neuronales/) | 10 + 5 opcionales | 14 |
| 7 | [Redes convolucionales y visión por computadora](modulos/07_redes_convolucionales_y_vision/) | 8 | 15 |
| 8 | [Aprendizaje por refuerzo](modulos/08_aprendizaje_por_refuerzo/) | 2 | 8 |
| 9 | [Procesamiento de lenguaje natural](modulos/09_procesamiento_de_lenguaje_natural/) | 3 | 8 |
| 10 | [Redes neuronales recurrentes](modulos/10_redes_recurrentes/) | 5 | 12 |
| 11 | [Transformers](modulos/11_transformers/) | 2 | 10 |
| 12 | [Grandes modelos de lenguaje](modulos/12_grandes_modelos_de_lenguaje/) | 3 | 8 |
| 13 | [Modelos multimodales y generativos](modulos/13_modelos_multimodales_y_generativos/) | 3 | 8 |
| | **Total** | **58 + 5 opcionales** | **≈ 133** |

```mermaid
flowchart LR
    M1[1 Python] --> M2[2 Matemáticas] --> M3[3 Datos y estadística] --> M5[5 Aprendizaje de máquina]
    M2 --> M4[4 IA clásica y evolutivos]
    M4 --> M5
    M5 --> M6[6 Redes neuronales] --> M7[7 Visión]
    M6 --> M9[9 Lenguaje natural] --> M10[10 Recurrentes] --> M11[11 Transformers]
    M11 --> M12[12 LLMs]
    M11 --> M13[13 Multimodales]
    M7 --> M8[8 Refuerzo]
    M4 --> M8
    M7 --> M13
```

## Uso

### Google Colab

Los notebooks pueden abrirse en [Google Colab](https://colab.research.google.com/) desde *Archivo → Abrir cuaderno → GitHub*. Para los módulos 7, 8, 10, 11, 12 y 13 se recomienda activar un entorno con GPU.

### Ejecución local

Cada módulo declara sus dependencias por separado, para no instalar todo a la vez.

```bash
git clone https://github.com/nachovazquez98/fundamentos-inteligencia-artificial.git
cd fundamentos-inteligencia-artificial
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r modulos/01_fundamentos_de_python/requirements.txt
jupyter lab
```

Probado con Python 3.12. Los notebooks que usan modelos preentrenados los descargan la primera vez en `datos/descargas/`, una carpeta que no se versiona.

### Credenciales de API

Algunos notebooks de los módulos 12 y 13 usan la API de Google Gemini. La llave se obtiene en [Google AI Studio](https://aistudio.google.com/apikey) y se lee desde una variable de entorno; **nunca debe escribirse en el código**.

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
fundamentos-inteligencia-artificial/
├── GUIA_DE_ESTUDIO.md       por dónde empezar, rutas y calendario
├── modulos/
│   └── NN_tema/
│       ├── README.md        guía del módulo: objetivos, ruta, conceptos y autoevaluación
│       ├── NN_*.ipynb       notebooks en orden de estudio
│       ├── ejercicio_*.ipynb ejercicios opcionales (módulo 6)
│       ├── requirements.txt dependencias del módulo
│       └── datos/ reportes/ scripts/   (cuando aplica)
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

> Vázquez Pérez, I. D. (2026). *Fundamentos de Inteligencia Artificial* [Curso abierto]. GitHub. https://github.com/nachovazquez98/fundamentos-inteligencia-artificial
