# 00 Preparación y capacidades

Leer arquitectura, estado e inventario. Esta es una prueba de R-01 único router; no repetir montaje WAN-WAN histórico. Identificar firmware antes de usar manuales.

1. Relevar y respaldar aisladamente cada equipo. Mantener backups privados, sin secretos en Git.
2. R-01: verificar LAN/WAN /26, NAT off, forwarding con SPI, tabla efectiva y gateway WAN provisional. Relay visible no es concesión validada.
3. AP-ADM/AP-SOP: IP de gestión, puente LAN/Wi-Fi, DHCP apagado, WPA2/AES, invitados/WDS/aislamiento y persistencia. No activar DHCP de laboratorio en redes ajenas.
4. Confirmar identidades de PC, recursos del anfitrión y edición Windows para dominio/Hyper-V.
5. G1 requiere dos hosts reales, recorrido, origen preservado y reinicio. G2 requiere DHCP central/relay con opciones correctas.

No DMZ ni port forwards para simular routing. Si falla una capacidad, registrar limitación y decisión, no cambiar silenciosamente arquitectura. No apagar firewalls globalmente ni actualizar firmware para eludir restricciones sin autorización.
