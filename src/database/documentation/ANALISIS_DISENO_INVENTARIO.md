# Análisis de `DataBase.sql` y diseño propuesto de la base de inventario

> Fecha: 2026-11-30
> Alcance: revisión de `src/database/DataBase.sql`, contraste con `Inventario_Antiguo.sql`,
> `script_rh.sql`, `InsertDataBase.sql`, los CSV de `src/database/data` y el contrato
> Prisma 8 (`src/prisma/contract.prisma`).
> Restricción: `script_rh.sql` (RRHH_Core) **no se modifica**.
>
> Decisiones acordadas: el inventario vivirá en **SQL Server** (el borrador estaba en
> PostgreSQL), el alcance cubre **todos los tipos de activo** y por ahora **solo se deja el
> análisis** (sin generar DDL ni tocar `contract.prisma`).

---

## 1. Resumen ejecutivo

`DataBase.sql` es un buen primer borrador, pero hoy modela **solo computadores** y no cubre
tres necesidades centrales del sistema: **asignaciones a empleados**, **histórico de activos**
y **programación/ejecución de mantenimientos**. Además tiene problemas de integridad
(FKs faltantes y duplicadas), de tipos de datos y de nomenclatura.

La recomendación es separar responsabilidades en dos bases:

| Base | Motor | Responsabilidad |
|---|---|---|
| `RRHH_Core` (`script_rh.sql`) | SQL Server | Personas, contratos, cargos, áreas, sedes, empresas. **No se toca.** |
| `Inventario_Core` (nuevo) | SQL Server | Activos, componentes, software, asignaciones/actas, movimientos, histórico, mantenimiento. |

SQL Server **tampoco permite FKs entre bases distintas**, aunque estén en la misma instancia.
Por eso la base de inventario debe guardar una **proyección local de empleados**
(`employee_ref`) sincronizada desde RRHH, más un **snapshot** de los datos del empleado al
momento de la asignación. Así la integridad se mantiene dentro de inventario y el histórico
no se rompe si RRHH cambia. Las consultas de solo lectura entre bases (nombres de 3 partes)
siguen siendo posibles si ambas viven en la misma instancia.

---

## 2. Contexto de los tres scripts

### 2.1 `script_rh.sql`
- Es un dump de **SQL Server** de la base `RRHH_Core` (UTF-16).
- Contiene ~60 tablas, entre ellas las relevantes para inventario:
  - `PERSONA` (`Id`, `IdTipoDocumento`, `NumeroDocumento` único, nombres, `IdEstado`).
  - `CONTRATO` (`IdPersona`, `IdEmpresa`, `IdCargo`, `NumeroContrato`, `FechaInicio`, `FechaFin`, `IdEstado`).
  - `CARGO` (`IdArea`, `NombreCargo`, `IdEstado`).
  - `AREA`, `SEDE`, `EMPRESA`, `CIUDAD`, `DEPARTAMENTO`.
- Usa `IdEstado` y `CreadoEn`/`ActualizadoEn` en casi todas las tablas.
- **No se modifica.** Inventario solo lee/sincroniza.

### 2.2 `Inventario_Antiguo.sql`
- Dump de **PostgreSQL 12** de una aplicación Laravel.
- Solo contiene tablas de autenticación/permisos (`users`, `roles`, `permissions`,
  `role_user`, `permission_role`, `migrations`, `cache`, `failed_jobs`).
- La migración `2022_04_01_145659_add_inventario_to_empleados` confirma que existía una
  tabla/columna de empleados con inventario, pero **las tablas de activos, empleados y
  asignaciones no están en el dump**.
- Conclusión: de este archivo solo se rescatan los **permisos/flujo funcional**
  (`activos.*`, `empleados.*`, `asignaciones.store`, `asignaciones.pdf`,
  `detalles.devolucion`, `movimientos.store`, `reportes-activos.*`,
  `tipos_activos.*`, `tipos-vida-util.*`). Los datos reales están en los CSV.

### 2.3 `DataBase.sql`
- Es un **borrador con sintaxis PostgreSQL** (`GENERATED ALWAYS AS IDENTITY`, `BOOL`, `TEXT`),
  pero el destino acordado es **SQL Server**, así que el DDL final debe reescribirse en T-SQL
  (`IDENTITY(1,1)`, `BIT`, `NVARCHAR`, `DATETIME2`/`DATETIMEOFFSET`, etc.). La lógica del
  modelo se mantiene; cambia la sintaxis.
- Modelo actual: catálogos + `device` + `detail_device` + software + mantenimiento + tareas.
- Contrato Prisma 8 ya inferido en `src/prisma/contract.prisma`.
- La aplicación (`src/modules/device/*`, `src/classes/device.ts`) consulta directamente
  `Device`, `User` (técnico y responsable), `Maintenance` y `Task`.

