# Contexto compartido

Traspaso inicial: **28 de noviembre de 2026**, Argentina. Integrantes mencionados: Celina, Dylan, Gabriel, Nacho y Ramiro. Las cuentas GitHub y asignaciones reales de equipos no están registradas.

## Objetivo

Rendir el TFI de Redes con una infraestructura física/virtual para TecnoSoporte. El usuario prefiere aprovechar equipos disponibles y cables terminados, sin rack, UPS ni compras innecesarias.

## Evolución

1. Se diseñó Administración, Soporte e Infraestructura en tres VLAN y un router Cisco en Packet Tracer.
2. Al no conseguir equipamiento confirmado para VLAN, se exploró una LAN /27 con dos routers como AP.
3. Se generó un informe Word de 38 páginas para esa variante. Contiene diseño y plan de pruebas, no evidencia inventada de implementación.
4. Se exploró un ejemplo de dos routers con dos redes de áreas y una tercera subred de tránsito, conservando TecnoSoporte como negocio.
5. Con el inventario concreto se propuso de nuevo una LAN usando WA830RE y MW325R como AP. Se entregaron instrucciones paralelas de AP y Windows Server; el usuario confirmó las PC conectadas.
6. **El usuario corrigió el alcance: quiere dos redes distintas.** Esa decisión reemplaza la LAN única como objetivo, pero aún requiere validar cómo enrutar con los equipos reales.
7. El usuario solicitó cargar este contexto, todos los dispositivos y el PDF de la consigna en `https://github.com/lglucasgabriel/tfi-redes.git`.

## Qué sigue

Registrar revisiones de hardware y firmware de MW325R y WR850N. Verificar si pueden enrutar sin obstáculos de NAT/firewall y cómo se atenderá DHCP central. Elegir una arquitectura que alcance dominio, DNS, SMB y móviles en ambas redes. Solo después fijar puertos y direcciones finales.

## Límites

Las instrucciones previas de AP `.2` y `.3` dentro de una /27 NO representan dos redes. La guía de Server anterior debe ajustarse al nuevo alcance. No se conoce si los compañeros ya aplicaron esos ajustes; preguntar y registrar antes de cambiarlos.

El trabajo de otro grupo se usó como referencia documental; sus usuarios, resultados y capturas no son propios y no se incorporan como evidencia de TecnoSoporte.
