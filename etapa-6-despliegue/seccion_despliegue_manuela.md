# Despliegue y mantenimiento

**Responsable: Manuela Torres.**

Se desplegó en AWS EC2 el tablero desarrollado por Nicole, integrando
el modelo y el umbral de decisión de 0,63 evaluados por Manuela.
La aplicación carga el modelo previamente entrenado desde un archivo
joblib y sus metadatos; el entrenamiento se realiza fuera del tablero.

Se utilizó una instancia t3.small con Ubuntu 24.04 LTS. Docker
empaqueta Python 3.14, las dependencias, el código, los datos y el
modelo. Gunicorn ejecuta la aplicación con un usuario sin privilegios
de administrador.

Para reproducir el despliegue, se instala Docker y Docker Compose,
se descarga la rama aporte-manuela del repositorio y se ingresa
a la carpeta etapa-6-despliegue. Allí se ejecuta:

```bash
sudo docker compose config
sudo docker compose up -d --build
sudo docker compose ps
```

El grupo de seguridad permite SSH desde la IP del administrador
y acceso público al puerto TCP 8050. Compose comprueba periódicamente
la respuesta de la aplicación y configura su reinicio mediante
la política unless-stopped.

Se verificó el estado healthy, la carga de 18.834 anuncios, las tres
visualizaciones y dos predicciones desde la dirección pública:
50,1 % («No recomendado») y 82,4 % («Recomendado»).

**Acceso validado:** http://98.81.131.51:8050  
**IP privada:** 172.31.17.126.

El servicio requiere que el laboratorio y la instancia estén activos.
La IP pública debe actualizarse si cambia al reiniciar la instancia.
Las instrucciones completas y los soportes están en el README
y la carpeta evidencias de esta etapa.

![Instancia, usuario de AWS y direcciones IP](evidencias/aws_instancia.png)

![Tablero público realizando una predicción](evidencias/tablero_recomendado.png)