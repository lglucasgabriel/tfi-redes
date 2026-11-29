# 07 DHCP central y relay

> Estado: procedimiento futuro. Relay visible en R-01, todavía sin activar ni validar; G2 pendiente.

## Alcance

SRV-01 tiene una sola NIC en Administración y entrega direcciones a ambas LAN. Administración llega directamente por broadcast; Soporte requiere relay en R-01. Los broadcasts no cruzan routers por una ruta estática.

## Ámbitos y opciones

| Campo | ADM | SOP |
|---|---|---|
| Nombre | LAN-ADM | LAN-SOP |
| Scope ID | 192.168.50.0 | 192.168.50.64 |
| Rango | .20 a .49 | .80 a .109 |
| Máscara | 255.255.255.192 | 255.255.255.192 |
| Opción 003 Router | 192.168.50.1 | 192.168.50.65 |
| Opción 006 DNS | 192.168.50.10 | 192.168.50.10 |
| Opción 015 Sufijo | tecno.test | tecno.test |
| Concesión inicial | 8 horas | 8 horas |

Servidores, gateways y AP tienen IP fija fuera de los pools. .60 y .120 son IP de diagnóstico fuera de los rangos. No habilitar DHCP en routers o AP ni crear un ámbito para la red histórica de tránsito.

## Servidor

1. Instalar rol DHCP, completar configuración posterior y autorizar SRV-01 en AD.
2. Crear ambos ámbitos con tabla anterior. Configurar opciones por ámbito, especialmente el gateway diferente; no copiar .1 a Soporte.
3. Revisar conflictos y activar ámbitos. Si se automatiza, ejecutar solo sobre ámbitos nuevos y verificar si ya existen.

```powershell
Install-WindowsFeature DHCP -IncludeManagementTools
Add-DhcpServerInDC -DnsName 'SRV-01.tecno.test' -IPAddress 192.168.50.10
Add-DhcpServerv4Scope -Name 'LAN-ADM' -StartRange 192.168.50.20 -EndRange 192.168.50.49 -SubnetMask 255.255.255.192 -LeaseDuration 0.08:00:00 -State Active
Add-DhcpServerv4Scope -Name 'LAN-SOP' -StartRange 192.168.50.80 -EndRange 192.168.50.109 -SubnetMask 255.255.255.192 -LeaseDuration 0.08:00:00 -State Active
Set-DhcpServerv4OptionValue -ScopeId 192.168.50.0 -Router 192.168.50.1 -DnsServer 192.168.50.10 -DnsDomain 'tecno.test'
Set-DhcpServerv4OptionValue -ScopeId 192.168.50.64 -Router 192.168.50.65 -DnsServer 192.168.50.10 -DnsDomain 'tecno.test'
```

## Relay en R-01

1. Confirmar que el firmware ofrece DHCP relay, no simplemente DNS relay o WAN DHCP Client.
2. Seleccionar como lado de clientes la LAN .65 y como servidor destino 192.168.50.10. Guardar sin encender un DHCP local paralelo.
3. Verificar que las reglas permitan relay hacia .10 y las respuestas por R-01 entre ambas LAN. Revisar UDP 67 del relay/servidor y UDP 67/68 del lado de clientes según implementación.
4. Inspeccionar en la captura el `giaddr` o comportamiento equivalente del relay: debe identificar la subred Soporte, normalmente .65. Si identifica otra subred y el servidor no selecciona el ámbito correcto, registrar el fallo. No agregar un pool ajeno para ocultarlo.

Si no existe relay o no funciona, **G2 está bloqueado por capacidad**. Dos ámbitos creados en Server no solucionan ese bloqueo. No agregar RRAS al controlador, otra NIC o DHCP local como cambio silencioso de arquitectura.

## Comprobar G2

1. En PC-ADM y PC-SOP cambiar IPv4 y DNS a automático; ejecutar release/renew desde consola local, no en la NIC estática del servidor.
2. Verificar rango, máscara, gateway, DNS y DHCP Server .10 con ipconfig /all.
3. Asociar los dos móviles y comprobar concesiones de ambas LAN en SRV-01. Registrar MAC privada usada sin publicar identificadores innecesarios.
4. Capturar Discover/Offer/Request/ACK y el relay desde Soporte. Si ya tiene concesión, un renew puede no mostrar el intercambio inicial completo; documentar el caso.

**G2 aprobado:** clientes de ambas LAN reciben automáticamente opciones de su ámbito desde .10, sin DHCP alternativo, y mantienen acceso DNS/servicios.
