# SW1-20252175 — comandos

**Consola:** Cisco IOSvL2, modo privilegiado `#` o configuración global `(config)#`.

## Identificación y capa 2

```cisco
show version
show ip interface brief
show vlan brief
show interfaces GigabitEthernet0/0 switchport
show mac address-table
show running-config | include hostname
```

## SNMPv3

```cisco
show snmp user
show snmp group
show access-lists 10
show running-config | include snmp|access-list
```

El usuario observado fue `zabbix`, autenticación SHA y privacidad AES128; el grupo `ZABBIX-GROUP` utilizó `v3 priv`, vista de lectura `ZABBIX-VIEW` y ACL 10.

## Syslog

```cisco
show logging
show logging | include Logging to|Trap|Source|sent|dropped
show running-config | include logging|service timestamps
configure terminal
end
```

## NTP autenticado

```cisco
show clock detail
show ntp status
show ntp associations
show ntp associations detail
show running-config | include ntp
```

La asociación debe indicar `authenticated`. Para corregir la asociación durante la práctica se utilizó:

```cisco
configure terminal
no ntp server 10.21.75.10
ntp server 10.21.75.10 key 10 prefer
end
write memory
```

La clave simétrica ID 10 no se incluye. Después de cambiar la asociación, esperar varios ciclos de sondeo y verificar que `reach` crece y que el reloj permanece sincronizado.

## Evento de alerta

```cisco
configure terminal
interface GigabitEthernet0/2
 shutdown
end
```

Después de observar el problema en Zabbix:

```cisco
configure terminal
interface GigabitEthernet0/2
 no shutdown
end
```
