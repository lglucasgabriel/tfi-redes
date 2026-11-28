# Estado actual

Fecha inicial: 2026-11-28. Actualizar con resultados concretos, no expectativas.

| Componente | Estado real conocido | Próximo paso |
|---|---|---|
| Idea de negocio | Acordada: TecnoSoporte, Administración y Soporte | Mantener escenario |
| Cantidad de redes | Usuario exige DOS redes distintas | Definir routing viable |
| Inventario | Informado por usuario; ver inventario | Registrar versión y firmware |
| PC físicas | Usuario confirmó «listo las pcs conectadas» | Relevar a qué puertos y equipos; cableado aún no definitivo |
| AP | Instrucciones de variante plana distribuidas; sin resultados informados | Confirmar qué se aplicó y adaptar IP al diseño nuevo |
| Hyper-V de Gabriel | Habilitado el 27/11; requería reinicio | Confirmar reinicio y vmms operativo |
| ISO Server en D: | Existencia previamente comprobada | Verificar disponibilidad actual |
| VM de Gabriel | Carpeta preparada, instalación NO confirmada | Evitar duplicar VM existente |
| Server de un amigo | Usuario indicó que tiene Windows Server; guía enviada | Identificar anfitrión, versión, VM y red |
| AD DS, DNS, DHCP, SMB, IIS, GPO | Procedimientos entregados, resultados desconocidos | Revisar y configurar para dos redes |
| Packet Tracer | Archivo previo de tres VLAN revisado | Crear versión consistente con arquitectura final |
| Informe Word | Base de 38 páginas para UNA LAN | Actualizar tras resolver las dos redes |
| Validaciones físicas | Sin evidencia recibida | Ejecutar plan de pruebas |

## Datos de la preparación previa de la PC de Gabriel

- Windows 11 Pro, 16 GB RAM; se planificó Hyper-V.
- Carpeta de VM: `D:\TFI-Redes\SRV-01`.
- Propuesta: generación 2, 2 vCPU, 4 GB iniciales y disco dinámico 80 GB; revisar recursos actuales.
- ISO observada: `D:\26100.32230.260111-0550.lt_release_svc_refresh_SERVER_EVAL_x64FRE_es-es.iso`.
- El espacio libre y la RAM disponible cambian: volver a medir antes de instalar.
- No confundir esta preparación con el Windows Server que tiene otro integrante. Elegir qué máquina será el servidor final.

## Coordinación inmediata

No aplicar nuevas IP o nuevos ámbitos DHCP mientras otra persona sigue una guía antigua. Reunir el estado de cada AP y del servidor, comunicar el diseño elegido y realizar cambios por etapas. No encender dos servidores con la misma IP o dos bosques independientes con el mismo nombre en el mismo montaje.
