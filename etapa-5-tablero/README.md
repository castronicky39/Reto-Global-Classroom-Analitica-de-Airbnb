# Etapa 5 — Diseño y desarrollo del tablero

- [Sección del informe](Seccion%205%20-%20Tablero.pdf).
- [Código de la aplicación](../etapa-6-despliegue/app/).
- [Capturas de funcionamiento](../etapa-6-despliegue/evidencias/).
- [Instrucciones de ejecución y despliegue](../etapa-6-despliegue/README.md).

## Diseño y uso

El tablero fue desarrollado por Nicole. Manuela integró el modelo de clasificación con el umbral evaluado, conectó la regresión final del Tec y realizó el despliegue en AWS. El modelado de regresión corresponde a los integrantes del Tec.

La interfaz contiene un formulario para describir el anuncio, un panel de resultados y una sección de exploración. El esquema del informe representa esta distribución de la interfaz implementada.

El usuario selecciona ubicación, características del alojamiento y del anfitrión y amenidades. Al pulsar «Calcular resultados», obtiene dos salidas: la recomendación del anuncio mediante la red neuronal de Andes con umbral de 0,63, y el precio estimado por noche mediante la regresión lineal múltiple del Tec.

El criterio de referencia de la clasificación es una calificación de al menos 4,8 entre anuncios con diez o más reseñas. Las entradas de clasificación que no aparecen en el formulario se completan con sus metadatos; la ubicación se aproxima mediante las coordenadas del barrio seleccionado.

La regresión utiliza 15 variables, todas obtenidas explícitamente del formulario, y conserva la codificación aprendida durante su entrenamiento. El precio publicado se usa para calcular la recomendación; no se utiliza para estimar el precio. La interfaz incluye baño compartido, número de anuncios del anfitrión, meses como usuario y disponibilidad.

## Integración y validación, 1 de diciembre de 2026

- [Tablero en AWS con IP elástica](http://32.201.240.192:8050).
- [Captura de ambos modelos en funcionamiento](../etapa-6-despliegue/evidencias/tablero_integrado_tec_andes.png).
- Con los valores iniciales: 50,1 % y «No recomendado»; precio estimado: USD 198,44.
- La exportación reproduce las métricas del notebook del Tec: MAE de USD 105,98, RMSE de USD 173,56 y R² de 0,545.
- Se verificó que guardar y recargar el modelo conserva sus predicciones. La entrada del tablero coincide con el pipeline del Tec en 100 casos de prueba.
- Ambos modelos se cargan desde archivos joblib previamente entrenados. La aplicación no entrena durante las consultas.

## Visualizaciones

1. Mapa de anuncios recomendados y no recomendados.
2. Precio mediano por tipo de habitación.
3. Porcentaje de anuncios recomendados por tipo de habitación y anfitrión.

El filtro de zona actualiza los tres gráficos. Las visualizaciones describen los datos observados; el formulario utiliza las probabilidades del modelo de clasificación.

## Archivos de la aplicación

Las fuentes se mantienen en `etapa-6-despliegue/app` para que el mismo código documentado sea el que se construye y ejecuta con Docker: `app.py`, `logic.py`, `features.py`, `assets`, `data`, `modelos` y `requirements.txt`.

El exportador reproducible del modelo de precio se encuentra en `etapa-4a-modelos-tec/exportar_modelo_precio_tec.py`.
