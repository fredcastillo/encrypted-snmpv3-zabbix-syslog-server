# 07 — Servidor Docker

## Imagen base

La imagen V4 deriva de `fredcastillo/zabbix-server:base`, una imagen previamente creada por el autor. La imagen base aporta Zabbix Server, MariaDB, Apache/PHP, Net-SNMP, Zabbix Agent 2 y el entorno VNC. En esta práctica no se reemplazaron `entrypoint.sh`, `db-init.sh`, `gui.sh` ni el mecanismo de inicialización de la base de datos.

## Cambios V4

- Instalación de Chrony 4.3.
- Adición del receptor `syslog-recv.py`.
- Configuración `chrony-lab.conf` y archivo local de claves Chrony.
- Inclusión `supervisord-v4.conf` para iniciar el receptor Python y Chrony.
- Persistencia de `/var/log/network` configurada en la plantilla GNS3, según confirmación del usuario.
- IP estática `10.21.75.10/24` aplicada por la configuración de red del nodo GNS3.

## Arranque

Supervisor ejecuta dos programas nuevos. Chrony crea `/run/chrony` y `/var/lib/chrony`, ajusta propietario/permisos y arranca con `-x`. El receptor crea `/var/log/network` y escucha en `0.0.0.0:514`.

## Build

Ejecutar en el host GNS3, desde el directorio del build:

```bash
docker build -t fredcastillo/zabbix-server:latest .
docker tag fredcastillo/zabbix-server:latest zabbix:7.0-v4
```

El build necesita un archivo local `chrony.keys`; ese archivo no está en Git. Se prepara localmente usando el formato mostrado en `chrony.keys.example` y la misma clave configurada en ambos Cisco. No publicar la imagen final porque contiene esa clave.

## Persistencia y acceso

El volumen `/var/lib/mysql` conserva la base de datos Zabbix. `/etc/network` se utiliza para la configuración de red de GNS3. `/var/log/network` se añadió como directorio persistente para conservar los mensajes Syslog entre reinicios. Firefox se abre desde la consola VNC y apunta a `http://127.0.0.1/zabbix/`.