---

## 3. Análisis detallado de `DataBase.sql`

### 3.1 Modelo actual (resumen)

```
area, rol ──> user
brand, device_model, location, supplier ──> device
device ──> list_software ──> detail_list_software ──> software ──> type_software
device ──> detail_device ──> cpu, ram, disk, gpu, capacity_storage, capacity_speed
device ──> maintenance ──> maintenance_status, type_maintenance
device ──> task ──> type_task
project (tabla huérfana, sin relaciones)
```

### 3.2 Hallazgos por severidad

#### Críticos (impiden cumplir el objetivo)

| # | Hallazgo | Impacto |
|---|---|---|
| C1 | **No existe modelo de asignaciones.** No hay `assignment`, `assignment_item`, acta, entrega, devolución ni movimiento. | No se puede saber quién tiene qué activo, desde cuándo, ni generar actas. Es el núcleo del sistema. |
| C2 | **No existe histórico de activos.** `device` es una foto mutable; no hay eventos, cambios de ubicación, transferencias, bajas ni timeline. | Se pierde la trazabilidad exigida ("manejar el histórico"). |
| C3 | **El mantenimiento no permite programación.** `maintenance.date_end` es `NOT NULL` y `CHECK (date_start < date_end)`, y hay dos estados (`id_initial_status`, `id_final_status`) en la misma fila. | No se puede crear una orden *programada* sin fecha de fin, ni seguir transiciones de estado. |
| C4 | **`maintenance` y `task` son modelos paralelos y desconectados.** `task` no tiene `id_maintenance`; `maintenance` no tiene tareas. | No se puede modelar "orden de mantenimiento con checklist/tareas". |
| C5 | **`device` es solo para computadores.** `detail_device` exige CPU, RAM, disco y GPU `NOT NULL`. | No se pueden inventariar monitores, impresoras, periféricos, red, etc. |
| C6 | **No hay estados del activo.** No existe `available / assigned / in_maintenance / retired / lost`. | No se puede bloquear la asignación de un activo en mantenimiento ni gestionar bajas. |
| C7 | **Dependencia dura de `user` (RRHH) dentro de inventario.** `device.id_technician` y `device.id_manager_system` son `NOT NULL` y referencian `"user"`. | La base de inventario no puede ser independiente de RRHH; además obliga a que todo activo tenga técnico y responsable. |

#### Altos (integridad y modelo)

| # | Hallazgo | Impacto |
|---|---|---|
| A1 | `detail_device.id_device` **no tiene FK** a `device`. | Permiten detalles huérfanos. |
| A2 | **FK duplicada**: `detail_list_software.id_software` se declara dos veces (`software_to_list_software` y `software_to_detail_list_software`). | Ruido y mantenimiento confuso; la primera está mal nombrada. |
| A3 | **Relación de software duplicada**: `device → list_software → detail_list_software` y además `detail_device.id_list_software → list_software`. | Dos caminos para lo mismo, sin unicidad; ambigüedad de qué lista usa el equipo. |
| A4 | `project` se crea pero **ninguna tabla la referencia**. | Tabla muerta; el inventario legado sí manejaba proyecto por equipo. |
| A5 | `type_software.type_software` y `software.software` **no son `UNIQUE`**. | Duplicados de catálogo. |
| A6 | `task.title VARCHAR(20) UNIQUE`. | Títulos de tarea limitados a 20 caracteres y únicos globalmente; inviable. |
| A7 | `maintenance.is_finalized` es redundante con `id_final_status`. | Dos fuentes de verdad para el mismo estado. |
| A8 | `device.warranty BOOL NULL DEFAULT True`. | Booleano tri-estado; mejor `warranty_end_date` (la garantía se deriva de fechas). |
| A9 | `device.useful_life TIMESTAMP`. | "Vida útil" no es un instante; debería ser meses o fecha de fin de depreciación. |
| A10 | `supplier.nit INT`. | Un NIT se modela como texto con dígito de verificación; `INT` se desborda y pierde ceros. |
| A11 | Sin `ON DELETE`/`ON UPDATE` explícitos. | Borrados bloqueados o cascadas accidentales; el histórico necesita `RESTRICT` explícito. |
| A12 | Sin índices en columnas FK (SQL Server tampoco los crea automáticamente; solo indexa PK/UNIQUE). | Joins y reportes lentos. |
| A13 | Sin `created_at` / `updated_at` / auditoría. | No se puede saber cuándo ni quién cambió un activo (el README ya pedía triggers de log). |
| A14 | Sin `schema` ni separación (`public`), aunque `.env` insinúa `?schema=inventory`. | Colisiones y desorden. |
| A15 | `CREATE DATABASE` **sin `\c`**. | Si se ejecuta con `psql` conectado a otra base, las tablas se crean en la base equivocada. |
| A16 | Script no idempotente: sin `DROP ... IF EXISTS` ni transacción. | Re-ejecutar falla a medias y deja estados inconsistentes. |

