# 04 — Zabbix

## Servidor

La imagen Docker personalizada contiene Zabbix Server `7.0.32`, MariaDB, Apache/PHP y la interfaz web. Firefox ESR y Openbox permiten abrir la GUI desde la consola VNC del nodo. El servidor está conectado a la LAN con IP estática `10.21.75.10`.

## Hosts

Se incorporaron R1 (`10.21.75.1`), SW1 (`10.21.75.2`) y FortiGate (`203.0.113.22`) como hosts administrados por SNMPv3. El usuario confirmó que los tres aparecían disponibles por SNMP y entregaban datos en Latest data.

## Métricas

El contenido de Latest data depende de los OID expuestos por cada dispositivo y de las plantillas asignadas. Se revisaron datos del sistema e interfaces; no se deben afirmar métricas CPU/RAM para todos los dispositivos sin verificar que cada OID esté soportado.

## Alerta de caída

La alerta está asociada al estado operacional de `GigabitEthernet0/2` de SW1. Durante el diagnóstico se descubrió que el item de estado estaba deshabilitado. Al habilitar el item, el usuario confirmó que el comportamiento de la alerta se corrigió. El material compartido no conserva la key completa del item ni el texto exacto de la expresión final, por eso no se reconstruyen como valores ciertos.

Secuencia: `shutdown` en Gi0/2 → esperar sondeo → verificar Problems; luego `no shutdown` → verificar recuperación. No apagar Gi0/0 ni Gi0/1, ya que llevan la conectividad hacia router y servidor.

## Informes y paneles

Los resultados se observan en Latest data, gráficos, dashboards y Problems/Events. No se implementó un generador de informes PDF ni un sistema de envío por correo. Eso requeriría configuración adicional.
