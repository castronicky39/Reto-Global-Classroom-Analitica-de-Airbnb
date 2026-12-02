# 6 Despliegue y mantenimiento

Responsable: Manuela Torres

Se desplegó en AWS EC2 el tablero desarrollado por Nicole. La aplicación integra la clasificación de Andes, con umbral de 0,63 evaluado por Manuela, y la regresión de precio del Tec. Ambos modelos y su preprocesamiento se cargan desde archivos joblib previamente entrenados.

Se utilizó una instancia t3.small con Ubuntu 24.04 LTS. Docker incluye Python 3.14, las dependencias, los datos y los modelos. Gunicorn ejecuta el tablero con un usuario sin privilegios de administrador.

Para reproducir el despliegue, se instalan Git, Docker y Docker Compose; se descarga la rama aporte-manuela del repositorio y se ingresa a etapa-6-despliegue. Allí se ejecutan:

```bash
sudo docker compose config
sudo docker compose up -d --build
sudo docker compose ps
```

El grupo de seguridad permite SSH desde la IP del administrador y acceso público al puerto TCP 8050. Compose comprueba periódicamente la respuesta de la aplicación y configura su reinicio mediante unless-stopped.

Se verificaron la carga de 18.834 anuncios, las tres visualizaciones y, con los valores iniciales, 50,1 % («No recomendado») y USD 198,44 por noche. La actualización se validó en AWS el 1 de diciembre de 2026.

Acceso con IP elástica: http://32.201.240.192:8050

IP privada: 172.31.17.126

Usuario de AWS: MANUELA_TORRES_ESCOBAR

La disponibilidad requiere que el laboratorio y la instancia estén activos. La IP elástica se conserva mientras siga reservada y asociada. Las instrucciones y evidencias están en el README de despliegue.

[Instrucciones completas](README.md).

![Instancia de EC2 con IP elástica, IP privada y usuario de AWS](evidencias/aws_instancia_ip_elastica.png)

Figura 1. Instancia activa, usuario de AWS, IP elástica e IP privada.

![Tablero en AWS con ambos modelos](evidencias/tablero_integrado_tec_andes.png)

Figura 2. Tablero en AWS con clasificación de Andes y precio estimado del Tec.
