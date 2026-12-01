# Evaluación del umbral de recomendación

Responsable: Manuela Torres.

Este aporte complementa el modelo de clasificación de Nicole.
Estudia el efecto de cambiar el umbral de decisión para priorizar
la precisión de las recomendaciones.

## Método

Se conserva la configuración de la red seleccionada por Nicole.
Se entrena una copia con el 60 % de los anuncios y se comparan
91 umbrales usando el 20 % de validación.

Se selecciona 0.63 por maximizar F0.5 en validación. Después se
comparan 0.50 y 0.63 sobre el mismo modelo y el 20 % de prueba.

La etiqueta conserva el criterio del equipo: calificación de al
menos 4.8 en anuncios con diez o más reseñas.

## Resultados en prueba

| Medida | Umbral 0.50 | Umbral 0.63 |
|---|---:|---:|
| Precisión | 74.97 % | 79.10 % |
| Recall | 76.29 % | 63.87 % |
| F0.5 | 0.7523 | 0.7550 |
| Falsos positivos | 246 | 163 |
| Falsos negativos | 229 | 349 |

El nuevo corte reduce 83 recomendaciones equivocadas, pero descarta
120 anuncios recomendables adicionales. La mejora de F0.5 es pequeña
y no se ha comprobado significancia estadística.

## Reproducción

Desde la raíz del repositorio, con Python 3.14:

1. Crear el entorno: `py -3.14 -m venv .venv`.
2. Instalar dependencias:
   `.\.venv\Scripts\python.exe -m pip install -r requirements-analisis.txt`
3. Abrir `evaluacion_umbrales_manuela.ipynb`, seleccionar el kernel
   `.venv` y ejecutar las celdas en orden.

Para abrir MLflow desde la raíz:

`.\.venv\Scripts\python.exe -m mlflow ui --backend-store-uri "sqlite:///etapa-4b-modelos-andes/aporte-manuela/resultados/mlflow.db" --host 127.0.0.1 --port 5000`

El notebook genera las corridas locales. Los CSV y las capturas
incluidos en `resultados/` respaldan la ejecución documentada.

## Alcance y limitaciones

La limpieza procede del equipo; sus imputaciones no se reestimaron
solo con entrenamiento. La partición es por anuncio y no garantiza
separación de anfitriones.

Se utiliza la misma partición de prueba del estudio del equipo:
no constituye una validación externa. Los resultados corresponden
a anuncios con historial y no acreditan desempeño en anuncios nuevos.