#### Medios (tipos, nombres, catálogos)

| # | Hallazgo | Impacto |
|---|---|---|
| M1 | `TIMESTAMP` sin zona horaria en todos los eventos. | Ambigüedad en auditoría y programación. Usar `DATETIMEOFFSET` (o `DATETIME2`) para eventos y `DATE` para fechas de negocio. |
| M2 | `capacity_storage.storage VARCHAR(10)` y `capacity_speed.speed VARCHAR(10)`. | Unidades mezcladas (GB, MHz, Gbps, PCIe) y poco espacio; mejor valor numérico + unidad. |
| M3 | `description NOT NULL VARCHAR(500)` en **todos** los catálogos. | Obliga a inventar descripción para cada fila; debería ser opcional. |
| M4 | Nombres de constraints copiados: `brand_to_task`, `device_model_to_task`, `location_to_task`, `supplier_to_task` (son de `device`, no de `task`). | Difícil de mantener y de leer en errores. |
| M5 | `location` y `user` requieren comillas por ser palabras reservadas. | Fricción en cada consulta. Renombrar (`ubicacion`, `app_user`). |
| M6 | `device.date_creation` y `date_creation_2`; `desktop_name`, `is_domain`. | Nombres ambiguos y campos obligatorios que no aplican a todos los activos. |
| M7 | `detail_device` guarda `temperature`, `humidity`, `energy` como si fueran specs fijas. | Son mediciones de inspección; deben ir en la orden de mantenimiento, no en el activo. |
| M8 | `id_technician` y `id_manager_system` `NOT NULL`. | Un activo recién comprado no tiene técnico ni responsable. |
| M9 | Catálogos sin bandera `active`. | Borrar un catálogo rompe el histórico; hay que desactivar, no borrar. |
| M10 | `software` sin versión, licencia, fecha de instalación ni desinstalación. | El inventario de software queda como foto, no como histórico. |

#### Datos semilla (`InsertDataBase.sql` + CSV)

| # | Hallazgo | Impacto |
|---|---|---|
| D1 | `modelos_pc.csv` **no tiene cabecera**, pero el `\COPY` usa `HEADER true`. | Se pierde la primera fila (HP COMPAQ 6200 PRO). |
| D2 | `marcas_pc.csv`, `tipo_ram.csv`, `tipo_discos.csv`, `tipo_gpu.csv` tienen cabecera de 1 columna y filas de 2. | Funciona por accidente; cabeceras engañosas. |
| D3 | `software` referencia `id_type_software` con IDs fijos asumiendo el orden del `IDENTITY`. | Si se re-ejecuta el seed o cambia el orden, las categorías quedan mal asignadas. |
| D4 | Rutas `\COPY` absolutas a `C:/Users/sarmi/...`. | No son portables a otra máquina/servidor. |
| D5 | CSV con mojibake (`Gesti��n`, `aǭlisis`) y filas malformadas en `data_modificada`. | Pérdida de datos al migrar; hay que normalizar a UTF-8 y validar. |
| D6 | `empleados.csv` trae personas duplicadas (mismo documento con dos cargos). | Confirma que el empleado debe resolverse contra `PERSONA` + `CONTRATO` de RRHH, no copiarse plano. |
| D7 | No hay seed de `maintenance_status` ni de `type_task`. | El módulo de mantenimiento no puede operar sin cargar estados/tipos a mano. |

---

## 4. Qué debe conservarse del modelo actual

- Catálogos de marca, modelo, ubicación, proveedor, CPU, RAM, disco, GPU, capacidad, velocidad.
- Catálogo de software y tipos de software.
- Catálogo de tipos de mantenimiento (preventivo, predictivo, correctivo).
- Concepto de "placa" (`shield`) y "serial" como identificadores del activo.
- Separación entre activo, detalle de hardware y software instalado.
- La idea de `project` (proyecto) como dimensión del activo.

Todo lo anterior se conserva, pero **reorganizado y ampliado**.

---

## 5. Arquitectura propuesta: dos bases

