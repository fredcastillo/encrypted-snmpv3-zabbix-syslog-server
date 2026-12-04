# Wireshark — evidencia SNMPv3 cifrado

1. En GNS3, iniciar una captura sobre el enlace entre SW1 `GigabitEthernet0/1` y el servidor Docker.
2. En el contenedor, ejecutar una consulta SNMPv3 `authPriv` a SW1 con `snmpwalk` y las credenciales locales.
3. En Wireshark, filtrar `snmp` y seleccionar una consulta de datos posterior a los paquetes iniciales de descubrimiento de engine ID.
4. Expandir SNMPv3 → `msgFlags` y `msgData`.
5. Comprobar que la solicitud tiene autenticación y privacidad y que el contenido aparece como `encryptedPDU` (en la captura anterior se observó `privkey unknown`).
6. Guardar la evidencia con el nombre establecido en `images/02-snmpv3/`.

La captura debe mostrar el paquete seleccionado y el árbol de protocolo. No es suficiente mostrar únicamente el formulario de configuración de Zabbix.
