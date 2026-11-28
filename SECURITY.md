# Credenciales y evidencias

No publicar claves Wi-Fi, contraseñas de administración, DSRM, tokens, exportaciones de router con secretos, ISO ni discos de VM. Usar cuentas genéricas y datos ficticios para pruebas.

Revisar capturas de pantalla, Packet Tracer y tráfico antes de subirlos. Un .pkt puede contener claves; un pcap puede contener archivos o datos privados. Guardar respaldos sensibles fuera de Git.

No utilizar DMZ, firewall apagado o port forwarding masivo como prueba de routing de dominio. No conectar DHCP del laboratorio a redes externas. El montaje no incluye acceso desde Internet.

Si se publica un secreto, revocarlo y acordar limpieza de historial. Un commit que borra el archivo no elimina las versiones anteriores.