```
┌─────────────────────────────┐        ┌──────────────────────────────────────┐
│  RRHH_Core (SQL Server)      │        │  Inventario_Core (SQL Server)        │
│  script_rh.sql  (sin tocar)  │        │  DataBase.sql (nuevo, T-SQL)         │
│                              │        │                                      │
│  PERSONA                     │  ETL   │  employee_ref  ◄── proyección        │
│  CONTRATO                    │ ─────► │  app_user                            │
│  CARGO / AREA / SEDE         │  sync  │  asset / asset_hardware              │
│  EMPRESA                     │        │  asset_software / asset_document     │
│                              │        │  assignment / assignment_item        │
│                              │        │  asset_event                         │
│                              │        │  maintenance_plan / order / task     │
│                              │        │  audit_log                           │
└─────────────────────────────┘        └──────────────────────────────────────┘
```

Idealmente ambas bases en la **misma instancia** de SQL Server: simplifica backups,
permisos y consultas de reporte con nombres de 3 partes. Aun así, la integración de
empleados se hace por proyección, no por FK cruzada.

### 5.1 Límites

- **RRHH** es la única fuente de verdad de personas, contratos, cargos, áreas y sedes.
- **Inventario** es la única fuente de verdad de activos, asignaciones y mantenimiento.
- Inventario **nunca** escribe en RRHH.
- Inventario **no** replica toda la nómina: solo una proyección mínima de empleados.

### 5.2 Estrategia de integración (sin FK entre bases)

SQL Server **no permite declarar una FK entre bases distintas**, ni siquiera en la misma
instancia. Opciones evaluadas:

| Opción | Ventaja | Desventaja | Recomendación |
|---|---|---|---|
| **A. Proyección local (`employee_ref`)** | FK real dentro de inventario, histórico estable, funciona aunque RRHH no esté disponible | Requiere job de sincronización | **Recomendada** |
| B. Consulta cruzada en línea (nombres de 3 partes / sinónimos / `OPENQUERY`) | Datos vivos, sin duplicar | Sin FK, acopla disponibilidad/rendimiento y permisos; no sirve para histórico | Solo reportes y validaciones puntuales |
| C. API/servicio de RRHH en línea | Una sola fuente | Dependencia de red, sin integridad, más lento | No para asignaciones |

**Diseño recomendado (A):**

1. Tabla `employee_ref` con `source_system`, `external_person_id`, documento, nombre completo,
   área, cargo, sede, empresa, contrato y `synced_at`.
2. Job programado (SQL Server Agent o el backend) que hace *upsert* desde RRHH y marca
   inactivos. No se modifican tablas de RRHH: solo se leen `PERSONA`, `CONTRATO`, `CARGO`,
   `AREA`, `SEDE` y `EMPRESA`.
3. En cada asignación se guarda además un **snapshot** (`employee_name_snapshot`,
   `document_snapshot`, `area_snapshot`, `position_snapshot`), para que un cambio posterior
   en RRHH no reescriba la historia.
4. Las consultas cruzadas de reporte se permiten como **solo lectura**; nunca se usan para
   la lógica transaccional de asignaciones.

### 5.3 Opinión: ¿conviene usar dos bases de datos?

**Sí, con límites claros.** Es la opción correcta en este caso, pero conviene entender el
costo.

**A favor:**

- **Dominio y propiedad distintos.** RRHH ya existe, tiene su ciclo de vida y probablemente
  otro responsable. Inventario es un dominio nuevo que evoluciona más rápido.
- **Seguridad y mínimo privilegio.** Los usuarios de inventario no necesitan ver datos
  sensibles de RRHH (nómina, salud, ARL, etc.). Separar bases facilita el control de acceso.
- **Backups y mantenimiento independientes.** Se puede restaurar inventario sin tocar RRHH
  y viceversa.
- **Aislamiento de fallos y despliegues.** Un cambio en el esquema de inventario no arriesga
  RRHH, y una ventana de mantenimiento de RRHH no bloquea el inventario.
- **Escalabilidad y orden.** Cada base crece y se indexa según su carga.

**En contra:**

- **No hay integridad referencial declarativa entre bases.** Hay que resolverla con la
  proyección + snapshot + validaciones.
- **Duplicación controlada de datos de empleado** y un job de sincronización que hay que
  monitorear.
- **Reportes transversales** requieren nombres de 3 partes, sinónimos o un modelo de
  reporte; hay que cuidar permisos.
- **Más operación:** dos connection strings, dos políticas de backup, dos versionados de
  esquema.

**Mi recomendación concreta:**

1. Dos bases en la **misma instancia** de SQL Server: `RRHH_Core` y `Inventario_Core`.
2. RRHH en **solo lectura** desde inventario; inventario nunca escribe en RRHH.
3. Proyección `employee_ref` + snapshot en asignaciones, aunque estén en la misma instancia.
   La razón no es solo técnica (no hay FK cruzada), sino de **histórico**: una asignación de
   2024 debe seguir mostrando el área y el cargo que tenía la persona en 2024.
