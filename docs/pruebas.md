# Plan de pruebas

Todos los casos están **pendientes** hasta registrar resultado real. Usar `plantillas/resultado-prueba.md`.

| ID | Validación |
|---|---|
| T01 | Cada enlace físico y puerto coincide con el plano final |
| T02 | Cada sector tiene su subred y gateway correctos; comprobar separación real |
| T03 | Enrutamiento de ida y vuelta entre sectores, con reglas documentadas |
| T04 | DHCP entrega dirección, máscara, DNS y gateway de cada red correcta |
| T05 | DNS resuelve SRV-01, intranet y registros SRV del dominio desde ambos sectores |
| T06 | Al menos un cliente se une al dominio e inicia sesión; probar ambos si se dispone |
| T07 | Administración modifica su carpeta y recibe rechazo en Soporte |
| T08 | Soporte modifica su carpeta y recibe rechazo en Administración |
| T09 | Ambos grupos modifican Comun |
| T10 | Dos móviles, uno por AP, acceden a SMB con permisos correctos |
| T11 | GPO realmente aplicada, gpresult y bloqueo verificado |
| T12 | IIS por IP y nombre desde los dos sectores |
| T13 | Wireshark muestra intercambios generados y se interpretan TCP/UDP |
| T14 | Disponibilidad, tráfico y eventos con fecha, interfaz y duración de medición |
| T15 | AP y servicios conservan configuración tras reinicio controlado |

Un ping no demuestra acceso SMB, ni un acceso de administrador valida la matriz de permisos. Cerrar sesiones SMB y credenciales guardadas al cambiar de usuario. La máscara por sí sola no prueba aislamiento entre sectores.

En un switch común, Wireshark de una PC no ve automáticamente todos los unicast ajenos. Capturar en el origen o servidor e indicar el alcance. Filtros orientativos: `dns`, `arp`, `icmp`, `tcp.port == 445`, `tcp.port == 80`, `udp.port == 67 or udp.port == 68`.
