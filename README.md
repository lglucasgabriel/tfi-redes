# TecnoSoporte — TFI de Redes 2026

Repositorio del grupo para diseñar, montar, documentar y defender la red de una pequeña empresa de soporte informático. Áreas: **Administración** y **Soporte Técnico**.

## Decisión actual

**El usuario quiere DOS REDES DISTINTAS**, una por área. La variante de una sola LAN fue explorada y documentada, pero **ya no satisface el alcance pedido**. La idea de negocio TecnoSoporte se mantiene.

El enrutamiento y el cableado definitivo entre redes están pendientes de verificar en los routers reales. No afirmar que dos SSID, dos AP, rutas estáticas o una cadena de NAT resuelven por sí solos la separación y la comunicación necesarias para el dominio.

## Empezar acá

1. Leer [contexto](CONTEXTO.md), [estado actual](docs/estado-actual.md) y [decisiones](docs/decisiones.md).
2. Revisar [inventario completo](docs/inventario.md) y [arquitectura de dos redes](docs/arquitectura.md).
3. Consultar la [consigna original](consigna/TFI-Redes-2026.pdf).
4. Seguir el [plan de trabajo](docs/tareas.md) y registrar [pruebas reales](docs/pruebas.md).
5. Para agentes nuevos, leer [AGENTS.md](AGENTS.md) y usar el [prompt inicial](prompts/iniciar-agente.md).

Este repo comparte contexto técnico, decisiones y evidencias. Los agentes no comparten memoria ni razonamiento privado automáticamente: deben leer los archivos y sincronizar sus cambios mediante Git.

## Objetivo físico por validar

```mermaid
flowchart LR
  subgraph A[Red Administración]
    PA[PC Administración]
    SA[Conectividad Ethernet]
    APA[AP Administración]
    MA[Móvil Administración]
    SRV[Windows Server virtual]
    PA --- SA
    SA --- APA
    SA --- SRV
    APA -. Wi-Fi .- MA
  end
  R[Enrutamiento entre las dos redes — equipo y configuración por verificar]
  subgraph B[Red Soporte]
    SB[Conectividad Ethernet]
    PB[PC Soporte]
    APB[AP Soporte]
    MB[Móvil Soporte]
    PB --- SB
    SB --- APB
    APB -. Wi-Fi .- MB
  end
  SA --- R
  R --- SB
```

Los bloques Ethernet no implican dos switches dedicados comprados: hay **un TL-SF1008D** y se evaluarán los puertos LAN de los routers. No conectar todas las ramas por LAN al mismo switch común y declarar que están aisladas. El diagrama es un objetivo lógico, no un plano de puertos confirmado.

## Material disponible en el repo

- `consigna/`: PDF original solicitado por el usuario y extracción de texto para agentes.
- `docs/`: estado, inventario, requisitos, decisiones, configuración y validación.
- `referencias/una-lan/`: informe Word, fuente Markdown, planilla y figuras de la variante anterior, expresamente histórica.
- `evidencias/`: instrucciones y plantilla para resultados reales.
- `.github/`: plantillas de issues y pull requests.

El `.pkt` anterior de tres VLAN queda identificado en el registro de artefactos; no se publica su binario hasta revisar las credenciales incluidas. No existe todavía un `.pkt` verificado para el nuevo diseño de dos redes.

## Colaboración

Leer [CONTRIBUTING.md](CONTRIBUTING.md). Trabajar por ramas, registrar quién cambia cada equipo y utilizar PR para consolidar. Nunca publicar contraseñas, claves Wi-Fi, DSRM, tokens, ISO ni discos de VM. Consultar [SECURITY.md](SECURITY.md).
