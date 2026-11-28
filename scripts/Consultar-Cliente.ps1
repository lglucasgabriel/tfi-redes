param([string]$Servidor = '192.168.50.10')
$ErrorActionPreference = 'Continue'
# Solo consultas. No cambia IP, DNS, firewall ni pertenencia al dominio.
Write-Output '=== Configuracion IP ==='
Get-NetIPConfiguration
Write-Output '=== Rutas IPv4 ==='
Get-NetRoute -AddressFamily IPv4 | Select-Object DestinationPrefix,NextHop,InterfaceAlias,RouteMetric
Write-Output '=== DNS de interfaces ==='
Get-DnsClientServerAddress -AddressFamily IPv4
Write-Output '=== Consultas DNS internas ==='
Resolve-DnsName SRV-01.tecno.test -Server $Servidor
Resolve-DnsName intranet.tecno.test -Server $Servidor
Resolve-DnsName _ldap._tcp.dc._msdcs.tecno.test -Type SRV -Server $Servidor
Write-Output '=== Puertos de servicio ==='
Test-NetConnection -ComputerName $Servidor -Port 445
Test-NetConnection -ComputerName $Servidor -Port 80
Write-Output '=== Identidad actual ==='
whoami
Write-Output 'Revisar datos del entorno antes de publicar la salida.'
