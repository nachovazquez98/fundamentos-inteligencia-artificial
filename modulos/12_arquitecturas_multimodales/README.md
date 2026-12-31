# Módulo XII · Arquitecturas multimodales

**Duración:** 10 horas

## Unidad de competencia

> Dominar la generación de descripciones de imágenes (Image captioning), aplicar la arquitectura CLIP, comprender y utilizar la IA Generativa con técnicas como GANs, Difusión, Difusión Estable, DaLL-E, así como conocer a la arquitectura GPT-4v.
>
> — Plan de estudios oficial, CIC-IPN

## Contenido temático

1. Descripción automática de imágenes (*image captioning*)
2. CLIP
3. IA generativa: GAN, difusión, difusión estable y DALL·E
4. GPT-4V

## Síntesis conceptual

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

## Prácticas resueltas

| # | Notebook | Contenido |
|:---:|---|---|
| 01 | [Generación y edición de imágenes mediante la API de Gemini](01_generacion_de_imagenes_api_gemini.ipynb) | Generación desde texto, máscara automática, *inpainting* y fusión de imágenes |
| 02 | [Difusión estable en ejecución local](02_difusion_estable_local.ipynb) | Stable Diffusion v1.4 con la biblioteca `diffusers` |

## Ejecución

```bash
pip install -r modulos/12_arquitecturas_multimodales/requirements.txt
```

- Práctica 01: requiere `GOOGLE_API_KEY` y una imagen de referencia propia (variable `IMAGEN_DE_REFERENCIA`).
- Práctica 02: requiere una GPU NVIDIA con al menos 6 GB de memoria o un entorno de Colab con GPU.

## Consideraciones metodológicas

- Si se agota la memoria de GPU, el modelo puede cargarse en media precisión (`torch_dtype=torch.float16`).
- Los identificadores de los modelos de imagen de las APIs comerciales cambian con frecuencia; conviene consultar la lista vigente del proveedor.
- Solo deben usarse imágenes propias o con licencia que permita su modificación, y nunca imágenes de terceras personas sin su consentimiento.

## Referencias

- Radford, A., *et al.* (2021). Learning transferable visual models from natural language supervision. *ICML*, 8748–8763.
- Goodfellow, I., *et al.* (2014). Generative adversarial nets. *Advances in Neural Information Processing Systems, 27*.
- Ho, J., Jain, A., & Abbeel, P. (2020). Denoising diffusion probabilistic models. *Advances in Neural Information Processing Systems, 33*, 6840–6851.
- Rombach, R., Blattmann, A., Lorenz, D., Esser, P., & Ommer, B. (2022). High-resolution image synthesis with latent diffusion models. *CVPR*, 10684–10695.
- Documentación de [Diffusers](https://huggingface.co/docs/diffusers/index).
