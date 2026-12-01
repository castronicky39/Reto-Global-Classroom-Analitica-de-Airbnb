# Etapa 5 — Diseño y desarrollo del tablero

- [Sección del informe](Seccion%205%20-%20Tablero.pdf).
- [Código de la aplicación](../etapa-6-despliegue/app/).
- [Capturas de funcionamiento](../etapa-6-despliegue/evidencias/).
- [Instrucciones de ejecución y despliegue](../etapa-6-despliegue/README.md).

## Diseño y uso

El tablero fue desarrollado por Nicole. Manuela integró el modelo y el umbral evaluados y realizó el despliegue en AWS.

La interfaz contiene un formulario para describir el anuncio, un panel de resultados y una sección de exploración. El esquema del informe representa esta distribución de la interfaz implementada.

El usuario selecciona ubicación, características del alojamiento y del anfitrión y amenidades. Al pulsar «Calcular recomendación», el modelo serializado genera una estimación y la categoría, utilizando un umbral de 0,63.

El criterio de referencia es una calificación de al menos 4,8 entre anuncios con diez o más reseñas. Los valores de otras entradas se completan con los metadatos del modelo; la ubicación se aproxima mediante las coordenadas del barrio seleccionado.

## Visualizaciones

1. Mapa de anuncios recomendados y no recomendados.
2. Precio mediano por tipo de habitación.
3. Porcentaje de anuncios recomendados por tipo de habitación y anfitrión.

El filtro de zona actualiza los tres gráficos. Las visualizaciones describen los datos observados; el formulario utiliza las probabilidades del modelo de clasificación.

## Archivos de la aplicación

Las fuentes se mantienen en `etapa-6-despliegue/app` para que el mismo código documentado sea el que se construye y ejecuta con Docker: `app.py`, `logic.py`, `features.py`, `assets`, `data`, `modelos` y `requirements.txt`.
