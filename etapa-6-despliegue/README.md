# Etapa 6 — Despliegue en AWS con Docker

Responsable del despliegue: Manuela Torres.

- [Informe actualizado en PDF](Seccion%206%20-%20Despliegue%20Manuela.pdf).
- [Informe editable en Word](Seccion%206%20-%20Despliegue%20Manuela.docx).
- [Texto del informe](seccion_despliegue_manuela.md).

## Aplicación y contribuciones

El tablero permite describir un alojamiento de Airbnb en Nueva York,
estimar su precio por noche y calcular si pertenece a la categoría «recomendado».

Nicole desarrolló el modelo de clasificación original y el tablero.
Manuela evaluó el umbral de decisión, integró el modelo resultante
en el tablero y realizó el despliegue con Docker en AWS.
Los integrantes del Tec desarrollaron la regresión lineal múltiple de precio.
Manuela reprodujo su pipeline, exportó el modelo y lo conectó al formulario
en la actualización del 1 de diciembre de 2026.

Se utiliza un umbral de 0,63, seleccionado en validación mediante
F0,5 para dar mayor peso a la precisión. El modelo se carga desde
un archivo joblib previamente entrenado.

La regresión del Tec también se carga desde un archivo joblib previamente
entrenado. Utiliza 15 variables del formulario y su propia codificación.
El precio publicado es una entrada de la clasificación, pero no de la regresión.
La aplicación no entrena ninguno de los modelos durante las consultas.

La etiqueta objetivo se define para anuncios con al menos 10 reseñas:
«recomendado» corresponde a una calificación de 4,8 o más.

## Infraestructura utilizada

- Instancia: airbnb-manuela.
- ID: i-09623f042fd6a8db4.
- Usuario de AWS: MANUELA_TORRES_ESCOBAR.
- Región: us-east-1.
- Sistema operativo: Ubuntu 24.04 LTS.
- Tipo de instancia: t3.small.
- IP pública elástica: 32.201.240.192.
- IP privada: 172.31.17.126.
- Puerto de la aplicación: TCP 8050.
- Servidor de aplicación: Gunicorn.
- Python del contenedor: 3.14.

URL actual: http://32.201.240.192:8050

La disponibilidad depende de que el laboratorio y la instancia estén
activos. La dirección se conserva mientras la IP elástica siga reservada
y asociada a esta instancia. Las capturas anteriores conservan la IP utilizada
en su fecha de validación.

## Reproducción del despliegue

En una instancia Ubuntu, instalar Git, Docker y Compose:

```bash
sudo apt update
sudo apt install -y git docker.io docker-compose-v2
sudo systemctl enable --now docker
```

Configurar el grupo de seguridad de EC2:

- SSH, puerto 22: acceso desde la IP del administrador.
- TCP, puerto 8050: acceso público para consultar el tablero.

Descargar la rama que contiene la aplicación:

```bash
git clone --branch aporte-manuela --single-branch https://github.com/castronicky39/Reto-Global-Classroom-Analitica-de-Airbnb.git repositorio-airbnb
cd repositorio-airbnb/etapa-6-despliegue
```

Revisar la configuración, construir e iniciar el contenedor:

```bash
sudo docker compose config
sudo docker compose up -d --build
```

Comprobar el estado y los mensajes de la aplicación:

```bash
sudo docker compose ps
sudo docker compose logs --tail=30 tablero
```

Abrir en el navegador:

```text
http://IP_PUBLICA_DE_LA_INSTANCIA:8050
```

El Dockerfile instala las dependencias y copia la aplicación, los datos,
los dos modelos y sus metadatos. El proceso se ejecuta con un usuario sin
privilegios de administrador.

Compose publica el puerto 8050, configura la política de reinicio
unless-stopped y comprueba periódicamente que la página responda.

## Validación realizada

- Contenedor en estado healthy.
- Modelo y datos cargados correctamente: 18.834 anuncios para el tablero.
- Acceso desde la dirección pública de AWS.
- Formulario conectado al modelo y al umbral de decisión de 0,63.
- Regresión del Tec conectada al formulario: precio estimado inicial de USD 198,44.
- Mapa y dos gráficos disponibles en la sección de exploración.

Se conservaron los valores iniciales del formulario y se cambió
únicamente el tipo de anfitrión:

| Anfitrión | Estimación del modelo | Resultado |
|---|---:|---|
| Regular | 50,1 % | No recomendado |
| Superanfitrión | 82,4 % | Recomendado |

Estas pruebas verifican la interacción del formulario con el modelo.
La evaluación predictiva se encuentra en el análisis de umbrales
de Manuela.

La actualización del 1 de diciembre de 2026 se comprobó en la IP elástica
con el resultado de clasificación de 50,1 % y el precio de USD 198,44.
El modelo de precio reproduce el notebook del Tec: MAE de USD 105,98,
RMSE de USD 173,56 y R² de 0,545. El MAE resume el error medio de prueba;
no es un intervalo de confianza para una predicción individual.

Para reproducir la exportación, desde la raíz del repositorio y con las
versiones de dependencias de `app/requirements.txt`, ejecutar:

```bash
python etapa-4a-modelos-tec/exportar_modelo_precio_tec.py
```

Se utilizan `etapa-2-ingenieria-de-datos/xoxo_gossip_girl_clean.csv` y la
configuración de regresión final de `etapa-4a-modelos-tec/XOXO_FINAL_ML.ipynb`.
El script conserva la partición 80/20 y la semilla 42, verifica las métricas
guardadas en el notebook y comprueba la igualdad de las predicciones tras
recargar el archivo. Genera en `app/modelos`:

- `modelo_precio_tec.joblib`.
- `metadatos_precio_tec.json`, con columnas, métricas, versiones y huellas SHA-256.

En la validación local se compararon 100 filas de entrada del tablero con
las predicciones directas del pipeline. También se probaron los callbacks
HTTP de Dash, las tres visualizaciones, el filtro por zona y las validaciones
de campos incompletos o incoherentes.

## Evidencias

- [Instancia, usuario de AWS e IP elástica actual](evidencias/aws_instancia_ip_elastica.png)
- [Configuración inicial de la instancia, 30 de noviembre](evidencias/aws_instancia.png)
- [Estado de Docker y logs](evidencias/docker_funcionando.png)
- [Predicción: no recomendado](evidencias/tablero_no_recomendado.png)
- [Predicción: recomendado](evidencias/tablero_recomendado.png)
- [Visualizaciones](evidencias/tablero_visualizaciones.png)
- [Integración Tec y Andes en la IP elástica, 1 de diciembre de 2026](evidencias/tablero_integrado_tec_andes.png)

## Actualización y mantenimiento

Desde la carpeta etapa-6-despliegue del repositorio en AWS:

```bash
git pull --ff-only
sudo docker compose up -d --build
sudo docker compose ps
```

Para consultar los mensajes recientes:

```bash
sudo docker compose logs --tail=50 tablero
```

Para detener y retirar el contenedor y la red de Compose:

```bash
sudo docker compose down
```
