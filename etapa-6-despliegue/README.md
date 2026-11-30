# Etapa 6 — Despliegue en AWS con Docker

Responsable del despliegue: Manuela Torres.

## Aplicación y contribuciones

El tablero permite describir un alojamiento de Airbnb en Nueva York
y estimar si pertenece a la categoría «recomendado».

Nicole desarrolló el modelo de clasificación original y el tablero.
Manuela evaluó el umbral de decisión, integró el modelo resultante
en el tablero y realizó el despliegue con Docker en AWS.

Se utiliza un umbral de 0,63, seleccionado en validación mediante
F0,5 para dar mayor peso a la precisión. El modelo se carga desde
un archivo joblib previamente entrenado.

La etiqueta objetivo se define para anuncios con al menos 10 reseñas:
«recomendado» corresponde a una calificación de 4,8 o más.

## Infraestructura utilizada

- Instancia: airbnb-manuela.
- ID: i-09623f042fd6a8db4.
- Usuario de AWS: MANUELA_TORRES_ESCOBAR.
- Región: us-east-1.
- Sistema operativo: Ubuntu 24.04 LTS.
- Tipo de instancia: t3.small.
- IP pública al validar: 98.81.131.51.
- IP privada: 172.31.17.126.
- Puerto de la aplicación: TCP 8050.
- Servidor de aplicación: Gunicorn.
- Python del contenedor: 3.14.

URL validada: http://98.81.131.51:8050

La disponibilidad depende de que el laboratorio y la instancia estén
activos. La IP pública puede cambiar al detener y volver a iniciar
la instancia; en ese caso debe consultarse nuevamente en EC2.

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
el modelo y sus metadatos. El proceso se ejecuta con un usuario sin
privilegios de administrador.

Compose publica el puerto 8050, configura la política de reinicio
unless-stopped y comprueba periódicamente que la página responda.

## Validación realizada

- Contenedor en estado healthy.
- Modelo y datos cargados correctamente: 18.834 anuncios para el tablero.
- Acceso desde la dirección pública de AWS.
- Formulario conectado al modelo y al umbral de decisión de 0,63.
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

## Evidencias

- [Instancia y usuario de AWS](evidencias/aws_instancia.png)
- [Estado de Docker y logs](evidencias/docker_funcionando.png)
- [Predicción: no recomendado](evidencias/tablero_no_recomendado.png)
- [Predicción: recomendado](evidencias/tablero_recomendado.png)
- [Visualizaciones](evidencias/tablero_visualizaciones.png)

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