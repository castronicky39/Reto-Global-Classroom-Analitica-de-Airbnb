# Etapa 2 — Extracción, limpieza y transformación de datos

## Versión utilizada en el producto

El conjunto utilizado en la exploración, los modelos del Tec y Andes y como origen de los datos del tablero es `xoxo_gossip_girl_clean.csv`.

| Archivo | Filas | Columnas | Uso |
|---|---:|---:|---|
| `xoxo_gossip_girl_clean.csv` | 18.834 | 48 | Base utilizada; conserva cinco variables categóricas |
| `xoxo_gossip_girl_clean_codificado.csv` | 18.834 | 278 | Exportación adicional con one-hot encoding |
| `airbnb_nyc_limpio.csv` | 19.203 | 61 | Versión alternativa conservada como antecedente |
| `airbnb_nyc_codificado.csv` | 19.203 | 119 | Codificación de la versión alternativa |

Las cifras corresponden a procedimientos de limpieza distintos. No debe describirse el cambio de 19.203 a 18.834 filas como una única eliminación de registros: también cambian las variables y su tratamiento.

## Reporte y cuadernos

- [Reporte de la versión utilizada](Seccion%202%20-%20Limpieza%20utilizada.pdf).
- `xoxo_gossip_girl_CLEAN_DATA_v2.ipynb`: procedimientos documentados para la versión utilizada.
- `etapa2 datos.ipynb`: procedimiento de la versión alternativa `airbnb_nyc`.
- `Etapa 2 - Ingeniería de datos G6.pdf`: reporte asociado a la alternativa de 19.203 filas, no a la base xoxo utilizada posteriormente.

Para la entrega final, la sección de limpieza que corresponde a los análisis y modelos es `Seccion 2 - Limpieza utilizada.pdf`. El reporte G6 anterior se conserva como antecedente, claramente identificado.

## Comprobaciones de los CSV guardados

Se comprobaron, el 30 de noviembre de 2026, cero valores nulos y cero duplicados de `id` en los cuatro archivos. La base xoxo limpia tiene 43 columnas numéricas y cinco categóricas; su precio mínimo es USD 17,70 y el máximo USD 1.883,33.

La comprobación corresponde a los archivos guardados, no a una nueva ejecución completa del cuaderno. Algunas salidas intermedias almacenadas en CLEAN_DATA_v2 muestran dimensiones de estados distintos; las dimensiones finales de este README se verificaron directamente sobre los CSV.

## Criterios de limpieza documentados

Se retiran columnas vacías y redundantes, datos de recolección y variables que contienen el precio. Se eliminan anuncios sin precio, se imputan baños, habitaciones y camas con medianas de grupos comparables y se transforman textos, tiempos del anfitrión, licencias y amenidades. Los filtros de atípicos y coherencia se describen en el cuaderno.

La imputación de calificaciones no se usa para definir como recomendados a anuncios sin reseñas: el modelo de Andes restringe la etiqueta a anuncios con al menos diez reseñas. Para el modelado se conserva la base con categorías; los encoders y escaladores de los pipelines se ajustan con entrenamiento.

## Limitaciones y reproducibilidad

- La imputación de la limpieza antecede al particionado. Esto se distingue del ajuste posterior de encoders y escaladores dentro de los pipelines.
- Los estudios con cero habitaciones se trataron como faltantes y se imputaron; esta decisión limita la interpretación de esa variable.
- CLEAN_DATA_v2 carga un archivo llamado `XOXO_GOSSIP_GIRL_MESSY.csv`, que no está incluido con ese nombre en esta carpeta. Se conserva `listings.csv.gz`; debe verificarse y documentarse la equivalencia de la entrada antes de adaptar las lecturas y afirmar una reproducción completa de la limpieza.
- La copia de CSV que el notebook del Tec carga manualmente en Colab como `xoxo_gossip_girl_clean (2).csv` corresponde a la versión xoxo; el sufijo del nombre no indica una tercera limpieza.
