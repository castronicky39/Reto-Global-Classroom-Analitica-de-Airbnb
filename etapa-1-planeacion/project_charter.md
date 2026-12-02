# 1 Planeación del proyecto Airbnb Nueva York

**Situación y usuario.** Los anfitriones de Airbnb en Nueva York necesitan orientar sus tarifas y comparar las características de sus anuncios. El proyecto propone un tablero que combine análisis descriptivo, estimación del precio por noche y clasificación de alojamientos, para apoyar esas decisiones con datos.

**Preguntas de negocio.** 1. ¿Cuál es el precio por noche estimado para un alojamiento según sus características? 2. ¿Qué características se asocian con precios mayores y qué recomendaciones permiten formular? 3. ¿Cómo clasificar los anuncios en recomendados o no recomendados?

**Objetivos SMART.** Para el 30 de noviembre de 2026: (1) disponer de una base limpia sin valores faltantes ni identificadores duplicados; (2) comparar modelos estadísticos y redes neuronales mediante MAE y R² para precio, y AUC, precisión, recall y F1 para clasificación, con soportes de MLflow para los experimentos de Andes; (3) entregar un tablero Dash con tres visualizaciones y consultas predictivas a modelos serializados, desplegado con Docker en AWS; y (4) documentar las etapas en secciones de máximo una página, con código y aportes individuales respaldados en Git.

**Alcance y restricciones.** Se utilizan anuncios de Nueva York de septiembre de 2026. Los precios publicados y las asociaciones observadas no representan ingresos garantizados ni efectos causales. Andes define recomendación por calificación de al menos 4.8 en anuncios con diez o más reseñas; la clasificación del Tec estudia demanda y debe distinguirse. La disponibilidad del tablero depende del laboratorio de AWS. El tablero utiliza la base limpia seleccionada e integra la regresión de precio del Tec y la clasificación de Andes.

**Cronograma de entregas y responsabilidades.** Todos los integrantes participan en el análisis de negocio y en la presentación.

| Fecha | Actividad y entregable | Responsable |
|---|---|---|
| 23 nov. | Extracción y limpieza de datos | Equipo Tec |
| 30 nov. | Exploración y modelos estadísticos | Equipo Tec |
| 30 nov. | Red neuronal y tablero | Nicole |
| 30 nov. | Evaluación del umbral y despliegue | Manuela Torres |
| 30 nov. | Negocio, evaluación e integración del informe | Todo el equipo |
| 3 dic. | Sustentación y demostración del producto | Todo el equipo |

**Referencias.** Inside Airbnb. Datos de Nueva York, septiembre de 2026. https://insideairbnb.com/get-the-data/. Rodríguez, A. X. y Pérez, J. F. (2026). Reto Global Classroom - Analítica de Airbnb. Consigna del proyecto.
