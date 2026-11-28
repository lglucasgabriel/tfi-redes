# 11 Intranet con IIS

## Objetivo

Servicio adicional del TFI: página informativa de TecnoSoporte, accesible por nombre desde las dos LAN y los móviles. HTTP se utiliza para contenido de demostración, sin credenciales ni datos sensibles.

## Procedimiento

1. En SRV-01 instalar rol Servidor web IIS con contenido estático y consola de administración. Ejemplo: `Install-WindowsFeature Web-Server -IncludeManagementTools`.
2. Crear C:\TFI\Intranet. Copiar el ejemplo `recursos/intranet/index.html` del repo; no contiene cuentas ni claves.
3. En Administrador IIS crear sitio TFI-Intranet con esa ruta, binding HTTP, IP apropiada o Todas sin asignar, puerto 80 y sin nombre de host si se quiere probar también por IP.
4. Si Default Web Site ocupa ese mismo binding, detenerlo o cambiarlo antes de iniciar el nuevo. No dejar dos sitios compitiendo por idéntico enlace.
5. Dar lectura de archivos a la identidad utilizada por el sitio. No otorgar Modificar a usuarios comunes ni publicar C:\TFI completo como raíz web.
6. Comprobar registro A intranet.tecno.test → 192.168.50.10.
7. Permitir TCP 80 en servidor y routers desde ambas LAN, limitado al laboratorio. Mantener firewall activo.
8. Probar primero localmente y luego desde PC-ADM, PC-SOP y móviles por http://intranet.tecno.test y por http://192.168.50.10.
9. Revisar registros de IIS y capturar una solicitud real con Wireshark. Si responde por IP pero no por nombre, diagnosticar DNS.

La página no debe afirmar servicios verificados si faltan pruebas. HTTPS con certificado confiable es una mejora futura; no usar HTTP para transmitir contraseñas. Concentrar IIS y archivos en el controlador es una simplificación de laboratorio; en producción se separarían roles.