4. No crear dependencias transaccionales hacia RRHH. Si RRHH se cae, el inventario debe
   poder consultar y operar con su proyección.
5. Si más adelante RRHH se reemplaza o migra, el inventario no se entera: solo cambia el
   proceso de sincronización.

**Alternativa a considerar:** una sola base con dos esquemas (`rrhh` e `inventario`). Da
parte del orden lógico, pero pierde el aislamiento de backups/permisos y mezcla ciclos de
vida. Dado que RRHH ya es una base separada y no se quiere tocar, dos bases es la decisión
más coherente.

> **Advertencia de stack:** el backend actual usa Prisma 8 con `@prisma/orm-postgres`.
> Si el inventario pasa a SQL Server, ese adaptador no sirve para la nueva base. Habría que
> usar el driver/ORM de SQL Server (`mssql`/`tedious`, TypeORM, Sequelize, EF, etc.) o
> mantener PostgreSQL para inventario. Es una decisión de arquitectura que conviene cerrar
> antes de escribir el DDL definitivo.

---

## 6. Modelo propuesto para `Inventario_Core`

> Tipos T-SQL: `INT IDENTITY(1,1)` para claves, `NVARCHAR(n)` para texto, `BIT` para
> booleanos, `DATE` para fechas de negocio, `DATETIME2`/`DATETIMEOFFSET` para eventos,
> `NVARCHAR(MAX)` + `CHECK (ISJSON(columna) = 1)` para JSON. Los índices únicos filtrados
> (`CREATE UNIQUE INDEX ... WHERE ...`) cubren las reglas de "solo uno activo".
>
> Nomenclatura: se propone **inglés** para mantener compatibilidad con `contract.prisma` y
> el código TypeScript actual (`Device`, `Maintenance`, `Task`). Si se prefiere español
> (`activo`, `asignacion`, `orden_mantenimiento`), es un cambio mecánico pero afecta el
> contrato y los módulos.

### 6.1 Proyección de RRHH

**`company_ref`**
`id`, `external_id`, `name`, `nit`, `active`, `synced_at`
`UNIQUE(external_id)`

**`org_unit_ref`** (áreas)
`id`, `external_id`, `company_ref_id`, `name`, `active`, `synced_at`
`UNIQUE(external_id)`

**`position_ref`** (cargos)
`id`, `external_id`, `org_unit_ref_id`, `name`, `active`, `synced_at`
`UNIQUE(external_id)`

**`site_ref`** (sedes)
`id`, `external_id`, `company_ref_id`, `name`, `address`, `city`, `active`, `synced_at`
`UNIQUE(external_id)`

**`employee_ref`**
`id`, `source_system`, `external_person_id`, `document_type`, `document_number`,
`first_name`, `second_name`, `first_surname`, `second_surname`, `full_name`,
`org_unit_ref_id`, `position_ref_id`, `site_ref_id`, `company_ref_id`,
`external_contract_id`, `contract_number`, `contract_status`, `hired_at`, `terminated_at`,
`is_active`, `synced_at`
`UNIQUE(source_system, external_person_id)`, `UNIQUE(document_number)`

**`app_user`** (autenticación/roles del sistema de inventario)
`id`, `employee_ref_id` (nullable), `username` único, `email`, `password_hash`,
`role` (`ADMIN`/`TECHNICIAN`/`VIEWER`), `is_active`, `created_at`, `updated_at`

> Si el sistema seguirá autenticando contra RRHH, `app_user` solo guarda el rol local;
> si no, aquí vive el login. Es una decisión pendiente.

### 6.2 Catálogos

