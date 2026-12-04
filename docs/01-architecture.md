# 01 — Arquitectura

## Resumen

La topología contiene un Cisco 7200 (R1), un Cisco IOSvL2 (SW1), un FortiGate VM64-KVM y un servidor de monitoreo Docker. Una VPCS representa un equipo final de pruebas. R1 separa el enlace de tránsito FortiGate y la LAN; SW1 concentra el servidor y la VPCS.

## Flujos

- **Administración/monitoreo SNMP:** servidor `10.21.75.10` hacia R1 `.1`, SW1 `.2` y FortiGate `203.0.113.22` por UDP 161.
- **Syslog:** R1, SW1 y FortiGate hacia `10.21.75.10:514/UDP`.
- **NTP:** R1 y SW1 hacia `10.21.75.10:123/UDP` con autenticación simétrica; FortiGate utiliza el mismo servicio sin reutilizar la clave Cisco.
- **Interfaz web:** Zabbix en Firefox ESR mediante la consola VNC del nodo Docker.

## Conexiones GNS3

| Origen | Interfaz | Destino | Interfaz |
|---|---|---|---|
| FortiGate | `port2` | R1 | `GigabitEthernet1/0` |
| R1 | `GigabitEthernet2/0` | SW1 | `GigabitEthernet0/0` |
| SW1 | `GigabitEthernet0/1` | Servidor Docker | `eth0` |
| SW1 | `GigabitEthernet0/2` | VPCS | `Ethernet` |

## Diagrama editable

El archivo Mermaid está en [`../topology/network-topology.mmd`](../topology/network-topology.mmd).
