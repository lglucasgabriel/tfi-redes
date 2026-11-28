# Decisiones y alternativas

| ID | Decisión | Estado |
|---|---|---|
| D01 | Empresa TecnoSoporte con Administración y Soporte | Vigente |
| D02 | Tres VLAN y router-on-a-stick del .pkt original | Histórica; sin hardware físico validado |
| D03 | Una LAN /27 con dos AP | Histórica; informe generado para ella |
| D04 | Exigencia del usuario de DOS redes distintas | Vigente; reemplaza la red plana como objetivo |
| D05 | Routing y cableado entre esas dos redes | Pendientes de validar hardware y firmware |
| D06 | Dominio tecno.test, cinco usuarios, dos grupos y servicios | Se mantienen como diseño; implementación no verificada |
| D07 | Usar equipos disponibles, sin compras accesorias innecesarias | Vigente |

El ejemplo de dos routers separaba Taller/Soporte, tránsito y Administración: son tres subredes. Se puede conservar el negocio sin copiar esa topología literalmente.

Los manuales de ciertas versiones de MW325R y WR850N incluyen rutas estáticas. Esto es un dato documental, no una prueba de que el firmware real permita NAT desactivable, relay o comunicación apropiada para el dominio.

Antes de cambiar el diseño, registrar fecha, autor, evidencia, razón, consecuencias y archivos afectados. Actualizar IP, puertos, DHCP, DNS, pruebas, .pkt e informe de manera coherente.