| Tabla | Campos principales | Restricciones |
|---|---|---|
| `asset_type` | `id`, `name`, `category` (`COMPUTER`/`LAPTOP`/`SERVER`/`MONITOR`/`PRINTER`/`SCANNER`/`NETWORK`/`UPS`/`PHONE`/`TABLET`/`PERIPHERAL`/`OTHER`), `requires_hardware_detail`, `active` | `UNIQUE(name)` |
| `brand` | `id`, `name`, `active` | `UNIQUE(name)` |
| `device_model` | `id`, `brand_id`, `asset_type_id`, `name`, `active` | `UNIQUE(brand_id, name)` |
| `location` | `id`, `name`, `parent_id`, `site_ref_id`, `address`, `active` | jerarquía sede/edificio/piso/oficina |
| `supplier` | `id`, `business_name`, `nit`, `dv`, `contact`, `phone`, `email`, `active` | `UNIQUE(nit)` |
| `asset_status` | `id`, `name`, `is_operational`, `is_assignable`, `sort_order` | `UNIQUE(name)` |
| `software_type` | `id`, `name`, `active` | `UNIQUE(name)` |
| `software` | `id`, `software_type_id`, `name`, `version`, `active` | `UNIQUE(software_type_id, name, version)` |
| `maintenance_type` | `id`, `name`, `default_period_days`, `active` | `UNIQUE(name)` |
| `maintenance_status` | `id`, `name`, `is_final`, `sort_order` | `UNIQUE(name)` |
| `task_type` | `id`, `name`, `active` | `UNIQUE(name)` |
| `movement_type` | `id`, `name` | `UNIQUE(name)` |
| `project` | `id`, `name`, `description`, `active` | `UNIQUE(name)` |
| `document_type` | `id`, `name` | `UNIQUE(name)` |

### 6.3 Activos e histórico

**`asset`**
`id`, `internal_code` (placa), `serial`, `asset_type_id`, `brand_id`, `device_model_id`,
`location_id`, `status_id`, `project_id`, `supplier_id`,
`purchase_date`, `purchase_value`, `currency`, `warranty_start`, `warranty_end`,
`useful_life_months`, `hostname`, `in_domain`, `parent_asset_id`,
`notes`, `retired_at`, `retirement_reason`,
`created_at`, `updated_at`, `created_by`, `updated_by`

Restricciones:
- `UNIQUE(internal_code)`
- Índice único filtrado sobre `serial` (`WHERE serial IS NOT NULL AND retired_at IS NULL`):
  permite reutilizar seriales de equipos dados de baja sin romper el histórico.
- `CHECK (purchase_value IS NULL OR purchase_value >= 0)`.
- `parent_asset_id` para accesorios colgados de un equipo (monitor, docking, etc.).

**`asset_hardware`** (1:1 con `asset`, solo cuando `asset_type.requires_hardware_detail`)
`asset_id` PK/FK, `cpu`, `ram_gb`, `ram_type`, `ram_speed_mhz`,
`disk_type`, `disk_gb`, `disk_speed`, `gpu`, `gpu_memory_gb`, `os_name`, `os_version`
> Valores numéricos en lugar de catálogos VARCHAR para capacidad/velocidad. Los catálogos
> `cpu`, `ram`, `disk`, `gpu` se conservan como referencia opcional.

**`asset_component`** (opcional, para múltiples RAM/discos o componentes con historia)
`id`, `asset_id`, `component_type`, `brand`, `model`, `capacity_value`, `capacity_unit`,
`speed_value`, `speed_unit`, `serial`, `quantity`, `installed_at`, `removed_at`, `notes`

**`asset_software`**
`id`, `asset_id`, `software_id`, `version`, `license_key`, `license_expires_at`,
`installed_at`, `uninstalled_at`, `is_active`
Índice único filtrado: una fila activa por `(asset_id, software_id)`.

**`asset_document`**
`id`, `asset_id`, `document_type_id`, `file_name`, `file_path`, `mime_type`,
`size_bytes`, `hash`, `uploaded_by`, `created_at`

**`asset_event`** (timeline inmutable)
`id`, `asset_id`, `event_type`, `occurred_at`, `employee_ref_id`,
`from_location_id`, `to_location_id`, `assignment_id`, `maintenance_order_id`,
`notes`, `created_by`, `created_at`
> Se alimenta desde la aplicación y/o triggers. Es la base del "histórico" y de la
> pantalla de trazabilidad del activo.

### 6.4 Asignaciones y actas

**`assignment`** (cabecera = acta)
`id`, `code`, `employee_ref_id`, `employee_name_snapshot`, `document_snapshot`,
`area_snapshot`, `position_snapshot`,
`delivered_by_user_id`, `received_by_user_id`, `delivered_at`, `expected_return_at`,
`closed_at`, `status` (`ACTIVE`/`CLOSED`/`CANCELLED`), `acta_number`,
`acta_document_id`, `notes`, `created_at`, `updated_at`

**`assignment_item`**
`id`, `assignment_id`, `asset_id`, `delivered_at`, `returned_at`,
`return_condition`, `notes`

Restricciones:
- Un activo solo puede estar en **una asignación activa**:
  índice único filtrado sobre `asset_id` con `WHERE returned_at IS NULL`. La aplicación
  valida además que la cabecera esté `ACTIVE`.
- `CHECK (returned_at IS NULL OR returned_at >= delivered_at)`.

