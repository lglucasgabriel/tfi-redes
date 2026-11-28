param(
 [string]$Destino = '192.168.50.10',
 [ValidateRange(1,1000)][int]$Muestras = 10,
 [ValidateRange(1,60)][int]$IntervaloSegundos = 1,
 [string]$Salida = '.\salidas-locales\disponibilidad.csv'
)
$ErrorActionPreference = 'Stop'
# Solo genera ICMP y un CSV local. No configura equipos.
$tfiDirectory = Split-Path -Path $Salida -Parent
if ($tfiDirectory -and -not (Test-Path -LiteralPath $tfiDirectory)) { New-Item -ItemType Directory -Path $tfiDirectory | Out-Null }
if (Test-Path -LiteralPath $Salida) { throw 'El CSV ya existe; elegir otro nombre para no sobrescribir mediciones.' }
$tfiPing = New-Object System.Net.NetworkInformation.Ping
try {
 $tfiRows = for ($tfiIndex=1; $tfiIndex -le $Muestras; $tfiIndex++) {
  try {
   $tfiReply = $tfiPing.Send($Destino,2000)
   [pscustomobject]@{ Fecha=(Get-Date).ToString('o'); Muestra=$tfiIndex; Destino=$Destino; Estado=[string]$tfiReply.Status; Milisegundos=$(if ($tfiReply.Status -eq 'Success') {$tfiReply.RoundtripTime} else {$null}) }
  } catch {
   [pscustomobject]@{ Fecha=(Get-Date).ToString('o'); Muestra=$tfiIndex; Destino=$Destino; Estado='Error'; Milisegundos=$null }
  }
  if ($tfiIndex -lt $Muestras) { Start-Sleep -Seconds $IntervaloSegundos }
 }
 $tfiRows | Export-Csv -LiteralPath $Salida -NoTypeInformation -Encoding UTF8
 $tfiRows
} finally { $tfiPing.Dispose() }
