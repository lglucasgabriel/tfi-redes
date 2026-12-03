# TecnoSoporte · TFI de Redes 2026

Dos departamentos, dos redes /26 y un Windows Server centralizado: Hyper-V, AD, DNS, DHCP con relay, permisos, GPO e intranet. **TFI aprobado con8**, informado por el autor el03/12/2026.

![Topología final suministrada por el autor](docs/diagramas/topologia-final.png)

## Empezar aquí

- **[Guía integral desde cero y estudio](docs/guia-completa-desde-cero.md)**: montaje, configuración, teoría, diagnóstico y pruebas.
- **[Copia del servidor: descarga e importación aislada](docs/servidor-compartido.md)**.
- **[Packet Tracer desde cero: configuración y prácticas](docs/practicas-packet-tracer.md)**.
- [Rutina antifallo de encendido](docs/rutina-antifallo-inicial.md).
- [Estado actual y límites](docs/estado.md), [arquitectura](docs/arquitectura.md), [inventario](docs/inventario.md).

## Servidor original, documentación y pruebas

**[Carpeta del TFI en Google Drive](https://drive.google.com/drive/folders/1jgM7qzmVINbLCN7BwLxqsdwYbgqPV9tF?usp=sharing)**

Según el autor incluye copia Hyper-V con usuarios/grupos/configuración y documentación/pruebas. Contenido remoto y restauración no verificados aquí. Solicitar claves por canal privado. Importar primero en red aislada; nunca original y copia del DC juntos en la misma red.

## Resumen

R-01 TL-WR850N V3: WAN .1/26 ADM, LAN .65/26 SOP. SW-ADM TL-SF1008D; SW-SOP TL-SF1005D V14.0. AP-ADM WA830RE .2; AP-SOP MW325R .66, sin DHCP local. SRV-01 .10 fijo, gateway.1,DNS.10, dominio tecno.test/TECNO. Todos los prefijos son192.168.50.x.

DHCP ADM .20–.49, SOP .80–.109, máscara255.255.255.192; relay en R-01 lado SOP hacia.10. Sin Internet/VLAN/NAT entre sectores. Grupos GG_Administracion/GG_Soporte, cuentas adm01/02 y sop01/02/03, carpetas Administracion/Soporte/Comun y unidades A/S/Z. Ocho cables, host/VM comparten un enlace.

## Detalle por etapa e historia

Las guías conservan cortes históricos: para reconstruir seguir la guía integral actual.

| Etapa | Documentos |
|---|---|
| Preparación/cables | [00](docs/00-preparacion.md), [01](docs/01-armado-fisico.md) |
| Router/AP | [02](docs/02-routers.md), [03](docs/03-ap-administracion.md), [04](docs/04-ap-soporte.md) |
| Hyper-V/AD/DHCP | [05](docs/05-virtualizacion.md), [06](docs/06-dominio-dns.md), [07](docs/07-dhcp-relay.md) |
| Permisos/clientes/GPO | [08](docs/08-usuarios-permisos.md), [09](docs/09-clientes-moviles.md), [10](docs/10-gpo.md) |
| IIS/monitoreo/PT/entrega | [11](docs/11-intranet.md), [12](docs/12-monitoreo.md), [13](docs/13-packet-tracer.md), [14](docs/14-pruebas-entrega.md) |

## Evidencia y alcance

[Consigna](consigna/TFI-Redes-2026.pdf), [criterios](docs/requisitos.md), [evidencias](evidencias/README.md), [fuentes](docs/fuentes.md), [decisiones](docs/decisiones.md), [respaldos](docs/respaldos-recuperacion.md), [actualización](sesiones/2026-12-03-guia-integral.md).

Aprobar no elimina límites técnicos: gateway WAN provisional, causa DHCP/USB sin demostrar, recuperación aislada sin ensayo documentado. Los modelos Cisco son equivalencias: no prueban firmware real ni dominio Windows. La imagen conserva rótulos originales por pedido del autor; diagramas anteriores son históricos.

## Colaborar y comprobar

Leer [AGENTS](AGENTS.md), [CONTRIBUTING](CONTRIBUTING.md), [seguridad](SECURITY.md). No publicar claves/discos en Git. Ejecutar:

~~~text
python scripts/verificar_documentacion.py
~~~

Revisa enlaces/coherencia documental, no certifica equipos.
