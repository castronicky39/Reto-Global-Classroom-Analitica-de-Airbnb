# 7. Evaluación de negocio

Aporte: Manuela Torres

## ¿Cómo estimar el precio por noche?

La regresión del Tec obtuvo un R² de 0,545 y un error absoluto medio de USD 105,98 en prueba. Permite orientar una estimación inicial, aunque el error es importante al fijar una tarifa particular. El formulario del tablero utiliza esta regresión para estimar el precio por noche según las características del alojamiento, sin usar el precio publicado como entrada. En la validación del 1 de diciembre de 2026, los valores iniciales produjeron USD 198,44. El gráfico de precios medianos por tipo de habitación aporta una referencia descriptiva.

## ¿Qué factores se relacionan con precios mayores?

La exploración muestra diferencias por zona y tipo de alojamiento, y asociaciones con capacidad, habitaciones, baños y distancia al centro. Manhattan presenta una mediana de USD 258 por noche, frente a USD 157 en Brooklyn. Para orientar una tarifa conviene comparar alojamientos de características similares. Estas asociaciones no demuestran que agregar una amenidad produzca un aumento del precio o de los ingresos.

## ¿Cómo clasificar los alojamientos en recomendados o no recomendados?

Andes define como recomendado un anuncio con calificación de 4,8 o más entre aquellos con al menos diez reseñas. Este criterio representa satisfacción y se distingue del criterio de demanda utilizado por la clasificación del Tec.

Mi aporte consistió en comparar 91 umbrales en validación y seleccionar 0,63 mediante F0,5, priorizando la precisión. En prueba, frente al umbral 0,50, la precisión aumentó de 74,97 % a 79,10 % y los falsos positivos disminuyeron de 246 a 163. Como contrapartida, el recall bajó de 76,29 % a 63,87 % y los falsos negativos aumentaron de 229 a 349.

El formulario aplica el umbral seleccionado. El mapa y el gráfico por tipo de anfitrión permiten explorar las etiquetas históricas. La decisión favorece recomendaciones más selectivas, aceptando omitir más alojamientos que cumplen el criterio.

## Lecciones aprendidas

Es necesario elegir las métricas según los errores que se desea reducir, seleccionar el umbral en validación y reservar prueba para evaluarlo. Las mejoras de precisión deben presentarse junto con las pérdidas de recall. También es fundamental mantener coherencia entre datos, etiquetas e informe y distinguir asociaciones estadísticas de efectos causales.
