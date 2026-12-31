# Módulo 12 · Modelos multimodales y generativos

Este módulo une texto e imagen. Se estudia cómo CLIP alinea ambas modalidades, cómo se describen imágenes automáticamente y cómo se generan con redes adversarias, modelos de difusión y servicios por API.

## Objetivos de aprendizaje

Al terminar este módulo, usted podrá:

- explicar el aprendizaje contrastivo de CLIP, usar modelos de descripción de imágenes y comparar GAN con modelos de difusión.

## Ruta del módulo

Los notebooks están pensados para estudiarse en orden; cada uno termina con un enlace al siguiente.

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [CLIP, descripción de imágenes y GAN](01_clip_descripcion_de_imagenes_y_gan.ipynb) | *Zero-shot*, BLIP y DCGAN |
| 02 | [Generación y edición de imágenes con Gemini](02_generacion_de_imagenes_api_gemini.ipynb) | Texto a imagen e *inpainting* |
| 03 | [Difusión estable en ejecución local](03_difusion_estable_local.ipynb) | Stable Diffusion con `diffusers` |

## Conceptos clave

### Alineación entre texto e imagen

**CLIP** (Radford *et al.*, 2021) entrena en paralelo un codificador de imágenes y uno de texto con 400 millones de pares imagen–descripción, de modo que las representaciones de una imagen y de su descripción queden cercanas en un espacio común. Ese espacio permite clasificar sin ejemplos (*zero-shot*) y guiar la generación de imágenes con texto.

### Modelos generativos

- **GAN** (Goodfellow *et al.*, 2014): un generador y un discriminador compiten. El generador aprende a producir muestras que el discriminador no distingue de las reales.
- **Modelos de difusión** (Ho *et al.*, 2020): un proceso directo agrega ruido gaussiano a una imagen durante $T$ pasos y una red aprende el proceso inverso, es decir, a quitar el ruido. Para generar, se parte de ruido puro y se aplica el proceso inverso.
- **Difusión estable** (Rombach *et al.*, 2022): la difusión ocurre en el espacio latente comprimido de un autoencoder, lo que reduce mucho el costo computacional. El condicionamiento textual se incorpora por atención cruzada con un codificador de texto tipo CLIP.

### Parámetros de generación

| Parámetro | Efecto |
|---|---|
| *Prompt* / *negative prompt* | Describen lo que se desea y lo que se quiere evitar |
| Pasos de inferencia | Número de iteraciones de eliminación de ruido |
| *Guidance scale* | Intensidad con que la generación sigue al texto |
| Semilla | Fija el ruido inicial y hace reproducible el resultado |
| Máscara (*inpainting*) | Delimita la región que se regenera |

## Ejecución

```bash
pip install -r modulos/12_modelos_multimodales_y_generativos/requirements.txt
```

- Notebook 02: requiere `GOOGLE_API_KEY` y una imagen de referencia propia (variable `IMAGEN_DE_REFERENCIA`).
- Notebook 03: requiere una GPU NVIDIA con al menos 6 GB de memoria o un entorno de Colab con GPU.

## Consideraciones metodológicas

- Si se agota la memoria de GPU, el modelo puede cargarse en media precisión (`torch_dtype=torch.float16`).
- Los identificadores de los modelos de imagen de las APIs comerciales cambian con frecuencia; conviene consultar la lista vigente del proveedor.
- Solo deben usarse imágenes propias o con licencia que permita su modificación, y nunca imágenes de terceras personas sin su consentimiento.

## Autoevaluación

<details><summary>1. ¿Cómo clasifica CLIP sin ejemplos de entrenamiento?</summary>

Compara el *embedding* de la imagen con los *embeddings* de descripciones textuales de cada clase y elige la más similar.
</details>

<details><summary>2. ¿Por qué el entrenamiento de una GAN es inestable?</summary>

Porque el generador y el discriminador optimizan objetivos opuestos; el equilibrio entre ambos es difícil de alcanzar y puede derivar en oscilaciones o en colapso de modos.
</details>

<details><summary>3. ¿Qué ventaja tienen los modelos de difusión sobre las GAN?</summary>

Su entrenamiento es estable, porque consiste en aprender a quitar ruido con una pérdida supervisada simple, y cubren mejor la diversidad de los datos.
</details>

<details><summary>4. ¿Qué riesgo comparten los modelos multimodales entrenados con datos de internet?</summary>

Reproducen los sesgos de sus datos, como suponer el género de una persona por su ocupación, y pueden describir con seguridad contenido que no está en la imagen.
</details>

## Referencias

- Radford, A., *et al.* (2021). Learning transferable visual models from natural language supervision. *ICML*, 8748–8763.
- Goodfellow, I., *et al.* (2014). Generative adversarial nets. *Advances in Neural Information Processing Systems, 27*.
- Ho, J., Jain, A., & Abbeel, P. (2020). Denoising diffusion probabilistic models. *Advances in Neural Information Processing Systems, 33*, 6840–6851.
- Rombach, R., Blattmann, A., Lorenz, D., Esser, P., & Ommer, B. (2022). High-resolution image synthesis with latent diffusion models. *CVPR*, 10684–10695.
- Documentación de [Diffusers](https://huggingface.co/docs/diffusers/index).

---

[← Módulo 11](../11_grandes_modelos_de_lenguaje/README.md) · [Índice del curso](../../README.md) · [Módulo 3 →](../13_algoritmos_evolutivos/README.md)
