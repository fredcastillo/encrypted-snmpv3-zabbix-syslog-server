# 05 — Syslog centralizado

## Diseño

El contenedor escucha en UDP 514 mediante `scripts/server/syslog-recv.py`. Cada datagrama se identifica por IP de origen y se escribe en `/var/log/network/<IP>.log`. El receptor añade la hora local ISO-8601 y conserva el texto del mensaje recibido.

| Origen | Archivo |
|---|---|
| R1 `10.21.75.1` | `/var/log/network/10.21.75.1.log` |
| SW1 `10.21.75.2` | `/var/log/network/10.21.75.2.log` |
| FortiGate `203.0.113.22` | `/var/log/network/203.0.113.22.log` |

## Cisco

R1 envía a `10.21.75.10` con interfaz de origen Gi2/0; SW1 utiliza VLAN 1 como origen. Los timestamps de Cisco se configuraron con milisegundos, hora local y zona horaria. Para generar un evento fiable de demostración se utilizó `configure terminal` seguido de `end`.

No utilizar el evento `shutdown/no shutdown` de Gi0/2 como prueba Syslog: en las pruebas compartidas no produjo el mensaje `%LINK-3-UPDOWN` esperado.

## FortiGate

Se habilitó el envío de Syslog remoto hacia `10.21.75.10` desde Log & Report → Log Settings. Se generó un evento administrativo mediante la GUI y el servidor lo recibió desde `203.0.113.22`.

## Decisión de implementación

Se intentó integrar Rsyslog, pero el proceso no pudo leer su archivo de configuración por errores `Permission denied`. La causa no quedó determinada. Se sustituyó por el receptor Python propio, que sí escuchó UDP 514 y creó el archivo de prueba. Por eso Rsyslog no forma parte del diseño final documentado.

## Limitaciones

Syslog viaja por UDP sin cifrado de transporte. El receptor no implementa autenticación del emisor, retención ni rotación de logs. La solución se limita a una red aislada de laboratorio; para producción deben implementarse controles de origen, almacenamiento y transporte seguro.
