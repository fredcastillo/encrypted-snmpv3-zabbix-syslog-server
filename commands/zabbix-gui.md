# Zabbix — operación desde la interfaz web

La interfaz web se abre en Firefox ESR dentro de la consola VNC del nodo Docker en GNS3, en `http://127.0.0.1/zabbix/`.

## Hosts monitoreados

| Nombre del host en Zabbix | Dirección de interfaz SNMP |
|---|---:|
| `R1-FRED` | `10.21.75.1` |
| `SW1-FRED` | `10.21.75.2` |
| `FGT-FRED` | `203.0.113.22` |

Los nombres de los objetos en Zabbix son etiquetas de la aplicación y no tienen que ser iguales a los hostnames del dispositivo. Las credenciales SNMPv3 se configuran como `zabbix`, `authPriv`, SHA y AES; no se incluyen secretos aquí.

## Comprobación de datos

- **Data collection → Hosts:** comprobar los tres hosts y el estado SNMP.
- **Monitoring → Latest data:** filtrar por host e inspeccionar disponibilidad, interfaces y tráfico que los dispositivos expongan.
- **Monitoring → Problems:** comprobar el evento de caída de Gi0/2 y su recuperación.

## Alerta de Gi0/2

El item de estado operacional de Gi0/2 estaba deshabilitado al principio. Al habilitarlo, el usuario confirmó que se corrigió el comportamiento de la alerta. La key exacta del item y la expresión final no se conservaron en el material disponible; no se incluye una expresión supuesta.

Secuencia de demostración:

1. Confirmar que Gi0/2 está `up` y que el trigger está en OK.
2. En SW1, ejecutar `shutdown` en `GigabitEthernet0/2`.
3. Esperar la siguiente consulta SNMP y mostrar el problema en **Monitoring → Problems**.
4. Ejecutar `no shutdown` y comprobar la recuperación del evento.

## Alcance de los informes

No se configuró un generador personalizado de informes PDF. Zabbix almacena los valores recolectados y los muestra mediante Latest data, gráficos, dashboards y Problems/Events. Los informes programados o personalizados requerirían una configuración adicional que no forma parte de lo verificado en esta práctica.
