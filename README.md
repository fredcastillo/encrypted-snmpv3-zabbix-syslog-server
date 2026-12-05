<div align="center">

<img src="assets/banner.svg" alt="Zabbix-syslog-NTP" width="100%">

<div align="center">``

# Secure Network Monitoring & Centralized Logging with Zabbix

![GNS3](https://img.shields.io/badge/Environment-GNS3-7d5fff?style=for-the-badge)
![Cisco](https://img.shields.io/badge/Network-Cisco%20IOS-1BA0D7?style=for-the-badge&logo=cisco&logoColor=white)
![FortiGate](https://img.shields.io/badge/Firewall-FortiGate%207.0.9-EE3124?style=for-the-badge)
![Zabbix](https://img.shields.io/badge/Monitoring-Zabbix%207.0-D40000?style=for-the-badge&logo=zabbix&logoColor=white)
![Docker](https://img.shields.io/badge/Services-Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![SNMP](https://img.shields.io/badge/Monitoring-SNMPv3%20authPriv-2ea44f?style=for-the-badge)

**Fred Sneyder Castillo Apolinar** · **Matrícula 20252175**  
**Asignatura:** Seguridad de Redes · **Entorno:** GNS3

</div>

## VIDEO DEMOSTRATIVO

<p align="center">
  <a href="https://youtu.be/QBomg99U4ZU">
    <img src="https://img.youtube.com/vi/QBomg99U4ZU/maxresdefault.jpg" alt="Ver video" width="960">
  </a>
</p>

## Descripción general

Este proyecto implementa una infraestructura de monitoreo seguro y registro centralizado para una red compuesta por un router Cisco, un switch Cisco, un firewall FortiGate y dos equipos finales de laboratorio. Un servidor Linux desplegado como contenedor Docker centraliza Zabbix, la recepción Syslog y el servicio horario Chrony.

El objetivo es ofrecer visibilidad del estado de los dispositivos y correlacionar sus eventos sin utilizar SNMPv1/v2c para la supervisión. Las consultas de monitoreo se realizan mediante SNMPv3 `authPriv`; R1 y SW1 restringen el origen de las consultas a la dirección del servidor mediante ACL. Los registros de los tres equipos de red llegan a un receptor Syslog UDP y se conservan en archivos separados por IP de origen. Chrony proporciona la referencia horaria del laboratorio y los Cisco utilizan autenticación NTP.

## Objetivos implementados

| Puntuación | Requisito | Implementación |
|---:|---|---|
| 1 pt | Direccionamiento y conectividad | LAN derivada de la matrícula `10.21.75.0/24`, hostnames con matrícula, enlaces y pruebas de conectividad. |
| 2 pts | SNMPv3 | `authPriv` con SHA-1 y AES-128; vista de solo lectura y ACL limitada al servidor en R1 y SW1; usuario SNMPv3 en FortiGate. |
| 2 pts | Zabbix | R1, SW1 y FortiGate agregados y entregando datos SNMP; alerta de caída para Gi0/2 de SW1. |
| 2 pts | Syslog | Eventos de R1, SW1 y FortiGate recibidos en el servidor y almacenados por IP de origen. |
| 2 pts | NTP | R1 y SW1 con NTP autenticado; FortiGate sincronizado con Chrony; marcas de tiempo locales en los registros. |
| 1 pt | Repositorio | README, configuraciones de dispositivos, scripts, comandos, documentación y evidencias. |

## Escenario

El equipo de operaciones necesita conocer la disponibilidad y el estado de los equipos de red, recibir alertas ante fallas de interfaces y conservar registros centralizados de los eventos. La arquitectura separa tres funciones:

- **Monitoreo:** Zabbix consulta periódicamente los dispositivos por SNMPv3 y presenta sus métricas en Latest data, gráficos y Problems.
- **Registro:** los dispositivos envían Syslog al servidor por UDP 514; el receptor Python crea un archivo por IP de origen.
- **Sincronización horaria:** Chrony escucha por UDP 123. R1 y SW1 autentican la asociación NTP mediante una clave simétrica; FortiGate utiliza el mismo servidor sin reutilizar la clave Cisco.

## Topología

```mermaid
flowchart TB
    FGT["FGT-20252175 · FortiGate VM64-KVM\nport2 · 203.0.113.22/30"]
    R1["R1-20252175 · Cisco 7200\nGi1/0 · 203.0.113.21/30\nGi2/0 · 10.21.75.1/24"]
    SW1["SW1-20252175 · Cisco IOSvL2\nVLAN 1 · 10.21.75.2/24"]
    ZBX["Docker monitoring server\n10.21.75.10/24\nZabbix · Syslog · Chrony"]
    PC["PC1 · VPCS\n10.21.75.20/24"]
    FGT <-->|"203.0.113.20/30"| R1
    R1 <-->|"LAN 10.21.75.0/24"| SW1
    SW1 <-->|"Gi0/1 ↔ eth0"| ZBX
    SW1 <-->|"Gi0/2 ↔ Ethernet"| PC
```

![GNS3 network topology](images/01-topology.png)

### Enlaces

| Origen | Interfaz | Destino | Interfaz |
|---|---|---|---|
| FortiGate | `port2` | R1 | `GigabitEthernet1/0` |
| R1 | `GigabitEthernet2/0` | SW1 | `GigabitEthernet0/0` |
| SW1 | `GigabitEthernet0/1` | Servidor Docker | `eth0` |
| SW1 | `GigabitEthernet0/2` | VPCS | `Ethernet` |

## Direccionamiento IP

| Dispositivo | Interfaz | Dirección | Función |
|---|---|---:|---|
| R1 | `GigabitEthernet1/0` | `203.0.113.21/30` | Enlace de tránsito a FortiGate |
| FortiGate | `port2` | `203.0.113.22/30` | Enlace de tránsito a R1 |
| R1 | `GigabitEthernet2/0` | `10.21.75.1/24` | Gateway LAN y DHCP |
| SW1 | `Vlan1` | `10.21.75.2/24` | Administración del switch |
| Servidor | `eth0` | `10.21.75.10/24` | Zabbix, Syslog y Chrony |
| VPCS | `Ethernet` | `10.21.75.20/24` | Equipo final de pruebas |

La LAN `10.21.75.0/24` se deriva de la matrícula `20252175`. El enlace de tránsito utiliza `203.0.113.20/30`. En R1 se conserva el pool DHCP `LAN-75`; se excluyen las direcciones `.1` a `.20`. El servidor y VPCS utilizan direcciones estáticas configuradas en sus respectivos nodos.

![IP addressing and interface status](images/02-addressing.png)

![Connectivity verification](images/03-connectivity.png)

## Plataformas y componentes

| Elemento | Plataforma / versión | Función |
|---|---|---|
| R1 | Cisco 7200, IOS 15.2(4)S6 | Enrutamiento, DHCP, SNMPv3, Syslog y NTP autenticado |
| SW1 | Cisco IOSvL2, IOS 15.2 experimental | Conmutación, administración, SNMPv3, Syslog y NTP autenticado |
| FortiGate | VM64-KVM, FortiOS 7.0.9 build 0444 | Firewall y dispositivo administrado por SNMPv3, Syslog y NTP |
| Servidor | Imagen Docker derivada de `fredcastillo/zabbix-server:base` | Zabbix, MariaDB, Apache/PHP, Net-SNMP, Chrony y receptor Syslog |
| Zabbix | 7.0.32 | Monitoreo, métricas y alertas |
| Net-SNMP | 5.9.3 | Consultas SNMPv3 de validación |
| Chrony | 4.3 | Servicio NTP local |
| Syslog receiver | Python 3 | Receptor UDP 514 y almacenamiento por IP |
| PC1 | VPCS | Pruebas de conectividad |

## Implementación

### 1. Conectividad y direccionamiento

R1 utiliza `203.0.113.21/30` en el enlace hacia FortiGate y `10.21.75.1/24` en la LAN. FortiGate utiliza `203.0.113.22/30` en `port2` y una ruta estática hacia `10.21.75.0/24` mediante `203.0.113.21`. SW1 administra su plano de control mediante `Vlan1` en `10.21.75.2/24`.

Las pruebas registradas verificaron conectividad desde el servidor hacia R1, SW1 y FortiGate, y desde VPCS hacia los equipos de la LAN. R1 conserva DHCP para clientes; las IP de infraestructura permanecen excluidas del pool.

### 2. SNMPv3 con autenticación, privacidad y ACL

R1 y SW1 utilizan el usuario `zabbix`, grupo `ZABBIX-GROUP`, vista `ZABBIX-VIEW` y ACL estándar 10. La vista incluye `iso` para lectura; el grupo usa `v3 priv` y no tiene write view. La ACL permite únicamente el origen `10.21.75.10`.

El perfil implementado utiliza SHA-1 y AES-128. Las imágenes Cisco del laboratorio no ofrecían SHA-256 en la ayuda del comando `snmp-server user`; se eligió SHA por compatibilidad con las plataformas utilizadas. No se presenta SHA-1 como recomendación criptográfica para producción.

En FortiGate se configuró el agente SNMP y el usuario `zabbix` con nivel `auth-priv`. Los valores de autenticación y privacidad están excluidos de los archivos publicados.

La prueba SNMPv3 se realizó desde el servidor con `snmpwalk` sobre los OID de sistema. La evidencia de Wireshark corresponde a paquetes con flags de autenticación/privacidad y `encryptedPDU`; `privkey unknown` indica que Wireshark no dispone de la clave para descifrar ese PDU.

![R1 SNMPv3 configuration](images/04-r1-snmpv3.png)

![SW1 SNMPv3 configuration](images/05-sw1-snmpv3.png)

![FortiGate SNMP configuration](images/06-fortigate-snmpv3.png)

![SNMPv3 authPriv packet in Wireshark](images/07-wireshark-authpriv.png)

### 3. Monitoreo y alertas en Zabbix

El servidor incorpora tres dispositivos como hosts SNMP:

| Host en Zabbix | Interfaz de monitoreo |
|---|---:|
| `R1-FRED` | `10.21.75.1` |
| `SW1-FRED` | `10.21.75.2` |
| `FGT-FRED` | `203.0.113.22` |

Durante la práctica se confirmó que los tres hosts aparecían disponibles por SNMP y entregaban datos en Latest data. La interfaz web se abre en Firefox ESR desde la consola VNC del nodo Docker.

La alerta de caída se asocia al estado operacional de `GigabitEthernet0/2` en SW1. El item de estado operacional estaba deshabilitado durante el primer diagnóstico; al habilitarlo, el usuario confirmó que la alerta comenzó a funcionar. La validación consiste en comprobar Gi0/2 en estado `up`, apagarla, observar el problema en **Monitoring → Problems**, reactivarla y comprobar la recuperación.

Zabbix presenta los valores recolectados mediante Latest data, gráficos, dashboards y Problems/Events. En este proyecto no se configuró un generador externo de reportes PDF ni un sistema de envío por correo.

![Zabbix monitored hosts](images/08-zabbix-hosts.png)

![Zabbix Latest data](images/09-zabbix-latest-data.png)

![Gi0/2 interface problem](images/10-zabbix-gi02-problem.png)

![Gi0/2 problem recovery](images/11-zabbix-gi02-recovery.png)

### 4. Syslog centralizado

R1 y SW1 envían mensajes a `10.21.75.10` por UDP 514. FortiGate envía sus eventos al mismo servidor. El receptor `syslog-recv.py` escucha en `0.0.0.0:514`, identifica la dirección IP de origen y escribe en `/var/log/network/<IP>.log`. A cada registro añade una marca de tiempo ISO local y conserva el mensaje recibido.

| Dispositivo | Archivo de registro |
|---|---|
| R1 `10.21.75.1` | `/var/log/network/10.21.75.1.log` |
| SW1 `10.21.75.2` | `/var/log/network/10.21.75.2.log` |
| FortiGate `203.0.113.22` | `/var/log/network/203.0.113.22.log` |

Para provocar un evento fiable en Cisco se utilizó `configure terminal` seguido de `end`, que genera un evento de configuración. Para FortiGate se generó un evento administrativo desde la GUI. El cambio de estado de Gi0/2 no se utiliza como evidencia Syslog porque en las pruebas compartidas no produjo el mensaje `%LINK-3-UPDOWN` esperado.

Se intentó utilizar Rsyslog, pero el servicio no pudo abrir su archivo de configuración por errores `Permission denied`. La causa no quedó determinada y Rsyslog se sustituyó por el receptor Python, que sí se probó escuchando UDP 514 y escribiendo archivos por IP. Rsyslog no forma parte del diseño final.

![R1 centralized Syslog](images/12-syslog-r1.png)

![SW1 centralized Syslog](images/13-syslog-sw1.png)

![FortiGate centralized Syslog](images/14-syslog-fortigate.png)

### 5. Sincronización NTP

Chrony 4.3 escucha en UDP 123, configura `local stratum 10`, permite clientes de `10.21.75.0/24` y `203.0.113.20/30`, y utiliza `/etc/chrony/chrony-lab.keys`. El proceso se inicia con `chronyd -d -x`; la opción `-x` evita que Chrony ajuste el reloj del sistema del contenedor. La hora servida es una referencia local del laboratorio, no una fuente upstream externa documentada.

R1 y SW1 utilizan key ID 10, autenticación NTP MD5, `ntp authenticate`, `ntp trusted-key 10` y el servidor `10.21.75.10`. Las salidas de `show ntp associations detail` compartidas indicaron `authenticated`. FortiGate utiliza el mismo servidor como cliente NTP, sin reutilizar la clave simétrica de Cisco.

En las salidas compartidas, R1 mostró `synchronized`, stratum 11 y reach 377. SW1 tuvo deriva y estado `SPIK` inicialmente; después de renovar su asociación con el servidor, volvió a `synchronized`, stratum 11, estado `CTRL` y offset cercano a 35 ms. La lectura se tomó inmediatamente después de reiniciar la asociación, por lo que la dispersión aún era elevada y debe verificarse su estabilidad antes de una demostración final.

![R1 authenticated NTP](images/15-ntp-r1.png)

![SW1 authenticated NTP](images/16-ntp-sw1.png)

![FortiGate NTP status](images/17-ntp-fortigate.png)

![Chrony NTP clients](images/18-chrony-clients.png)

## Configuración de FortiGate

La configuración de FortiGate 7.0.9 se realizó mediante la GUI. La selección del servidor NTP personalizado se estableció desde la CLI Console integrada en la GUI porque la pantalla de System Time no exponía la opción personalizada requerida.

Los parámetros documentados incluyen `port2`, ruta estática hacia la LAN, agente/usuario SNMPv3, Syslog remoto, hostname `FGT-20252175`, zona horaria UTC-4 y servidor NTP `10.21.75.10`. Los valores `ENC`, seriales, licencia y credenciales se excluyen. El archivo [`configs/FGT-20252175.md`](configs/FGT-20252175.md) documenta los valores observados; no es un backup binario exportado de FortiOS.

## Verificación funcional

| Prueba | Resultado registrado |
|---|---|
| Servidor → R1 | Ping a `10.21.75.1` satisfactorio |
| Servidor → SW1 | Ping a `10.21.75.2` satisfactorio |
| Servidor → VPCS | Ping a `10.21.75.20` satisfactorio |
| Servidor → FortiGate | Ping a `203.0.113.22` satisfactorio |
| VPCS → LAN | Pings a R1, SW1 y servidor satisfactorios |
| SNMPv3 Cisco | `snmpwalk` con `authPriv` obtuvo `sysName` de R1 y SW1 |
| SNMP ACL | ACL 10 permitía `10.21.75.10`; SW1 mostró contador de coincidencias en una prueba |
| Zabbix | Tres hosts SNMP con datos en Latest data, según la verificación compartida |
| Alerta | Item de estado operacional de Gi0/2 habilitado; el usuario confirmó el funcionamiento de la alerta |
| Syslog | Eventos de los tres dispositivos recibidos en archivos separados por IP |
| NTP Cisco | Asociaciones reportadas como `authenticated`; R1 sincronizado y SW1 recuperó sincronización |
| NTP FortiGate | `synchronized: yes`; servidor `10.21.75.10` reachable |
| Chrony | `chronyc clients` listó R1, SW1 y FortiGate |

## Estructura del repositorio

```text
Secure-Network-Monitoring-Centralized-Logging-with-Zabbix/
├── README.md
├── .gitignore
├── configs/
│   ├── R1-20252175.cfg
│   ├── SW1-20252175-verified-extract.cfg
│   └── FGT-20252175.md
├── scripts/
│   └── server/
│       ├── Dockerfile
│       ├── syslog-recv.py
│       ├── chrony-lab.conf
│       ├── chrony.keys.example
│       └── supervisord-v4.conf
├── commands/
│   ├── R1.md
│   ├── SW1.md
│   ├── FortiGate-GUI.md
│   ├── docker-server.md
│   ├── zabbix-gui.md
│   ├── VPCS.md
│   └── Wireshark.md
├── docs/
│   ├── 01-architecture.md
│   ├── 02-addressing-connectivity.md
│   ├── 03-snmpv3.md
│   ├── 04-zabbix.md
│   ├── 05-syslog.md
│   ├── 06-ntp.md
│   ├── 07-docker-server.md
│   └── 08-validation-limitations.md
├── images/
└── topology/
    └── network-topology.mmd
```

## Archivos de configuración, scripts y comandos

- **Configuraciones:** [`configs/`](configs/) contiene el running-config de R1 sanitizado, un extracto verificado de SW1 y la documentación de parámetros de FortiGate.
- **Scripts:** [`scripts/server/`](scripts/server/) contiene el Dockerfile derivado, el receptor Syslog, la configuración Chrony y los programas de Supervisor.
- **Comandos:** [`commands/`](commands/) organiza las consultas y secuencias operativas por dispositivo o servicio.
- **Documentación técnica:** [`docs/`](docs/) desarrolla arquitectura, direccionamiento, SNMPv3, Zabbix, Syslog, NTP, Docker y validación.
- **Topología:** [`topology/network-topology.mmd`](topology/network-topology.mmd) contiene el diagrama editable.

## Consideraciones de seguridad y alcance

- Las claves SNMPv3, la clave NTP, contraseñas administrativas y hashes se excluyen del repositorio.
- La imagen construida con `chrony.keys` contiene la clave en su filesystem; no debe publicarse en un registry.
- Syslog utiliza UDP sin cifrado ni autenticación de transporte. La implementación corresponde a una red aislada de laboratorio.
- Chrony ofrece una referencia local del laboratorio con stratum 10; no se documentó una fuente externa upstream sincronizada.
- SHA-1 y MD5 se utilizan por compatibilidad con el entorno de laboratorio y no se recomiendan como elección para infraestructura nueva de producción.
- El archivo de SW1 es un extracto reconstruido a partir de parámetros verificados, no una exportación completa de `show running-config`.
- El documento FortiGate registra los valores observados y no debe interpretarse como un backup nativo.
- La key exacta y expresión final del trigger de Gi0/2 no quedaron registradas en el material de trabajo y no se reconstruyen aquí.

## 👨‍💻 Autor

**Fred Castillo**  
*Tecnólogo en Seguridad Informática*  
*Red Team | Seguridad Ofensiva*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Fred%20Castillo-0077B5?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/fredcastillo11/) [![GitHub](https://img.shields.io/badge/GitHub-fredcastillo-100000?style=for-the-badge&logo=github)](https://github.com/fredcastillo)
[![Docker Hub](https://img.shields.io/badge/Docker_Hub-fredcastillo-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://hub.docker.com/u/fredcastillo)
