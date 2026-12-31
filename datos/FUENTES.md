# Fuentes de datos

Los conjuntos de datos no se incluyen en el repositorio por su tamaño y por sus condiciones de uso. La tabla indica el origen, el módulo en que se usa, el procedimiento de obtención y la licencia de cada uno.

| Conjunto de datos | Módulo | Obtención | Licencia o términos de uso |
|---|---|---|---|
| Reseñas de IMDb | VIII | Automático: `datasets.load_dataset("imdb")` | [Large Movie Review Dataset](https://ai.stanford.edu/~amaas/data/sentiment/), uso académico |
| Tweets con sentimiento (`Tweets.csv`) | VIII | Descargar `train.csv` de [Kaggle: Tweet Sentiment Extraction](https://www.kaggle.com/competitions/tweet-sentiment-extraction/data), renombrarlo a `Tweets.csv` y ponerlo junto al notebook | Términos de la competencia de Kaggle |
| EMNIST letras (`emnist-letters.mat`) | VI | Descargar `matlab.zip` de [NIST: EMNIST](https://www.nist.gov/itl/products-and-services/emnist-dataset), extraer `emnist-letters.mat` y ponerlo junto al notebook | Dominio público (NIST) |
| Precios de acciones (CSV) | IX | Automático: el notebook 01 clona [Duchanoy/BolsaDeValores](https://github.com/Duchanoy/BolsaDeValores) | Ver el repositorio |
| Precios de acciones (Yahoo Finance) | IX | Automático con `yfinance` | [Términos de Yahoo](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html), uso personal |
| Pares de frases inglés–español | IX | Automático: `keras.utils.get_file(".../spa-eng.zip")` | [Tatoeba / ManyThings](https://www.manythings.org/anki/), CC BY 2.0 |
| Sentencias del STJ de Jalisco | XI, proyecto final | Con el [*scraper*](https://github.com/nachovazquez98/Web-scraping-de-las-sentencias-del-Supremo-Tribunal-de-Justicia-del-Estado-de-Jalisco); guardarlas en `datos/sentencias/` | Versiones públicas del [STJ Jalisco](https://www.stjjalisco.gob.mx/) |
| Juegos de Atari | VII | Automático: `pip install "gymnasium[atari]"` | Licencias de las ROMs incluidas en `ale-py` |

> Aunque las sentencias son versiones públicas, tratan asuntos sensibles. El `.gitignore` excluye `datos/sentencias/` para evitar que se publiquen por error.
