# Contexto operativo

TecnoSoporte representa una pequeña empresa con Administración y Soporte Técnico. El objetivo es implementar y defender el TFI de Redes 2026 con servicios Windows Server, dos AP, clientes cableados y móviles.

La topología única de este repositorio es la seleccionada en docs/diagramas/topologia-seleccionada.png: dos routers físicos con un enlace WAN a WAN de tránsito; una LAN por área; WA830RE en Administración y Zyxel en Soporte. La PC anfitriona aloja Windows Server virtual en Administración.

No hay salida a Internet en este diseño. El enlace entre WAN no se trata como conexión al proveedor. Los nombres comerciales de los puertos no prueban capacidad de routing: deben aprobarse las pruebas de las etapas 00 y 02.

Las guías anteriores se reemplazaron y no se consideran instrucciones vigentes. La documentación actual no asigna tareas a personas. Estado inicial: diseño seleccionado y PC conectadas según información previa; puertos definitivos, AP, routing, relay y servicios aún pendientes de verificación para esta topología.

El contexto compartido describe decisiones técnicas y evidencia, no memoria privada de agentes. Cualquier cambio de arquitectura debe quedar registrado y reflejarse en tablas, imagen, pruebas, Packet Tracer e informe final.
