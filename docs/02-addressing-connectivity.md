# 02 — Direccionamiento y conectividad

## Direccionamiento

La LAN `10.21.75.0/24` se deriva de la matrícula `20252175`. Las direcciones de infraestructura se asignan estáticamente para mantener los destinos de monitoreo y servicios estables. R1 conserva el servicio DHCP para el resto de la LAN, con `.1` a `.20` excluidas.

| Dispositivo | Dirección | Máscara |
|---|---:|---:|
| R1 Gi1/0 | `203.0.113.21` | `/30` |
| FortiGate port2 | `203.0.113.22` | `/30` |
| R1 Gi2/0 | `10.21.75.1` | `/24` |
| SW1 VLAN1 | `10.21.75.2` | `/24` |
| Servidor Docker | `10.21.75.10` | `/24` |
| VPCS | `10.21.75.20` | `/24` |

## DHCP

Pool observado en R1: `LAN-75`, red `10.21.75.0/24`, gateway `10.21.75.1`, DNS `1.1.1.1` y `8.8.8.8`, dominio `lab.local`. Se excluyen `10.21.75.1–10.21.75.19` y `10.21.75.20`. El contenedor y VPCS se configuran con IP estática; el servicio DHCP se conserva.

## Conectividad probada

- Servidor → `10.21.75.1`, `10.21.75.2` y `10.21.75.20`: respuestas satisfactorias en la prueba compartida.
- Servidor → `203.0.113.22`: respuestas satisfactorias, confirmando el retorno a través del FortiGate.
- VPCS → R1, SW1 y servidor: pings satisfactorios.
- R1 → FortiGate: ping satisfactorio.

Las capturas finales deben mostrar el estado actual de los enlaces, no reutilizar salidas antiguas.
