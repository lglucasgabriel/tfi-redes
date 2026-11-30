# 11 Intranet con IIS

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
