# Windows Server para TecnoSoporte

Una guía fue enviada al integrante que tiene Windows Server; **no se confirmó ejecución**. Identificar si es la misma VM planificada para Gabriel o una distinta.

## Antes de instalar o modificar

- La consigna exige Server virtualizado. Propuesta: Windows Server 2025 con experiencia de escritorio, licencia o evaluación válida, 2 vCPU y 4 GB iniciales de RAM, disco dinámico 80 GB.
- Verificar recursos reales y espacio libre. Memoria virtual no reemplaza RAM.
- En la PC de Gabriel se preparó D:\TFI-Redes\SRV-01 y se habilitó Hyper-V, pendiente de confirmar reinicio. No recrear una VM o disco que ya exista.
- Para la exposición física, usar conmutador externo/puente hacia Ethernet del laboratorio; no confundirlo con NAT/Default Switch. No habilitar DHCP conectado a una LAN ajena.

## Parámetros de identidad

Servidor `SRV-01`, bosque `tecno.test`, NetBIOS `TECNO`. DNS del dominio en SRV-01; clientes no usarán DNS público alternativo. IP candidata `.10` en Administración, **máscara y gateway dependen del plan final de dos redes**. No conservar automáticamente /27 ni gateway vacío de la guía antigua si habrá routing.

## Secuencia de trabajo

1. Confirmar nombre, fecha/hora, interfaz virtual y direccionamiento final.
2. Instalar AD DS y DNS, promover nuevo bosque y guardar contraseña DSRM fuera del repo. Reiniciar y comprobar dominio y registros SRV.
3. Crear OU `TFI2026` y sub-OU Usuarios, Grupos y Equipos. Mantener el controlador en Domain Controllers.
4. Crear celina y gabriel en `GG_Administracion`; dylan, nacho y ramiro en `GG_Soporte`. Dos grupos globales de seguridad; usuarios sin privilegios de administrador.
5. Instalar y autorizar DHCP. Diseñar un ámbito por red si SRV-01 atiende ambas y hay relay/alcance adecuado. DNS y sufijo del dominio correctos, gateways correspondientes a cada red. **No crear ámbitos a ciegas para suplir un relay ausente.**
6. Crear C:\TFI\Administracion, C:\TFI\Soporte y C:\TFI\Comun; compartir con los mismos nombres. Aplicar Modificar al grupo autorizado en NTFS, Cambiar en SMB, ambos grupos en Comun. Mantener Administradores y SYSTEM con control total NTFS y retirar concesiones amplias heredadas.
7. Unir al dominio al menos un cliente Windows Pro/Education/Enterprise, moverlo a OU Equipos y probar acceso real con usuarios de cada área.
8. Crear GPO de bloqueo de pantalla y firewall; verificar con gpresult. Las políticas de contraseña del dominio se configuran a nivel de dominio, no solo sobre una OU de usuarios.
9. Instalar IIS y crear registro A `intranet.tecno.test` hacia la IP final de Server. Contenido estático sin credenciales ni datos sensibles; verificar por IP y nombre.
10. Revisar eventos, contadores y capturas según plan de pruebas. Mantener firewall activo con reglas específicas.

## Aclaración del alcance previo

El ámbito `.20` a `.29`, máscara /27, DNS `.10` y sin opción 003 fue propuesto para UNA LAN. No es una configuración terminada de dos redes. Los móviles acceden a SMB con cuentas del dominio, pero no quedan unidos a AD como una PC Windows.

Cambiar la contraseña temporal desde Windows antes de las pruebas móviles si la aplicación SMB no permite completar ese cambio.
