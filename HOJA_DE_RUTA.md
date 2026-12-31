# Hoja de ruta

El recorrido de los 14 módulos y el proyecto integrador está completo. Estas son las mejoras previstas:

- [ ] Ejecutar en un entorno limpio los notebooks que se publican sin salidas y verificar que se reproducen.
- [ ] Agregar al inicio de cada notebook un enlace para abrirlo directamente en Colab.
- [ ] Revisar periódicamente que los identificadores de los modelos de la API de Gemini sigan vigentes.
- [ ] Ampliar el módulo 3 con una implementación del mundo de la aspiradora y del rompecabezas de 8 piezas (véanse sus ejercicios propuestos).
- [ ] Ampliar el módulo 14 con notebooks de análisis exploratorio y de un tablero interactivo.

## Lineamientos para contribuir

1. **Formato de los notebooks.** Encabezado con título, módulo, objetivo y datos; secuencia intuición → formulación → implementación → resultados → discusión; enlace al notebook anterior y al siguiente al final.
2. **Autoría.** Todo material derivado de terceros se cita en el notebook y en [CREDITOS.md](CREDITOS.md).
3. **Credenciales.** Las llaves de API se leen con `os.environ[...]` y nunca se escriben en el código.
4. **Datos personales.** No se publican imágenes de terceros ni salidas con datos sensibles.
5. **Datos.** Los conjuntos de datos grandes se descargan en el notebook y se documentan en [datos/FUENTES.md](datos/FUENTES.md).
