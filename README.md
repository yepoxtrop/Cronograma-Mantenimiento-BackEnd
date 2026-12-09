# Inventario / Gestión de Activos TI (ACIEL, Colombia)

Este repositorio contiene la extensión del modelo ER existente para gestión de activos TI, con composición de hardware/software, puertos como componentes y catálogos controlados de velocidad y unidad de medida.

## Artefactos del repositorio

| Archivo | Descripción |
|---|---|
| `src/database/modelo_ER_clasico.drawio` | **Modelo ER principal (notación Chen)** con las 33 tablas del inventario (29 entidades + 4 intermedias) y sus campos dentro de cada entidad, RRHH externo en contenedor aparte y tablas intermedias como rombos + notas. |
| `diagrama_ER.drawio` | Diagrama ER en notación Crow's Foot (2 páginas: conceptual y relacional), generado desde el ER clásico y el modelo del DDL. |
| `src/database/Inventario_Core.sql` | **DDL canónico T-SQL para SQL Server** (base, tablas, auditoría, PK/FK/UNIQUE/CHECK/índices y trigger de regla de componente). No contiene datos semilla. |
| `schema_inventario.sql` | Espejo exacto del DDL canónico `src/database/Inventario_Core.sql`; se conserva para compatibilidad. No contiene datos semilla. |
| `diccionario_datos_inventario.xlsx` | **Diccionario de datos en Excel** (7 hojas: Diccionario, Tablas, Relaciones, ER_Entidades, Catálogos_Seed, RRHH_Externo, Convenciones). |
| `src/database/Insersts.sql` | Datos semilla T-SQL idempotentes: catálogos de activos, mantenimiento, software, componentes, marcas y modelos. |
| `src/database/generar_catalogo_marcas_modelos.py` | Genera el catálogo de marcas/modelos desde el export de `acs_inventario.public.activos` y reporta marcas faltantes o no reconocidas. |
| `README.md` | Este documento: diccionario, cardinalidades, supuestos y justificaciones. |

> `src/database/Inventario_Core.sql` es la fuente de verdad del DDL; `schema_inventario.sql` debe permanecer idéntico.
> Los datos semilla se ejecutan aparte con `src/database/Insersts.sql` después de crear los objetos.
> El modelado de mantenimiento es único (no hay `mantenimiento_red` ni `mantenimiento_hw`); el tipo se controla con `TIPO_MANTENIMIENTO`.

## Cómo abrir el diagrama

