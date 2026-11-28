# Configurar los AP en paralelo

**La guía anterior configuraba ambos AP en una LAN /27. El usuario ahora pide dos redes. No aplicar automáticamente las IP históricas.**

## Pasos que siguen siendo útiles

1. Una persona por equipo; no modificar simultáneamente el mismo dispositivo.
2. Conectar la PC directamente al equipo aislado de los demás routers y del switch compartido.
3. Identificar revisión de hardware e IP de gestión actual mediante etiqueta, manual o configuración de Ethernet. No inventar direcciones.
4. Entrar con la contraseña existente; si no se conoce, coordinar con el dueño antes de resetear.
5. En WA830RE elegir Access Point, no Range Extender. En MW325R verificar modo AP o conversión manual LAN a LAN.
6. SSID propuestos: `TFI-Administracion` y `TFI-Soporte`; WPA2 Personal/AES, contraseñas propias de al menos 12 caracteres, WPS/QSS apagado.
7. Canales iniciales 1 y 11 en 2.4 GHz, 20 MHz; ajustar según interferencia del lugar.
8. Si Windows Server será DHCP, apagar DHCP de ambos AP. Coordinar antes de perder el acceso al panel y preparar IP temporal de la PC.
9. Asignar IP de gestión dentro de la red real de cada AP, fuera del ámbito dinámico, una vez aprobado el plan de routing.
10. Guardar, reiniciar y comprobar persistencia. No usar el puerto WAN del MW325R si se configura manualmente como AP por LAN.

## Valores históricos que deben revisarse

| Equipo | Valor que se había indicado | Situación |
|---|---|---|
| WA830RE Administración | `.2/27` | Puede conservar host pero debe revisar máscara/subred final |
| MW325R Soporte | `.3/27` | Pertenece a la red antigua; no sirve para ubicarlo en la nueva red Soporte candidata |
| PC de configuración | `.12/27` o `.13/27` | Temporales; no conservar sin revisar nueva arquitectura |

La guía de acceso previa contenía un texto de dirección inválido que debe ignorarse. Usar únicamente direcciones reales de etiqueta/manual o gateway observado. En WA830RE la forma de acceso depende de la revisión; no asumir que entrega DHCP antes de configurarlo.

## Evidencia por persona

Modelo/revisión, firmware, rol final, IP/máscara, modo, SSID, cifrado, DHCP apagado, puerto de uplink y prueba tras reinicio. Nunca incluir contraseñas visibles.
