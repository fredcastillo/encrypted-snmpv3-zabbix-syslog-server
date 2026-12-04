# FortiGate — procedimiento mediante GUI

La configuración y la demostración del FortiGate se realizan por GUI, como exige la práctica. La única excepción técnica documentada es el uso de la **CLI Console integrada en la GUI** para elegir el servidor NTP personalizado, ya que la página System Time de FortiOS 7.0.9 no ofreció ese selector.

## Páginas de configuración

1. **Network → Interfaces → port2 → Edit:** IP `203.0.113.22/30`, alias `TO-R1`, Administrative Access PING y SNMP.
2. **Network → Static Routes:** destino `10.21.75.0/24`, gateway `203.0.113.21`, interfaz `port2`.
3. **System → SNMP:** habilitar agente y definir descripción `FGT-FRED-LAB`, ubicación `ITLA-LAB` y contacto de laboratorio.
4. **System → SNMP → SNMP v3:** usuario `zabbix`, nivel auth-priv, SHA-1 y AES, consultas habilitadas, host autorizado `10.21.75.10`.
5. **Log & Report → Log Settings:** syslog remoto habilitado hacia `10.21.75.10`, UDP 514, nivel Information.
6. **System → Settings:** hostname `FGT-20252175` y zona horaria UTC-4.
7. **System → Settings / System Time:** sincronización automática habilitada.

## NTP personalizado mediante la consola integrada

Desde el icono de CLI Console dentro de la GUI, se configuró la fuente NTP personalizada `10.21.75.10`. La consola es parte de la interfaz gráfica del equipo y no una sesión externa.

## Verificaciones de solo consulta

En la CLI Console integrada en GUI:

```text
diagnose sys ntp status
get system status
```

No usar comandos CLI como método de configuración general ni como sustituto de la demostración por GUI.
