# Aporte de Manuela a la sección 4b

Para priorizar la precisión de las recomendaciones, se entrenó una
copia de la configuración seleccionada por Nicole utilizando únicamente
el 60 % de entrenamiento. Se conservaron la etiqueta objetivo y la
partición de datos. Sobre el 20 % de validación se compararon 91 umbrales
y se seleccionó 0,63 mediante F0,5.

En prueba, utilizando el mismo modelo para ambos umbrales, la precisión
pasó de 74,97 % con 0,50 a 79,10 % con 0,63. Los falsos positivos
disminuyeron de 246 a 163, mientras que el recall bajó de 76,29 %
a 63,87 % y los falsos negativos aumentaron de 229 a 349.

El cambio favorece recomendaciones más selectivas, con el costo de
omitir más alojamientos que cumplen el criterio. Los resultados y
artefactos quedaron registrados en MLflow. El modelo y el umbral
seleccionados se integraron al tablero desplegado en AWS.