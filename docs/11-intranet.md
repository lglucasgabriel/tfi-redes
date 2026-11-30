# 11 Intranet con IIS

> **Actualización de cierre30/11:** ver [estado vigente](estado.md) y [C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md). Las secciones de preparación anteriores a la actualización final de esta guía son históricas; no repetir creación de servicios.

## Aplicado y probado

Web-Server con management tools instalado según operador. Default Web Site detenido; sitio **TFI-Intranet**, carpeta **C:\TFI\Intranet**, binding **HTTP / All Unassigned / puerto80 / host name vacío**. Pool TFI-Intranet propuesto en asistente; no consulta posterior de identidad/permisos. El binding vacío permite IP y nombres que resuelvan al servidor; prueba desde cliente por IP todavía pendiente.

index.html mínimo creado por PowerShell y página visible en localhost. Registro A **intranet.tecno.test → 192.168.50.10** creado en zona tecno.test. Operador confirmó por nombre en Server y PC-ADM física. Falta HTTP en SOP/móviles y revisar logs/captura real de solicitud.

El [HTML de la sesión](../recursos/intranet/index.html) reproduce la página realmente instalada. El [ejemplo anterior](../recursos/intranet/ejemplo-anterior.html) queda como referencia no desplegada. No publicar C:\TFI ni respaldos como raíz web; solo Intranet. No credenciales ni datos sensibles por HTTP. IIS en DC es simplificación de laboratorio.

## Referencia para reconstrucción, no ejecutar por duplicado

1. Install-WindowsFeature Web-Server -IncludeManagementTools.
2. Crear carpeta/HTML en C:\TFI\Intranet, lectura para identidad del sitio; no Modify a usuarios comunes. La carga exitosa no sustituye auditar identidad/ACL si cambia la configuración.
3. IIS Manager → Sites → detener Default Web Site antes de nuevo binding80. Add Website TFI-Intranet; ruta y binding anteriores.
4. DNS Manager → Forward Lookup Zones → tecno.test → New Host A: intranet/.10. Se dejó Create PTR desmarcado; PTR canónico de .10 es SRV-01, creado después en inversa.
5. Probar localhost, nombre en servidor, nombre e IP desde ambas LAN/móviles. Si falla nombre, consultar DNS. Si falla transporte, Test-NetConnection .10 -Port80, servicio/binding y reglas antes de tocar firewall.

No se agregó una regla80 manual en esta secuencia; revisar alcance de las reglas del rol IIS. Mantener firewall activo y limitar orígenes a redes del laboratorio cuando se ajuste. HTTP demostrativo, HTTPS futuro con certificado confiable. No deshabilitar firma/cifrado de otros servicios para generar evidencia.

## Resultado de clientes, móviles y captura

HTTP por nombre en clientes ADM/SOP y móviles confirmado después de la preparación. Wireshark muestra SOP .81→Server .10 GET / y respuesta200; favicon.ico404 es un icono faltante, no caída de index. CSV de diez consultas HTTP200,6–134ms,media27.3ms durante18s entre primera y última muestra. No afirmar disponibilidad histórica por esa ventana breve ni tratar tiempos HTTP como ping.

Captura Pktmon todos componentes512 bytes: HTTP truncado y posibles duplicados limitan reconstrucción/métricas. SMB en445 y lectura real también capturados. [Evidencia y archivos revisados](../evidencias/2026-11-30-clientes-monitoreo-cierre.md).
