# 05 Virtualización e instalación de Windows Server

## Preparación

Confirmar PC anfitriona, edición Windows, virtualización, RAM y espacio reales. Usar una ISO oficial con licencia/evaluación válida. La ubicación propuesta es `D:\TFI-Redes\SRV-01` solo si existe D: y tiene espacio suficiente; adaptar la ruta local sin modificar el direccionamiento de red.

Perfil de laboratorio propuesto: Hyper-V, generación 2, 2 vCPU, 4 GB iniciales de RAM, disco VHDX dinámico de 80 GB. Conservar margen de disco; el máximo del VHDX no es espacio ya ocupado ni garantía de capacidad futura. Aumentar RAM según disponibilidad real y carga, sin depender de paginación como reemplazo.

## Crear la VM

1. Verificar Hyper-V instalado y operativo. Si requiere reinicio, guardar trabajo y realizarlo antes de crear/arrancar la VM.
2. Crear un conmutador **externo** llamado TFI-ADM asociado a Ethernet físico conectado al switch Administración. Permitir compartir la interfaz con el anfitrión si necesita gestión.
3. No activar identificador VLAN ni utilizar Default Switch/NAT o una red interna exclusiva para la exposición.
4. Crear VM SRV-01 con el perfil propuesto; conectar una NIC virtual a TFI-ADM y montar ISO.
5. Instalar Windows Server 2025 Standard con experiencia de escritorio, o edición equivalente compatible con la consigna. Seleccionar únicamente el disco virtual nuevo de esta VM; no instalar sobre discos físicos del anfitrión.
6. Completar contraseña local de Administrador en forma privada. No incorporarla a scripts, capturas o repo.
7. Desmontar la ISO al terminar y configurar arranque desde disco. No acumular checkpoints automáticos sin controlar espacio.

## Direccionamiento

1. Renombrar el sistema invitado a SRV-01 y reiniciar antes de la promoción de AD.
2. En su NIC configurar .10/26, gateway .1. DNS preferido .10 cuando se instala DNS; no poner DNS público alternativo.
3. HOST-01 puede usar .11/26 con gateway .1; en Hyper-V compartido se configura sobre vEthernet del anfitrión, no duplicando .10 en la placa física.
4. Comprobar hora/zona horaria. La sincronización temporal será necesaria para el dominio.
5. Desde PC-ADM .60 y PC-SOP .120 probar alcance a .10 con reglas apropiadas. Capturar que SRV-01 ve el origen .120, sin NAT.

## Criterio de avance

G1 aprobado, una sola NIC de datos en SRV-01 dentro de Administración, y acceso desde ambas redes. No agregar una segunda NIC al controlador o convertirlo en router para eludir la prueba. La VM no necesita Internet para prestar servicios internos; actualizaciones pueden prepararse fuera del montaje aislado y con autorización específica.
