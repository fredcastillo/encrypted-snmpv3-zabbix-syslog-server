# Servidor Docker — comandos

Distinguir siempre entre el **host de GNS3** (`gns3@gns3vm`) y la **consola del contenedor** (`/ #`). Los comandos `docker build`, `docker ps` y `docker images` se ejecutan en el host, nunca dentro del contenedor.

## Host de GNS3

```bash
cd ~/zabbix-v4
docker images --format '{{.Repository}}:{{.Tag}}  {{.ID}}' | grep -i zabbix
docker build -t fredcastillo/zabbix-server:latest .
docker tag fredcastillo/zabbix-server:latest zabbix:7.0-v4
docker ps --format '{{.Names}}  {{.Image}}  {{.ID}}'
```

La construcción final deriva `fredcastillo/zabbix-server:base`. La imagen base conserva los componentes originales; el build V4 añade Chrony, el receptor Syslog y su configuración de Supervisor.

## Configuración IP del nodo Docker en GNS3

Desde **GNS3 → clic derecho en el nodo → Edit config**, se utilizó:

```text
auto eth0
iface eth0 inet static
    address 10.21.75.10
    netmask 255.255.255.0
    gateway 10.21.75.1
```

## Consola del contenedor

```sh
cat /etc/os-release
ip -4 addr show eth0
ip route
ps aux
ss -lnup
zabbix_server -V
snmpwalk --version
chronyc tracking
chronyc sources -v
chronyc clients
```

## Consultas SNMPv3

Las consultas realizadas usan Net-SNMP, SHA y AES. Reemplazar localmente los marcadores por las claves correctas; no publicar la cadena resultante:

```sh
snmpwalk -v3 -l authPriv -u zabbix -a SHA -A '<SNMP_AUTH_PASSWORD>' -x AES -X '<SNMP_PRIV_PASSWORD>' 10.21.75.1 1.3.6.1.2.1.1.5
snmpwalk -v3 -l authPriv -u zabbix -a SHA -A '<SNMP_AUTH_PASSWORD>' -x AES -X '<SNMP_PRIV_PASSWORD>' 10.21.75.2 1.3.6.1.2.1.1.5
snmpwalk -v3 -l authPriv -u zabbix -a SHA -A '<SNMP_AUTH_PASSWORD>' -x AES -X '<SNMP_PRIV_PASSWORD>' 203.0.113.22 1.3.6.1.2.1.1.5
```

## Syslog

```sh
ps aux | grep '[s]yslog-recv'
ss -lnup | grep ':514'
ls -l /var/log/network/
tail -n 5 /var/log/network/10.21.75.1.log
tail -n 5 /var/log/network/10.21.75.2.log
tail -n 5 /var/log/network/203.0.113.22.log
```

## NTP

```sh
ps aux | grep '[c]hronyd'
ss -lnup | grep ':123'
chronyc tracking
chronyc clients
tail -n 10 /var/log/supervisor/chrony.log
tail -n 10 /var/log/supervisor/syslog-recv.log
```

El contenedor tiene utilidades BusyBox: no asumir que `logger -n`, `ps -C` o `ls --time-style` están disponibles.
