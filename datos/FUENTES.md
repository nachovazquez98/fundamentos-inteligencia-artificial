# Fuentes de datos

Los conjuntos de datos no se incluyen en el repositorio por su tamaño y por sus condiciones de uso. La tabla indica el origen, el módulo en que se usa, el procedimiento de obtención y la licencia de cada uno.

| Conjunto de datos | Módulo | Obtención | Licencia o términos de uso |
|---|---|---|---|
| Reseñas de IMDb | 8 | Automático: `datasets.load_dataset("imdb")` | [Large Movie Review Dataset](https://ai.stanford.edu/~amaas/data/sentiment/), uso académico |
| Tweets con sentimiento (`Tweets.csv`) | 8 | Descargar `train.csv` de [Kaggle: Tweet Sentiment Extraction](https://www.kaggle.com/competitions/tweet-sentiment-extraction/data), renombrarlo a `Tweets.csv` y ponerlo junto al notebook | Términos de la competencia de Kaggle |
| EMNIST letras (`emnist-letters.mat`) | 6 | Descargar `matlab.zip` de [NIST: EMNIST](https://www.nist.gov/itl/products-and-services/emnist-dataset), extraer `emnist-letters.mat` y ponerlo junto al notebook | Dominio público (NIST) |
| Precios de acciones (CSV) | 9 | Automático: el notebook 01 clona [Duchanoy/BolsaDeValores](https://github.com/Duchanoy/BolsaDeValores) | Ver el repositorio |
| Precios de acciones (Yahoo Finance) | 9 | Automático con `yfinance` | [Términos de Yahoo](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html), uso personal |
| Pares de frases inglés–español | 9 | Automático: `keras.utils.get_file(".../spa-eng.zip")` | [Tatoeba / ManyThings](https://www.manythings.org/anki/), CC BY 2.0 |
| Sentencias del STJ de Jalisco | 11, proyecto integrador | Con el [*scraper*](https://github.com/nachovazquez98/Web-scraping-de-las-sentencias-del-Supremo-Tribunal-de-Justicia-del-Estado-de-Jalisco); guardarlas en `datos/sentencias/` | Versiones públicas del [STJ Jalisco](https://www.stjjalisco.gob.mx/) |
| Juegos de Atari | 7 | Automático: `pip install "gymnasium[atari]"` | Licencias de las ROMs incluidas en `ale-py` |

| CIFAR-10 | 6 | Automático con `torchvision` | Krizhevsky (2009), uso académico |
| MNIST | 6, 12 | Automático con `torchvision` o Keras | [Yann LeCun](http://yann.lecun.com/exdb/mnist/), CC BY-SA 3.0 |
| Imágenes de muestra | 6, 10, 12 | Incluidas en `scikit-image` | Dominio público o licencias libres |
| *Don Quijote de la Mancha* | 8, 9 | Automático desde el Proyecto Gutenberg (libro 2000) | Dominio público |
| 20 Newsgroups | 9 | Automático con `sklearn.datasets.fetch_20newsgroups` | Uso académico |
| SST-2 | 10 | Automático con `datasets.load_dataset("stanfordnlp/sst2")` | Uso académico |
| LibriSpeech (muestra) | 10 | Automático con `datasets` | CC BY 4.0 |
| *Breast Cancer Wisconsin*, *Diabetes*, *Iris* | 4, 5 | Incluidos en scikit-learn | Uso académico |
| Datos de prácticas (OR, XOR, *spheres*, *concentlite*, *irisbin*, peso y estatura, Pima Diabetes, *Auto Insurance Sweden*, *Zoo*) | 4, 5 | Incluidos en `modulos/*/datos/` | Conjuntos públicos de uso académico |
| *Auto MPG* | 5 | Automático desde el repositorio UCI | CC BY 4.0 |
| *Dogs vs. Cats*, radiografías de tórax, componentes electrónicos | 6 | Kaggle (descarga manual) | Términos de cada conjunto en Kaggle |

> Aunque las sentencias son versiones públicas, tratan asuntos sensibles. El `.gitignore` excluye `datos/sentencias/` para evitar que se publiquen por error.