**`return`** (opcional, si se maneja acta de devolución separada)
`id`, `assignment_item_id`, `returned_at`, `received_by_user_id`, `condition`,
`notes`, `acta_document_id`

Reglas:
- Al cerrar la asignación, el activo pasa a `AVAILABLE` (o a `IN_MAINTENANCE` si aplica).
- No se puede asignar un activo `RETIRED`, `LOST` o con orden de mantenimiento abierta.
- Toda entrega/devolución genera un `asset_event`.

### 6.5 Mantenimiento (programación + ejecución)

**`maintenance_plan`** (plantilla de programación)
`id`, `name`, `maintenance_type_id`, `asset_type_id` (nullable), `device_model_id`
(nullable), `period_days`, `advance_days`, `estimated_hours`,
`checklist` (`NVARCHAR(MAX)` con `ISJSON`), `is_active`

**`plan_asset`** (plan aplicado a un activo)
`id`, `plan_id`, `asset_id`, `start_date`, `last_done_at`, `next_due_at`, `is_active`
`UNIQUE(plan_id, asset_id)`

**`maintenance_order`** (orden / desarrollo del mantenimiento)
`id`, `code`, `asset_id`, `plan_id` (nullable), `maintenance_type_id`, `status_id`,
`priority` (`LOW`/`MEDIUM`/`HIGH`/`CRITICAL`),
`scheduled_date`, `scheduled_start`, `scheduled_end`,
`started_at`, `finished_at`,
`technician_user_id`, `supplier_id`,
`reported_issue`, `diagnosis`, `solution`, `cost`, `currency`,
`notes`, `created_at`, `updated_at`, `created_by`, `closed_by`

Restricciones:
- `CHECK (finished_at IS NULL OR finished_at >= started_at)`.
- `CHECK (scheduled_end IS NULL OR scheduled_start IS NULL OR scheduled_end > scheduled_start)`.
- `scheduled_*` y `started_at`/`finished_at` son **nullable**: una orden programada no
  tiene por qué tener fecha de fin real.

**`maintenance_task`** (checklist / actividades)
`id`, `order_id`, `task_type_id`, `description`, `status`, `sequence`,
`started_at`, `finished_at`, `technician_user_id`, `notes`

**`maintenance_part`** (repuestos)
`id`, `order_id`, `description`, `part_number`, `quantity`, `unit_cost`, `supplier_id`, `notes`

**`maintenance_status_history`** (transiciones, inmutable)
`id`, `order_id`, `status_id`, `changed_at`, `changed_by`, `notes`

**`maintenance_document`** (evidencias, facturas)
`id`, `order_id`, `document_type_id`, `file_name`, `file_path`, `created_at`

Flujo de estados sugerido:

```
PROGRAMADO → ASIGNADO → EN_PROCESO → (EN_ESPERA_REPUESTO) → COMPLETADO
                                                   ↘ CANCELADO
```

Reglas:
- Al pasar a `EN_PROCESO`, el activo pasa a `IN_MAINTENANCE` y no puede asignarse.
- Al cerrar (`COMPLETADO`/`CANCELADO`), el activo vuelve a `AVAILABLE` (o `RETIRED` si aplica).
- `plan_asset.last_done_at` y `next_due_at` se actualizan al completar la orden.
- Un job diario genera órdenes para `next_due_at <= today + advance_days`.

### 6.6 Auditoría

**`audit_log`**
`id`, `table_name`, `record_pk`, `operation` (`INSERT`/`UPDATE`/`DELETE`),
`changed_at`, `changed_by`, `old_data` `NVARCHAR(MAX)` + `ISJSON`, `new_data` `NVARCHAR(MAX)` + `ISJSON`

Implementado con un trigger genérico en T-SQL y aplicado a `asset`,
`assignment`, `maintenance_order` y catálogos críticos.

### 6.7 Vistas de apoyo

- `v_asset_current_assignment`: activo + empleado actual + fecha de entrega.
- `v_asset_full`: activo + tipo + marca + modelo + estado + ubicación + proyecto.
- `v_maintenance_due`: plan + activo + `next_due_at` + días restantes.
- `v_maintenance_open`: órdenes no finales con técnico y activo.
- `v_asset_history`: unión de `asset_event`, asignaciones y mantenimientos.

---

## 7. Reglas de integridad clave

1. **Un activo, una asignación activa.** Índice parcial único sobre `assignment_item`.
2. **Un activo en mantenimiento no se asigna.** Validación en app + trigger/constraint.
3. **El histórico no se borra.** `asset`, `assignment`, `maintenance_order` nunca se
   eliminan: se cierran/retiran. Catálogos se desactivan (`active = false`).
