# 08 — Validación, alcance y limitaciones

## Evidencia técnica registrada

- Conectividad IP de servidor a R1, SW1, VPCS y FortiGate.
- Respuestas SNMPv3 de R1 y SW1 mediante `snmpwalk`; el usuario confirmó disponibilidad SNMP y datos en Latest data de los tres hosts Zabbix.
- ACL 10 en Cisco limitada a `10.21.75.10`; SW1 mostró contador de coincidencias.
- Wireshark mostró `encryptedPDU` para SNMPv3 con `authPriv`.
- La aplicación recibió eventos de R1, SW1 y FortiGate y creó logs separados por IP.
- Chrony reconoció a R1, SW1 y FortiGate en `chronyc clients`.
- R1 mostró sincronización autenticada y reach 377; SW1 recuperó sincronización tras ajustar la asociación.
- FortiGate informó `synchronized: yes` y servidor reachable.
- La alerta de Gi0/2 se corrigió al habilitar el item de estado operacional; el usuario confirmó que la alerta funcionó.

## Limitaciones conocidas

1. El `running-config` completo de SW1 no fue incluido en la información original; el archivo entregado es parcial.
2. El archivo FortiGate es un resumen de parámetros y verificaciones, no un backup descargado desde GUI.
3. La key del item y la expresión exacta del trigger Zabbix no quedaron registradas en el material.
4. La estabilidad final de NTP en SW1 debe comprobarse de nuevo después de varios ciclos de sondeo.
5. El video YouTube y las capturas no se habían incorporado al momento de preparar esta estructura.
6. El servicio Chrony se sirve como referencia local del laboratorio, no como fuente horaria externa de alta confianza.
7. Syslog UDP no proporciona cifrado ni autenticación del transporte.
8. Se excluyeron claves y hashes de configuración antes de versionar.

## Criterio de publicación

Las evidencias visuales deben obtenerse nuevamente en el entorno y guardarse con los nombres incluidos en el README. No usar capturas de otros laboratorios ni capturas antiguas que no correspondan al estado final.
