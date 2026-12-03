# Servidor original y materiales del TFI

**[Descargar copia Hyper-V, documentación y pruebas en Google Drive](https://drive.google.com/drive/folders/1jgM7qzmVINbLCN7BwLxqsdwYbgqPV9tF?usp=sharing)**

El autor indica que contiene el mismo servidor con usuarios, grupos y configuración, además de documentación y pruebas. Contenido, permisos remotos, integridad y arranque no se verificaron en esta actualización. Solicitar credenciales al autor por canal privado. Los discos permanecen fuera de Git.

## Importación paso a paso

1. Tener Windows/hardware compatible con Hyper-V, virtualización habilitada, RAM para host y4GB de VM,2vCPU y espacio para descarga/extracción/discos.
2. Descargar toda la exportación y extraerla conservando estructura. No copiar únicamente VHDX padre si hay AVHDX.
3. Hyper-V Manager → Virtual Switch Manager → New → **Private** → nombre TFI-Aislado.
4. Import Virtual Machine → carpeta exportada → SRV-01 → **Copy the virtual machine (create a new unique ID)** → destinos con espacio.
5. Adaptar el conmutador al privado TFI-Aislado. Antes de arrancar verificar TODAS las NIC del invitado y VLAN desmarcada.
6. Arrancar, entrar por consola con credenciales privadas. No reinstalar AD, no recrear tecno.test ni ejecutar Sysprep.
7. Verificar hostname SRV-01, IP192.168.50.10/26, servicios NTDS/DNS/Netlogon/DHCPServer/W3SVC, cuentas/grupos en ADUC, carpetas C:\Datos, ámbitos DHCP y GPO.
8. Registrar arranque/pruebas. El mantenedor aún no verificó una restauración de la copia enlazada.

**El nuevo ID es de Hyper-V, no una identidad nueva de AD.** No encender original y copia en la misma red: ambos conservan nombre, dominio y dirección .10. Usar red aislada para practicar. Revisar vigencia/licencia Evaluation; transferir no renueva evaluación. Si la configuración Hyper-V es incompatible, revisar versión del hipervisor antes de convertir.

## Practicar en una sola PC

Crear una VM cliente Windows compatible con dominio y conectarla al mismo switch Private. IPv4/DNS automáticos: ámbito ADM puede asignar .20–.49 con DNS.10. Unir tecno.test, reiniciar e ingresar con cuenta común. Practicar AD, Share/NTFS, GPO, IIS y SMB.

No existe gateway .1 en ese ensayo sin router, pero cliente y servidor de misma /26 se comunican localmente. No prueba SOP, relay ni routing físico. Para ambas redes hace falta router y otro segmento; no improvisar segunda NIC en el DC.

Para volver al montaje real, original apagado y una única copia activa: conectar a vSwitch-ADM External sobre Ethernet del host hacia SW-ADM, revisar .10 fija, hora y pruebas. Exportar no recrea routers/AP/cables ni conmutador externo sobre la NIC del compañero.

Mantener acceso de Drive limitado a autorizados, revisar archivos personales y cambiar secretos en copia de práctica; no publicar claves. [Historial y exportación](respaldos-recuperacion.md).
