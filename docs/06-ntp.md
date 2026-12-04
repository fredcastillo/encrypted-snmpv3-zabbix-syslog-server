# 06 — NTP y sincronización horaria

## Servidor Chrony

El servicio Chrony 4.3 escucha en UDP 123. Su archivo de configuración aplica `local stratum 10`, permite clientes de `10.21.75.0/24` y `203.0.113.20/30` y utiliza `/etc/chrony/chrony-lab.keys`. El proceso se inicia con `chronyd -d -x`: la opción `-x` evita ajustar el reloj del sistema.

El contenedor utiliza la zona `America/Santo_Domingo`. El servidor sirve una referencia local para este entorno; no se ha documentado una fuente externa upstream sincronizada.

## R1 y SW1

Ambos Cisco utilizan key ID 10, autenticación NTP MD5, `ntp authenticate`, `ntp trusted-key 10` y el servidor `10.21.75.10`. Las salidas `show ntp associations detail` indicaron la asociación como `authenticated`.

R1 llegó a mostrar estado `synchronized`, stratum 11 y reach 377. SW1 presentó deriva y estado `SPIK` inicialmente. Se reconfiguró su asociación con `no ntp server 10.21.75.10` y `ntp server 10.21.75.10 key 10 prefer`; después mostró `synchronized`, estado `CTRL` y offset cercano a 35 ms, aunque con dispersión elevada inmediatamente después del reinicio de asociación.

## FortiGate

FortiGate utiliza el servidor `10.21.75.10` y se confirmó `synchronized: yes` con el servidor reachable. No utiliza la clave NTP simétrica de Cisco.

## Verificación

Cisco:

```cisco
show clock detail
show ntp status
show ntp associations
show ntp associations detail
```

Servidor:

```sh
chronyc tracking
chronyc sources -v
chronyc clients
```

FortiGate, desde CLI Console integrada en la GUI:

```text
diagnose sys ntp status
```

## Advertencias

La clave compartida del laboratorio es débil y no es apropiada para producción. El valor real se excluye del repositorio. Repetir `show ntp status` y `show ntp associations detail` en SW1 antes de grabar para asegurar estabilidad sostenida, bajo offset y reach creciente.
