# 03 — SNMPv3

## Perfil utilizado

| Parámetro | Valor |
|---|---|
| Versión | SNMPv3 |
| Nivel de seguridad | `authPriv` |
| Usuario | `zabbix` |
| Autenticación | SHA-1 |
| Privacidad | AES-128 (Cisco) / AES en FortiGate |
| Grupo Cisco | `ZABBIX-GROUP` |
| Vista Cisco | `ZABBIX-VIEW`, `iso included` |
| ACL Cisco | ACL 10, origen autorizado `10.21.75.10` |
| Permiso Cisco | Solo lectura, sin write view |

Las imágenes Cisco utilizadas no expusieron SHA-256 en la ayuda del comando `snmp-server user`; se eligió SHA-1 y AES-128 por compatibilidad. No se presenta SHA-1 como recomendación de producción.

## Validación

En R1 y SW1 se consultaron `show snmp user`, `show snmp group` y `show access-lists 10`. SW1 mostró el usuario con SHA/AES128, grupo `v3 priv`, vista de lectura y ACL 10 con coincidencias de tráfico. El servidor ejecutó `snmpwalk` contra los OID de sistema; se obtuvieron los nombres SNMP de R1 y SW1.

La captura Wireshark mostró SNMPv3 con autenticación y privacidad y `encryptedPDU`; el valor `privkey unknown` indica que Wireshark no tenía la clave para descifrar el PDU.

## FortiGate

FortiGate utiliza el usuario `zabbix`, nivel `auth-priv`, SHA-1 y AES. Su host autorizado de consultas fue configurado en la GUI como `10.21.75.10`. Verificar la pantalla de configuración para distinguir los hosts autorizados para queries de los hosts de notificación/traps.

## Gestión de secretos

Las credenciales SNMP se omiten de los archivos de configuración y de los comandos de ejemplo. Los marcadores `<SNMP_AUTH_PASSWORD>` y `<SNMP_PRIV_PASSWORD>` deben sustituirse únicamente en las consolas locales.