4. **Snapshot del empleado** en la asignación para que RRHH no reescriba la historia.
5. **Fechas de negocio en `DATE`; eventos en `DATETIMEOFFSET` (o `DATETIME2` con zona acordada).**
6. **Catálogos con `UNIQUE` y `active`.**
7. **Todas las FK con índice** y `ON DELETE RESTRICT` (o `CASCADE` solo en hijos
   dependientes como `maintenance_task`).
8. **Auditoría obligatoria** en activos, asignaciones y órdenes.

---

## 8. Mapeo desde el modelo actual

| Actual | Nuevo |
|---|---|
| `device` | `asset` (+ `asset_hardware` para specs) |
| `detail_device` | `asset_hardware` / `asset_component` |
| `list_software` + `detail_list_software` | `asset_software` |
| `maintenance` | `maintenance_order` + `maintenance_status_history` |
| `task` | `maintenance_task` |
| `maintenance_status.id_initial_status/id_final_status` | `maintenance_status_history` + `status_id` actual |
| `user` | `employee_ref` + `app_user` |
| `area`, `rol` | `org_unit_ref`, `position_ref` (proyección de RRHH) |
| `location` | `location` (con jerarquía + `site_ref`) |
| `project` | `project` + `asset.project_id` |
| `supplier` | `supplier` (NIT como texto) |
| `cpu/ram/disk/gpu/capacity_*` | `asset_hardware` (+ catálogos opcionales) |
| `software/type_software` | `software/software_type` (con versión y `UNIQUE`) |

---

## 9. Impacto en la aplicación actual

- `src/modules/device/search_detail_device.ts` incluye `user` y `userUser` (responsable y
  técnico). Debe pasar a `app_user` / `employee_ref` o a un `v_asset_full`.
- `src/classes/device.ts` tipa `maintenances` y `tasks` contra `Models.public_*`; cambia
  a `maintenance_order` y `maintenance_task`.
- `src/modules/sheetlife/*` y `find_free_technicians.ts` dependen de `User`; deben usar
  `app_user` con rol `TECHNICIAN`.
- `src/prisma/contract.prisma` debe regenerarse contra el nuevo esquema
  (`prisma contract emit` + migración). `DataBase.sql` quedaría como DDL de referencia,
  pero la fuente de verdad del proyecto es el contrato Prisma 8.

---

## 10. Plan de implementación sugerido

1. **Acordar alcance y nomenclatura** (solo cómputo vs. todos los activos; inglés vs. español).
2. **Catálogos + activos + hardware + software** (fase 1).
3. **Asignaciones y actas** (fase 2).
4. **Mantenimiento: planes, órdenes, tareas, repuestos** (fase 3).
5. **Proyección/sincronización de RRHH** (`employee_ref`) + `app_user`.
6. **Vistas, auditoría y reportes**.
7. **Migración de CSV** (limpieza de encoding, deduplicación, cabeceras, 416 equipos).
8. **Actualización de `contract.prisma` y módulos TypeScript**.
9. **Validación**: conteos, activos sin asignar, órdenes abiertas, integridad referencial.

Riesgos principales:
- Cambio de motor en el backend: el contrato Prisma 8 actual usa `@prisma/orm-postgres`;
  SQL Server requiere otro driver/ORM o mantener PostgreSQL en inventario.
- Disponibilidad y permisos de RRHH para la sincronización.
- Datos legados sucios (encoding, filas malformadas, empleados duplicados).
- Ruptura del contrato Prisma y de los módulos actuales.
- Índices únicos filtrados que quizá no se expresen en `contract.prisma` y deban ir en SQL de
  migración.

---

## 11. Decisiones tomadas y pendientes

**Tomadas:**

1. Inventario en **SQL Server** (misma instancia preferible que `RRHH_Core`).
2. Alcance: **todos los tipos de activo** (cómputo, monitores, impresoras, red, periféricos, etc.).
3. Por ahora **solo análisis**; no se genera DDL ni se toca `contract.prisma`.

**Pendientes antes de escribir el DDL:**

1. ¿El backend se mantiene en Prisma 8/PostgreSQL o se migra a SQL Server (`mssql`/`tedious`,
   TypeORM, Sequelize, EF)? Esto define si el DDL es T-SQL puro o debe convivir con
   PostgreSQL.
2. ¿La referencia de empleados se resuelve con proyección local (recomendado) o con consultas
   cruzadas de solo lectura?
3. ¿El acta de asignación agrupa varios activos (recomendado) o es un activo por acta?
4. ¿Se mantiene autenticación local (`app_user`) o se delega a RRHH?
5. ¿Nomenclatura final: inglés (compatible con el contrato actual) o español?