- **Web:** [app.diagrams.net](https://app.diagrams.net) → File → Open from → Device → seleccionar `src/database/modelo_ER_clasico.drawio`.
- **VS Code:** extensión *Draw.io Integration* (`hediet.vscode-drawio`) → abrir el archivo `.drawio`.
- **Desktop:** Draw.io Desktop si está instalado.

## Modelo ER clásico (`modelo_ER_clasico.drawio`)

Notación Chen con **campos dentro de cada entidad**:

- Rectángulo = entidad/tabla. `PK` subrayada y `FK` marcada.
- Rombo verde = relación. Rombo azul punteado = sincronización RRHH → inventario.
- Nota amarilla punteada = **tabla intermedia** (atributos de una relación N:M). Por eso no se dibujan como entidades.
- Contenedor punteado = `RRHH_Core` (**otra base de datos**, solo lectura, no se modifica).
- Contenedor sólido = `Inventario_Core` (base propuesta).

### Tablas del inventario (33: 29 entidades + 4 intermedias)

| Dominio | Tablas |
|---|---|
| Activo | `ACTIVO`, `ESTADO_ACTIVO`, `TIPO_ACTIVO`, `MARCA_ACTIVO`, `MODELO_ACTIVO` |
| Subtipos 1:1 | `COMPUTADOR`, `ROUTER`, `SWITCH`, `FIREWALL`, `TECLADO`, `MOUSE`, `MONITOR`, `USB` |
| Asignación | `ASIGNACION`, `DIRECCION_ASIGNACION`, `AREAS_SEDE`, `PUESTOS_TRABAJO` |
| Composición | `COMPONENTE`, `TIPO_COMPONENTE`, `VELOCIDAD`, `CAPACIDAD`, `SOFTWARE`, `TIPO_SOFTWARE` |
| Mantenimiento | `MANTENIMIENTO`, `TIPO_MANTENIMIENTO`, `ESTADO_MANTENIMIENTO`, `DETALLE_MANTENIMIENTO` |
| Proyección RRHH | `EMPLEADO_REF`, `USUARIO_APP` (borde discontinuo; no son maestros de personal) |

**Tablas intermedias (no se dibujan como entidad, se muestran como rombo + nota):**
`DETALLE_ASIGNACION` (Asignación↔Activo), `DETALLE_PUESTOS_TRABAJO` (Puesto↔Activo), `COMPOSICION_HW` (Activo↔Componente), `COMPOSICION_SW` (Activo↔Software).

### Integración con RRHH (sin FK entre bases)

`PERSONA` vive en `RRHH_Core`. En inventario se mantiene una **proyección de solo lectura** `EMPLEADO_REF`
(`id_persona_externa`, documento, nombre, área, cargo, sede, `sincronizado_en`).
`USUARIO_APP` se vincula opcionalmente a `EMPLEADO_REF` para saber quién registra asignaciones y mantenimientos.
Las columnas `empleado_id`, `tecnico_id`, `tecnico_asignador_id` y `tecnico_responsable_id` guardan el
**ID externo** y la asignación conserva `cedula_empleado` como snapshot, de modo que el acta no cambie si
RRHH modifica los datos después.

## Resumen del modelo

- **Tablas del inventario:** 33 (29 entidades + 4 intermedias), incluidas las proyecciones `EMPLEADO_REF` y `USUARIO_APP`.
- **RRHH externo:** `PERSONA`, `PROYECTO`, `CARGO`, `AREA` en `RRHH_Core` (solo lectura, sin FK entre bases); se muestran como referencia y no forman parte del DDL local.
- **Relaciones N:M resueltas:** `DETALLE_ASIGNACION` (Asignación↔Activo), `DETALLE_PUESTOS_TRABAJO` (Puesto↔Activo), `COMPOSICION_HW` (Activo↔Componente), `COMPOSICION_SW` (Activo↔Software).
- **Subtipos 1:1 (herencia desde `ACTIVO`):** `COMPUTADOR`, `ROUTER`, `SWITCH`, `FIREWALL`, `TECLADO`, `MOUSE`, `MONITOR`, `USB`.
- **Catálogos con seed:** `VELOCIDAD`, `TIPO_COMPONENTE`, `TIPO_SOFTWARE`, `TIPO_ACTIVO`, `ESTADO_ACTIVO`, etc.
- **Auditoría en todas las tablas:** `created_at, created_by, updated_at, updated_by, deleted_at, deleted_by, ip_origen, user_agent`.

## Dominios / contenedores

1. **RRHH_Core (otra BD)**: `PERSONA`, `PROYECTO`, `CARGO`, `AREA` — solo lectura.
2. **Proyección/Usuarios**: `EMPLEADO_REF`, `USUARIO_APP`.
3. **Asignación**: `ASIGNACION`, `DIRECCION_ASIGNACION`, `AREAS_SEDE`, `PUESTOS_TRABAJO`.
4. **Activo núcleo + Subtipos**: `ACTIVO` + 8 subtipos 1:1.
5. **Catálogos**: `TIPO_ACTIVO`, `ESTADO_ACTIVO`, `MARCA_ACTIVO`, `MODELO_ACTIVO`, `VELOCIDAD`, `CAPACIDAD`, `TIPO_COMPONENTE`, `TIPO_SOFTWARE`.
6. **Composición HW/SW**: `COMPONENTE`, `SOFTWARE` (+ intermedias `COMPOSICION_HW`, `COMPOSICION_SW`).
7. **Mantenimiento**: `MANTENIMIENTO`, `TIPO_MANTENIMIENTO`, `ESTADO_MANTENIMIENTO`, `DETALLE_MANTENIMIENTO`.


## Diccionario de datos (resumen)

### A) Modelo existente (extendido, no cambiado)

| Tabla | Columnas clave | Notas |
|---|---|---|
| `tipo_activo` | id PK, tipo_activo, observacion, +auditoria | Catálogo. |
| `estado_activo` | id PK, estado_activo, observacion, +auditoria | Catálogo. |
| `marca_activo` | id PK, marca_activo, observacion, +auditoria | Catálogo. |
| `modelo_activo` | id PK, marca_id FK, modelo_activo, observacion, +auditoria | Depende de marca. |
| `activo` | id PK, tipo_id FK, modelo_id FK, serial UQ, placa UQ, sede_ref_id FK SEDES_REF, estado_id FK, observacion, direccion_fotos_referencia, tecnico_id FK USUARIO_APP, proyecto_id (ID externo RRHH), +auditoria | **Supertipo**. Núcleo del inventario. `sede_ref_id` ubica el activo directamente en una sede. |
| `asignacion` | id PK, codigo, fecha_asignacion, fecha_aceptacion, acta, empleado_id FK EMPLEADO_REF, cedula_empleado (snapshot), tecnico_id FK USUARIO_APP, estado, observacion, +auditoria | Acta/entrega. El área/sede se deriva del puesto de trabajo, no de la asignación. |
| `direccion_asignacion` | id PK, direccion, asignacion_id FK, +auditoria | Dirección asociada a asignación. |
| `detalle_asignacion` | id PK, activo_id FK, asignacion_id FK, observacion, +auditoria | N:M Activo-Asignación. |
| `sedes_ref` | id PK, nombre UQ, observacion, +auditoria | Sede de referencia; agrupa áreas de sede. |
| `areas_sede` | id PK, area_se, sede_ref_id FK, observacion, +auditoria | Área organizacional; puede pertenecer a una sede de referencia. |
| `puestos_trabajo` | id PK, puesto, area_sede_id FK, observacion, +auditoria | Puesto por área. |
| `detalle_puestos_trabajo` | id PK, puesto_id FK, activo_id FK, observacion, +auditoria | Activos por puesto. |
| `tipo_mantenimiento` | id PK, tipo_mantenimiento, observacion, +auditoria | Catálogo. |
| `estado_mantenimiento` | id PK, estado_mantenimiento, observacion, +auditoria | Catálogo. |
| `mantenimiento` | id PK, fecha_programacion, fecha_realizacion, es_programado, activo_id FK, tecnico_asignador_id FK USUARIO_APP, tecnico_responsable_id FK USUARIO_APP, tipo_mantenimiento_id FK, estado_man_id FK, tiene_caso, observacion, +auditoria | Orden/mantenimiento. |
| `detalle_mantenimiento` | id PK, mantenimiento_id FK, detalle_mantenimiento, fecha, evidencia_foto_ruta, +auditoria | Detalle/evidencia. |

### B) Nuevas tablas (extensión)

| Tabla | Columnas clave | Notas |
|---|---|---|
| `EMPLEADO_REF` | id PK, id_persona_externa, numero_documento, nombre_completo, area, cargo, sede, activo, sincronizado_en, +auditoria | **Proyección local de RRHH** (solo lectura). No hay FK hacia `RRHH_Core`. |
| `USUARIO_APP` | id PK, empleado_ref_id FK, usuario UQ, email, rol, activo, +auditoria | Usuario de la aplicación; se vincula al empleado proyectado. |
| `CAPACIDAD` | id PK, valor NUMERIC, unidad, descripcion, +auditoria | Capacidad continua (RAM, disco, USB). |
| `velocidad` | id PK, nombre UQ, valor_estandar NUMERIC, unidad VARCHAR(10), categoria CHECK(bus,red,memoria,video,enlace), observacion, +auditoria | Catálogo discreto de estándares. |
| `tipo_componente` | id PK, nombre UQ, observacion, +auditoria | Tipos HW/puertos. |
| `componente` | id PK, tipo_componente_id FK, nombre, marca_id FK, modelo, velocidad_id FK NULL, capacidad_id FK NULL, observacion, +auditoria | Componente genérico; regla por trigger. |
| `COMPOSICION_HW` | id PK, activo_id FK, componente_id FK, cantidad DEFAULT 1, ubicacion, serial_componente, fecha_instalacion, observacion, +auditoria | N:M composición HW (tabla intermedia). |
| `tipo_software` | id PK, nombre UQ, observacion, +auditoria | Seed tipos SW. |
| `software` | id PK, tipo_software_id FK, nombre, version, editorial, observacion, +auditoria | Catálogo SW. |
| `COMPOSICION_SW` | id PK, activo_id FK, software_id FK, version_instalada, licencia, ruta_instalador, fecha_instalacion, observacion, +auditoria | N:M composición SW (tabla intermedia). |

### C) Subtipos 1:1 de `activo`

| Tabla | PK/FK | Columnas propias |
|---|---|---|
| `computador` | activo_id PK,FK->activo | direccion_ip VARCHAR(45), desktop_name, es_dominio BIT, sistema_operativo |
| `router` | activo_id PK,FK->activo | firmware, tipo_wan, numero_puertos |
| `switch` | activo_id PK,FK->activo | firmware, gestionable BIT, numero_puertos |
| `firewall` | activo_id PK,FK->activo | firmware, tipo_wan, licencia |
| `monitor` | activo_id PK,FK->activo | frecuencia_hz NUMERIC(6,2), tamano_pulgadas NUMERIC(5,2), resolucion |
| `teclado` | activo_id PK,FK->activo | entrada_tipo, tipo_teclado |
| `mouse` | activo_id PK,FK->activo | tipo_mouse |
| `usb` | activo_id PK,FK->activo | tipo_usb, velocidad_id FK->velocidad, capacidad_id FK->capacidad |

## Cardinalidades principales

| Relación | Cardinalidad | Nota |
|---|---:|---|
| marca_activo → modelo_activo | 1:N | |
| tipo_activo / estado_activo / modelo_activo → activo | 1:N | |
| usuario_app → activo (tecnico_id) | 1:N | Técnico responsable/creador (FK local a `USUARIO_APP`). |
| activo → subtipos | 1:1 | Herencia (supertipo/subtipo). |
| activo ↔ componente | N:M | Resuelta por `composicion_hw` (`COMPONE_HW`). |
| activo ↔ software | N:M | Resuelta por `composicion_sw` (`COMPONE_SW`). |
| activo ↔ asignacion | N:M | Resuelta por `detalle_asignacion` (`DETALLA`). |
| asignacion → empleado_ref (empleado_id) | N:1 | FK local a la proyección `EMPLEADO_REF`; `cedula_empleado` es snapshot. |
| asignacion → usuario_app (tecnico_id) | N:0..1 | Técnico que registra el acta. |
| asignacion → direccion_asignacion | 1:N | |
| puestos_trabajo → detalle_puestos_trabajo | 1:N | Activos por puesto. |
| areas_sede → puestos_trabajo | 1:N | El área/sede agrupa puestos; no se asigna directamente al acta. |
| sedes_ref → areas_sede | 1:N | Una sede de referencia agrupa varias áreas de sede. |
| sedes_ref → activo | 1:N | Ubicación directa del activo en una sede al crearlo. |
| activo → mantenimiento | 1:N | |
| mantenimiento → usuario_app (asignador/responsable) | N:0..1 | |
| mantenimiento → detalle_mantenimiento | 1:N | |
| componente → tipo_componente/marca/velocidad/capacidad | N:1 / N:0..1 | |

## Seeds

Los catálogos se cargan con `src/database/Insersts.sql`. Todos los bloques usan `NOT EXISTS`, por lo que el script puede ejecutarse varias veces sin duplicar filas.

### Unidades (`VELOCIDAD.unidad` / `CAPACIDAD.unidad`)
`GB, TB, MB, GHz, MHz, Gbps, Mbps, MT/s`

### `velocidad`
`USB 2.0 (480 Mbps, bus)`, `USB 3.0 Gen1 (5 Gbps, bus)`, `USB 3.2 Gen2 (10 Gbps, bus)`, `100 Mbps (red)`, `1 Gbps (red)`, `2.5 Gbps (red)`, `10 Gbps (red)`, `DDR4-2133 (2133 MT/s, memoria)`, `DDR4-3200 (3200 MT/s, memoria)`, `PCIe 3.0 x16 (16 Gbps, bus)`, `HDMI 2.0 (18 Gbps, video)`, `DisplayPort 1.4 (32.4 Gbps, video)`, `1.5Gbps (SATA 1.0, almacenamiento)`, `3Gbps (SATA 2.0, almacenamiento)`, `6Gbps (SATA 3.0, almacenamiento)`, `PCIe3 (NVMe PCIe 3.0, bus)`, `6400MHz (DDR5, memoria)`, `S/D (sin dato)`.

### `capacidad`
27 combinaciones `valor + unidad` (de 1 GB a 10 TB, incluidas 1.5 TB y capacidades de SSD/HDD de 60 GB a 512 GB), cada una con su descripción de uso. El detalle está en `src/database/Insersts.sql`.

### `estado_activo`
8 estados: `ALISTAMIENTO`, `BAJA`, `DISPONIBLE`, `EN PROCESO DE BAJA`, `EN SITIO`, `ASIGNADO`, `EN DIAGNÓSTICO`, `EN REPARACION`, cada uno con su observación.

### `areas_sede` / `puestos_trabajo`
11 áreas/sedes y 171 puestos (`GH`, `CON`, `RAD`, `CASA4`, `SIS`, `REC`, `CONT`, `PIL`, `SJP`, `SJS`, `GER`). El puesto resuelve su área por nombre, no por `IDENTITY`.

### `tipo_componente`
`Procesador, Memoria RAM, Almacenamiento SSD, Almacenamiento HDD, Tarjeta de video, Fuente de poder, Tarjeta de red, Ventilador, Puerto LAN, Puerto Fast Ethernet, Puerto Gigabit, Puerto 2.5G, Puerto Serial, Puerto Consola, Puerto USB, Puerto VGA, Puerto HDMI, Puerto DisplayPort`.

### `tipo_software`
31 categorías, desde `SISTEMA OPERATIVO` hasta `SIN DEFINIR` (por ejemplo: navegador, ofimática, antivirus, base de datos, IDE, ERP, virtualización, drivers y utilidades). El detalle está en `src/database/Insersts.sql`.

## Justificación: velocidad como catálogo vs capacidad como catálogo con valor

- **Velocidad = estándar discreto (catálogo).** Los puertos, buses, memorias y enlaces se rigen por normas/estándares con nombre y valor conocido (USB 3.2 Gen2, 1 Gbps, DDR4-3200, HDMI 2.0). Modelarlos como catálogo evita inconsistencias ("1Gbps", "1 Gbps", "1000Mbps"), permite filtrar/reportar por estándar y asociar la unidad correcta.
- **Capacidad = valor + unidad en un catálogo propio.** `CAPACIDAD(valor, unidad, descripcion)` permite registrar 8 GB, 16 GB, 480 GB, 1 TB, 1.5 TB sin repetir la unidad en cada activo; `COMPONENTE` y `USB` referencian `capacidad_id`.
- **Regla en `COMPONENTE`:** si el tipo es de puerto/enlace debe usar `velocidad_id`; si es almacenamiento o memoria debe usar `capacidad_id`. Se implementa con el trigger `TRG_COMPONENTE_REGLA` del DDL porque la regla depende de `TIPO_COMPONENTE.nombre`.

## Supuestos tomados

1. **Empleados y usuarios viven en `RRHH_Core`.** No se crea tabla `personas` en inventario y no hay FK entre bases. `EMPLEADO_REF` es una proyección local (sincronización/ETL de solo lectura) y `USUARIO_APP` es el usuario de la aplicación vinculado opcionalmente a esa proyección. `ASIGNACION.empleado_id` referencia `EMPLEADO_REF(id)` y `ACTIVO.tecnico_id` / `ASIGNACION.tecnico_id` / `MANTENIMIENTO.tecnico_*` referencian `USUARIO_APP(id)` (FK locales). Solo `EMPLEADO_REF.id_persona_externa` y `ACTIVO.proyecto_id` son IDs externos de RRHH sin FK; `ASIGNACION.cedula_empleado` se conserva como snapshot histórico.
2. **Puertos como componentes.** Los puertos físicos/lógicos se modelan en `tipo_componente` + `componente` + `COMPOSICION_HW`, no como columnas en subtipos. Ejemplo: router con 4 puertos Gigabit = una fila en `COMPOSICION_HW` con `cantidad=4`, o 4 filas con `ubicacion` distinta si se requiere tracking individual.
3. **Herencia desde `activo`, no desde `mantenimiento`.** Los subtipos representan "es-un" activo; el tipo de mantenimiento se controla con `TIPO_MANTENIMIENTO` (no hay tablas de subtipo de mantenimiento).
4. **`USB` como subtipo de activo.** Se usa cuando el USB es un asset independiente; los puertos USB de un PC van como componentes.
5. **Auditoría completa en todas las tablas**, incluyendo catálogos y subtipos, por trazabilidad uniforme.
6. **`created_by/updated_by/deleted_by` en auditoría** se modelan como INT con referencia lógica a `USUARIO_APP(id)`. No se crea FK física para evitar ciclos (incluida la propia `USUARIO_APP`) y permitir auditoría durante el arranque; la integridad se controla por aplicación.
7. **Motor objetivo: SQL Server.** `src/database/Inventario_Core.sql` (con su espejo `schema_inventario.sql`) es T-SQL ejecutable (`CREATE DATABASE`, `INT IDENTITY`, `VARCHAR(MAX)`, `BIT`, `DATETIME2`, `SYSUTCDATETIME()`). El `TEXT` del diagrama equivale a `VARCHAR(MAX)`.
8. **`serial` y `placa` son únicos cuando tienen valor.** En SQL Server un `UNIQUE` normal solo admite un NULL, por eso el DDL usa índices únicos filtrados (`WHERE [serial] IS NOT NULL`). Igual criterio para `SOFTWARE(nombre,version)` y `COMPOSICION_HW(activo_id,componente_id,ubicacion)`.
9. **No se eliminó ni renombró** ninguna tabla/campo del modelo existente; solo se extendió.

## Ejecución DDL

`src/database/Inventario_Core.sql` es **T-SQL para SQL Server**: crea `Inventario_Core` si no existe, crea las tablas,
auditoría, PK/FK/UNIQUE/CHECK, índices de apoyo (incluidos los únicos filtrados para `serial`/`placa` con NULL) y el trigger de regla de componente.
Los catálogos se cargan por separado con `src/database/Insersts.sql`.
Ambos scripts incluyen las opciones `SET` requeridas por los índices filtrados (`QUOTED_IDENTIFIER`, `ANSI_NULLS`, `ARITHABORT`, etc.).

```powershell
sqlcmd -S <servidor> -E -C -i src/database/Inventario_Core.sql
sqlcmd -S <servidor> -E -C -i src/database/Insersts.sql
```

`-C` acepta el certificado del servidor en entornos de desarrollo. Se ejecuta con `GO` entre lotes.
`schema_inventario.sql` es una copia espejo del DDL canónico: si se modifica el modelo, hay que actualizar ambos archivos y verificar que sigan siendo idénticos.

## Validación rápida

- Abrir `src/database/modelo_ER_clasico.drawio` en draw.io: debe mostrar las entidades con sus campos, sin error XML.
- Abrir `diccionario_datos_inventario.xlsx`: 7 hojas, 33 tablas del inventario + 4 entidades de RRHH externo; la hoja `ER_Entidades` refleja el ER dibujado y marca si cada columna está documentada.
- Ejecutar `src/database/Inventario_Core.sql` y luego `src/database/Insersts.sql` en SQL Server 2016 SP1+ (`CREATE OR ALTER TRIGGER`). Validado en SQL Server 2019 Developer: **33 tablas, 39 FK, 18 UNIQUE, 11 CHECK, 39 índices secundarios (4 únicos filtrados), 1 trigger** y carga de semillas repetible sin duplicados.
- Verificar seeds: `SELECT * FROM TIPO_ACTIVO; SELECT * FROM VELOCIDAD; SELECT * FROM CAPACIDAD; SELECT * FROM TIPO_COMPONENTE; SELECT * FROM TIPO_SOFTWARE;`
- Probar regla componente: insertar un `Puerto USB` con `capacidad_id` debe fallar por trigger.