# Aporte a la evaluación de negocio — Manuela Torres

## 1. ¿Cómo estimar el precio por noche?

La regresión del Tec obtuvo un R² de 0,545 y un error absoluto medio
de USD 105,98 en prueba. Puede orientar una estimación inicial, aunque
el error exige cautela al fijar la tarifa de un alojamiento particular.

El gráfico de precios medianos por tipo de habitación permite
contextualizar esa estimación. Queda pendiente integrar la regresión
al formulario del tablero para consultar directamente el precio estimado.

## 2. ¿Qué factores se relacionan con precios mayores?

La exploración muestra diferencias por zona y tipo de alojamiento,
y asociaciones con capacidad, habitaciones, baños y distancia al centro.
Por ejemplo, Manhattan presenta una mediana de USD 258 por noche,
frente a USD 157 en Brooklyn.

Estos hallazgos permiten comparar alojamientos de características
similares antes de establecer una tarifa. Las asociaciones observadas
no demuestran que agregar una amenidad produzca un aumento del precio
o de los ingresos.

## 3. ¿Cómo clasificar los alojamientos en recomendados o no recomendados?

El modelo de Andes utiliza como referencia una calificación de 4,8
o más entre anuncios con al menos diez reseñas. Este criterio mide
satisfacción y debe distinguirse del criterio de demanda utilizado
por la clasificación del Tec.

Mi aporte consistió en comparar 91 umbrales en validación y seleccionar
0,63 mediante F0,5, dando mayor peso a la precisión. En prueba, frente
al umbral 0,50, la precisión aumentó de 74,97 % a 79,10 % y los falsos
positivos disminuyeron de 246 a 163. A cambio, el recall bajó de
76,29 % a 63,87 % y los falsos negativos aumentaron de 229 a 349.

Esta decisión favorece recomendaciones más selectivas, aceptando que
algunos alojamientos que cumplen el criterio no serán recomendados.
El formulario del tablero aplica el umbral seleccionado. El mapa y
el gráfico por tipo de anfitrión permiten explorar las etiquetas
históricas de los anuncios.

## Lecciones aprendidas

- Elegir las métricas según los errores que se desea reducir.
- Seleccionar el umbral en validación y reservar prueba para evaluarlo.
- Explicar las pérdidas de recall junto con las mejoras de precisión.
- Mantener coherencia entre los datos, las etiquetas y el informe.
- Diferenciar asociaciones estadísticas de efectos causales.