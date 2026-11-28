# Arquitectura de dos redes — por validar

## Requisitos de la decisión actual

- Una red para Administración y otra para Soporte Técnico.
- Al menos dos AP, dos móviles, un switch y equipos principales cableados.
- Windows Server virtual, dominio, DNS, DHCP, SMB, GPO e intranet accesibles según permisos.
- No depender de que el TL-SF1008D implemente VLAN: es un switch común.

Dos subredes IP sobre el mismo switch sin separación no equivalen a dos redes aisladas. Si se requiere separación física, mantener bridges distintos unidos por interfaces que enruten. Los puertos LAN de un router doméstico suelen pertenecer al mismo switch interno: comprobarlo.

## Plan de direcciones candidato — NO aplicar todavía

| Área | Subred candidata | Hosts útiles | Broadcast |
|---|---|---|---|
| Administración | `192.168.50.0/26` | `.1` a `.62` | `.63` |
| Soporte | `192.168.50.64/26` | `.65` a `.126` | `.127` |

Máscara candidata: `255.255.255.192`. Un router que conecte directamente ambas redes puede funcionar sin una tercera subred de tránsito. Si se usan dos routers con un enlace de tránsito separado, se tendrá una tercera subred; no llamarlo «solo dos subredes».

Mantener `.10` como candidato para SRV-01 en Administración, `.2` como candidato para AP Administración y `.66` para AP Soporte. Gateways, ámbitos y reservas se fijan únicamente al confirmar el dispositivo que enruta. La antigua `.3/27` del AP de Soporte debe cambiar si se adopta este plan.

## Opciones a comprobar

1. **Router doméstico con interfaces WAN/LAN enrutadas:** requiere comprobar paso bidireccional, NAT y firewall. Tener rutas estáticas no basta. No trasladar a Internet la administración o SMB para forzar conectividad.
2. **Dos routers y tránsito:** replica el ejemplo discutido, pero agrega otra subred y exige rutas de retorno; centralizar DHCP requiere relay u otra arquitectura justificada.
3. **Router software en PC/VM:** alternativa si los equipos domésticos no sirven. Puede requerir interfaces Ethernet adicionales no confirmadas; no suponer que el usuario ya las tiene.
4. **Servidor conectado a dos redes:** no adoptarlo como atajo sin diseñar interfaces y DNS. Un controlador de dominio multihomed o enrutando agrega complejidad; evaluar un router separado cuando sea posible.

## Criterio de aceptación del routing

Comprobar desde ambos sectores acceso al servidor por IP y nombre, autenticación al dominio, SMB, intranet y las concesiones DHCP correctas. Registrar rutas, interfaz de origen/destino y reglas aplicadas. No dar por válida una prueba que solo permita navegar hacia un puerto mediante NAT.

## Identidades que se mantienen

Dominio `tecno.test`, NetBIOS `TECNO`, servidor `SRV-01`, OU `TFI2026` con Usuarios, Grupos y Equipos. Grupos globales `GG_Administracion` (celina, gabriel) y `GG_Soporte` (dylan, nacho, ramiro), distribución funcional propuesta.

Carpetas `Administracion`, `Soporte` y `Comun`: cada grupo modifica su carpeta y no accede a la contraria; ambos modifican Comun. Aplicar permisos SMB y NTFS. Los permisos no sustituyen la separación de red.
