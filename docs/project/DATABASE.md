
# SendBox - Base de datos

## 1. Descripción general

SendBox utiliza una base de datos relacional PostgreSQL
para almacenar y gestionar la información del sistema.

La base de datos centraliza la información relacionada
con:

- Usuarios y perfiles.
- Roles y permisos.
- Autenticación y sesiones.
- Clientes y direcciones.
- Mensajeros.
- Domicilios.
- Asignaciones.
- Historial de estados.
- Evidencias de recogida y entrega.

La base de datos complementa las validaciones realizadas
por el backend mediante restricciones de integridad,
claves primarias, claves foráneas e índices.

Este documento se fundamenta en los archivos schema.sql
y seed.sql proporcionados el 2026-12-09.

## 2. Tecnologías utilizadas

- Motor de base de datos: PostgreSQL.
- Versión del esquema exportado: 18.4.
- Esquema: public.
- ORM: SQLAlchemy.
- Controlador de conexión: Psycopg.
- Lenguaje de consultas: SQL.
- Herramienta de exportación: pg_dump.

El acceso a PostgreSQL se realiza desde el backend.

Las aplicaciones frontend no deben conectarse
directamente a la base de datos.

## 3. Inventario de la base de datos

El esquema contiene:

- 15 tablas.
- 15 claves primarias.
- 18 claves foráneas.
- 3 tipos ENUM.
- 13 columnas IDENTITY.
- 6 índices definidos explícitamente.
- 3 roles iniciales.
- 19 permisos iniciales.
- 34 asociaciones iniciales entre roles y permisos.

Los índices generados automáticamente por las claves
primarias y restricciones UNIQUE no están incluidos
en el conteo de los 6 índices explícitos.

### Clasificación de tablas

| Módulo | Tabla |
|---|---|
| Usuarios | users |
| Usuarios | user_profiles |
| Autorización | roles |
| Autorización | permissions |
| Autorización | user_roles |
| Autorización | roles_permissions |
| Autenticación | auth_sessions |
| Autenticación | refresh_tokens |
| Clientes | clients |
| Clientes | addresses |
| Mensajeros | couriers |
| Domicilios | shipments |
| Domicilios | assignments |
| Domicilios | shipment_status_history |
| Domicilios | shipment_evidences |

## 4. Tipos enumerados (ENUM)

### user_role

Define los roles disponibles en el sistema.

Valores:

- ADMIN
- OPERADOR
- MENSAJERO

Utilizado por roles.name.

### shipment_status

Define los estados permitidos para un domicilio.

Valores:

- CREADO
- ASIGNADO
- RECOGIDO
- ENTREGADO
- CANCELADO

Utilizado por shipment_status_history.status.

El ENUM restringe los valores permitidos, pero no
controla por sí mismo las transiciones entre estados.

### evidence_type

Define los tipos de evidencias de un domicilio.

Valores:

- RECOGIDA
- ENTREGA

Utilizado por shipment_evidences.tipo.

## 5. Modelo entidad-relación

El siguiente diagrama representa las relaciones
definidas mediante claves foráneas en schema.sql.

```mermaid
erDiagram
    user_profiles o|--o| users : profile
    users ||--o{ user_roles : has
    roles ||--o{ user_roles : assigned
    roles ||--o{ roles_permissions : grants
    permissions ||--o{ roles_permissions : includes
    users ||--o| couriers : represents
    users ||--o{ auth_sessions : opens
    auth_sessions ||--o{ refresh_tokens : contains
    clients ||--o{ addresses : owns
    clients ||--o{ shipments : requests
    users ||--o{ shipments : creates
    shipments ||--o{ assignments : receives
    couriers ||--o{ assignments : performs
    users ||--o{ assignments : assigns
    shipments ||--o{ shipment_status_history : records
    users ||--o{ shipment_status_history : changes
    shipments ||--o{ shipment_evidences : contains
    users ||--o{ shipment_evidences : uploads
```

### Consideraciones

- Un usuario puede tener varios roles.
- Un rol puede tener varios permisos.
- Un permiso puede pertenecer a varios roles.
- Un usuario puede tener varias sesiones.
- Una sesión puede tener varios refresh tokens históricos.
- Un usuario puede estar asociado como máximo a un mensajero.
- Un cliente puede tener varias direcciones.
- Un cliente puede solicitar varios domicilios.
- Un domicilio puede tener varias asignaciones históricas.
- Un domicilio puede tener como máximo una asignación activa.
- Un domicilio puede tener varios registros de estado.
- Un domicilio puede tener como máximo una evidencia
  de cada tipo.

La relación entre users y user_profiles es opcional
en el esquema actual, debido a que user_profile_id
permite valores NULL.

## 6. Convenciones del diccionario de datos

- PK: clave primaria.
- FK: clave foránea.
- UQ: restricción de unicidad.
- NN: NOT NULL.
- NULL: permite valores nulos.
- IDENTITY: identificador generado por PostgreSQL.
- TIMESTAMPTZ: timestamp with time zone.

Las tablas que contienen una columna id utilizan:

- Tipo BIGINT.
- GENERATED ALWAYS AS IDENTITY.
- Secuencia iniciada en 1.
- Incremento de 1.

Las tablas user_roles y roles_permissions utilizan
claves primarias compuestas y no poseen columna id.

## 7. Diccionario de datos

### 7.1. user_profiles

Almacena la información personal de los usuarios.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| nombre | VARCHAR(150) | NN |
| numero_documento | VARCHAR(20) | NN, UQ |
| telefono | VARCHAR(20) | NULL |
| correo | VARCHAR(255) | NN |
| created_at | TIMESTAMPTZ | NN, now() |
| updated_at | TIMESTAMPTZ | NN, now() |
| email_verified | BOOLEAN | NN, false |

Restricciones adicionales:

- El número de documento debe ser único.
- El correo electrónico no puede estar vacío.
- El correo electrónico debe ser único después de
  eliminar espacios exteriores y convertirlo a minúsculas.

Restricciones e índices relevantes:

- user_profiles_numero_documento_key.
- chk_user_profiles_correo.
- uq_user_profiles_correo.

El campo email_verified permite registrar si el
correo electrónico ha sido verificado.

La existencia del campo no confirma que el proceso
de verificación de correo esté implementado.

### 7.2. users

Almacena la información de autenticación y control
de acceso de los usuarios.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| user_profile_id | BIGINT | FK, UQ, NULL |
| username | VARCHAR(50) | NN, UQ |
| password_hash | TEXT | NN |
| active | BOOLEAN | NN, true |
| must_change_password | BOOLEAN | NN, true |
| created_at | TIMESTAMPTZ | NN, now() |
| updated_at | TIMESTAMPTZ | NN, now() |
| token_version | INTEGER | NN, 0 |

Relaciones:

- user_profile_id -> user_profiles.id.

Consideraciones:

- username es independiente de numero_documento.
- password_hash almacena el hash de la contraseña.
- active representa el estado de acceso del usuario.
- must_change_password indica si debe cambiar su
  contraseña inicial.
- token_version permite implementar la invalidación
  de tokens emitidos anteriormente.
- token_version debe ser mayor o igual a cero.

El esquema no obliga a que todos los usuarios
tengan un perfil asociado.

### 7.3. roles

Almacena los roles disponibles.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| name | user_role | NN, UQ |

El nombre de cada rol debe ser único y pertenecer
al ENUM user_role.

### 7.4. permissions

Almacena el catálogo de permisos del sistema.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| code | VARCHAR(100) | NN, UQ |
| description | TEXT | NN |

Cada permiso posee un código único que puede
utilizarse para identificar operaciones autorizadas.

### 7.5. user_roles

Tabla intermedia que relaciona usuarios y roles.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| user_id | BIGINT | PK, FK, NN |
| role_id | BIGINT | PK, FK, NN |

Clave primaria compuesta:

- user_id
- role_id

Relaciones:

- user_id -> users.id.
- role_id -> roles.id.

La clave primaria compuesta impide asignar el mismo
rol dos veces a un mismo usuario.

El esquema permite que un usuario tenga varios roles.

### 7.6. roles_permissions

Tabla intermedia que relaciona roles y permisos.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| role_id | BIGINT | PK, FK, NN |
| permission_id | BIGINT | PK, FK, NN |

Clave primaria compuesta:

- role_id
- permission_id

Relaciones:

- role_id -> roles.id.
- permission_id -> permissions.id.

La clave primaria compuesta impide duplicar una
asociación entre un rol y un permiso.

### 7.7. clients

Almacena la información de los clientes que
solicitan servicios de mensajería.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| nombre | VARCHAR(150) | NULL |
| razon_social | VARCHAR(200) | NULL |
| telefono | VARCHAR(20) | NULL |
| correo | VARCHAR(255) | NULL |
| created_at | TIMESTAMPTZ | NN, now() |
| updated_at | TIMESTAMPTZ | NN, now() |

Restricción:

- chk_clients_nombre_razon_social.

El cliente debe tener al menos un nombre o una
razón social con contenido válido.

Ambos campos pueden tener información.

No se permite que ambos estén simultáneamente
vacíos o sean NULL.

### 7.8. addresses

Almacena las direcciones asociadas a los clientes.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| client_id | BIGINT | FK, NN |
| nombre | VARCHAR(100) | NULL |
| direccion | TEXT | NN |
| created_at | TIMESTAMPTZ | NN, now() |
| updated_at | TIMESTAMPTZ | NN, now() |

Relaciones:

- client_id -> clients.id.

Restricción:

- chk_addresses_direccion.

La dirección no puede estar vacía ni contener
únicamente espacios.

El campo nombre permite identificar o etiquetar
una dirección.

### 7.9. couriers

Almacena la información operativa de los mensajeros.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| user_id | BIGINT | FK, UQ, NN |
| active | BOOLEAN | NN, true |
| created_at | TIMESTAMPTZ | NN, now() |
| updated_at | TIMESTAMPTZ | NN, now() |

Relaciones:

- user_id -> users.id.

El campo user_id es único.

Un usuario no puede tener dos registros de
mensajero asociados.

El campo couriers.active es independiente de
users.active.

Según el diseño funcional:

- users.active controla el acceso del usuario.
- couriers.active controla su habilitación operativa.

La disponibilidad del mensajero no se almacena
como una columna independiente.

El cálculo de disponibilidad debe realizarse
mediante las reglas de negocio correspondientes.

El esquema no obliga a que un usuario asociado
a couriers tenga el rol MENSAJERO.

### 7.10. shipments

Almacena la información principal de los domicilios.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| client_id | BIGINT | FK, NN |
| origen_nombre | VARCHAR(150) | NN |
| origen_direccion | TEXT | NN |
| origen_telefono | VARCHAR(20) | NULL |
| destino_nombre | VARCHAR(150) | NN |
| destino_direccion | TEXT | NN |
| destino_telefono | VARCHAR(20) | NULL |
| created_by | BIGINT | FK, NN |
| created_at | TIMESTAMPTZ | NN, now() |
| updated_at | TIMESTAMPTZ | NN, now() |

Relaciones:

- client_id -> clients.id.
- created_by -> users.id.

Restricciones:

- chk_shipments_origen_nombre.
- chk_shipments_origen_direccion.
- chk_shipments_destino_nombre.
- chk_shipments_destino_direccion.

Los nombres y direcciones de origen y destino
no pueden estar vacíos.

Los teléfonos son opcionales y se almacenan
como cadenas de caracteres.

El cliente que solicita el domicilio puede ser
diferente de la persona que entrega o recibe
el envío.

La tabla conserva los datos de origen y destino
directamente en el domicilio.

No existe una clave foránea entre shipments
y addresses.

Esto permite conservar la información histórica
del domicilio independientemente de cambios
posteriores en las direcciones del cliente.

La tabla shipments no contiene:

- Estado actual.
- Identificador directo del mensajero asignado.
- Evidencias fotográficas.

Esta información se gestiona mediante las tablas
relacionadas.

### 7.11. assignments

Almacena el historial de asignaciones de domicilios
a mensajeros.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| shipment_id | BIGINT | FK, NN |
| courier_id | BIGINT | FK, NN |
| assigned_by | BIGINT | FK, NN |
| assigned_at | TIMESTAMPTZ | NN, now() |
| unassigned_at | TIMESTAMPTZ | NULL |

Relaciones:

- shipment_id -> shipments.id.
- courier_id -> couriers.id.
- assigned_by -> users.id.

Una asignación se considera activa, desde la
perspectiva del índice de la base de datos,
cuando unassigned_at es NULL.

Restricciones:

- chk_assignments_dates.
- uq_assignments_active_shipment.

Si unassigned_at contiene un valor, debe ser
mayor o igual a assigned_at.

El índice único parcial impide que un domicilio
tenga más de una asignación activa.

El esquema permite conservar asignaciones
anteriores de un mismo domicilio.

La tabla no establece un límite de asignaciones
activas por mensajero.

El límite operativo debe controlarse mediante
la lógica de negocio y las transacciones.

### 7.12. shipment_status_history

Almacena el historial de estados de los domicilios.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| shipment_id | BIGINT | FK, NN |
| status | shipment_status | NN |
| changed_by | BIGINT | FK, NN |
| created_at | TIMESTAMPTZ | NN, now() |

Relaciones:

- shipment_id -> shipments.id.
- changed_by -> users.id.

Cada registro representa un estado asociado
a un domicilio.

El estado actual debe obtenerse a partir
del historial.

La consulta debe utilizar un criterio de
ordenamiento determinista.

El criterio exacto utilizado actualmente
debe verificarse en el backend.

El esquema no impide:

- Repetir estados.
- Registrar transiciones incorrectas.
- Registrar estados posteriores a una cancelación.
- Crear un domicilio sin historial inicial.

Estas restricciones deben garantizarse mediante
la lógica de negocio.

### 7.13. shipment_evidences

Almacena las referencias de las evidencias
asociadas a los domicilios.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| shipment_id | BIGINT | FK, NN |
| tipo | evidence_type | NN |
| file_path | TEXT | NN |
| uploaded_by | BIGINT | FK, NN |
| created_at | TIMESTAMPTZ | NN, now() |

Relaciones:

- shipment_id -> shipments.id.
- uploaded_by -> users.id.

Restricciones:

- chk_evidences_file_path.
- uq_evidences_shipment_tipo.

La ruta del archivo no puede estar vacía.

La combinación shipment_id y tipo debe ser única.

Por lo tanto, cada domicilio puede tener como
máximo:

- Una evidencia de RECOGIDA.
- Una evidencia de ENTREGA.

La tabla almacena la referencia al archivo,
no el contenido binario de la fotografía.

El esquema no garantiza que el archivo exista
ni que corresponda realmente a una fotografía.

Tampoco obliga a que un domicilio tenga ambas
evidencias antes de finalizar.

Estas validaciones corresponden al backend.

### 7.14. auth_sessions

Almacena las sesiones de autenticación de
los usuarios.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| user_id | BIGINT | FK, NN |
| token_version | INTEGER | NN |
| created_at | TIMESTAMPTZ | NN, now() |
| expires_at | TIMESTAMPTZ | NN |
| revoked_at | TIMESTAMPTZ | NULL |

Relaciones:

- user_id -> users.id.

Restricciones:

- chk_auth_sessions_expiration.
- chk_auth_sessions_revocation.
- chk_auth_sessions_token_version.

Reglas garantizadas por el esquema:

- expires_at debe ser posterior a created_at.
- revoked_at puede ser NULL.
- Si revoked_at tiene valor, debe ser mayor
  o igual a created_at.
- token_version debe ser mayor o igual a cero.

Una sesión puede considerarse vigente cuando
no está revocada y no ha expirado.

Sin embargo, la validez completa de una sesión
también depende de las reglas de autenticación
implementadas en el backend.

El esquema permite múltiples sesiones por usuario.

No contiene columnas específicas para:

- Identificador de dispositivo.
- Dirección IP.
- User agent.
- Nombre del dispositivo.
- Fecha de última actividad.

No se deben asumir estas funcionalidades como
implementadas.

### 7.15. refresh_tokens

Almacena los hashes de los refresh tokens
asociados a las sesiones de autenticación.

| Columna | Tipo | Restricciones / Default |
|---|---|---|
| id | BIGINT | PK, IDENTITY |
| session_id | BIGINT | FK, NN |
| token_hash | VARCHAR(64) | NN, UQ |
| created_at | TIMESTAMPTZ | NN, now() |
| used_at | TIMESTAMPTZ | NULL |

Relaciones:

- session_id -> auth_sessions.id.

Restricciones:

- chk_refresh_tokens_hash.
- chk_refresh_tokens_used_at.
- uq_refresh_tokens_hash.
- uq_refresh_tokens_unused_session.

El campo token_hash debe contener exactamente
64 caracteres hexadecimales en minúsculas.

Expresión regular:

^[0-9a-f]{64}$

Este formato es compatible con un hash SHA-256
representado en hexadecimal.

El esquema valida el formato, pero no puede
comprobar por sí mismo el algoritmo utilizado.

El campo used_at registra cuándo se utilizó
un refresh token.

Si used_at contiene un valor, debe ser mayor
o igual a created_at.

El índice único parcial permite como máximo
un refresh token sin utilizar por sesión.

La tabla no contiene:

- El refresh token original en texto plano.
- Una fecha de expiración individual.
- Una fecha de revocación individual.

La expiración y revocación de la sesión se
representan mediante auth_sessions.

## 8. Claves primarias

Todas las tablas tienen una clave primaria.

### Claves primarias simples

- addresses.id
- assignments.id
- auth_sessions.id
- clients.id
- couriers.id
- permissions.id
- refresh_tokens.id
- roles.id
- shipment_evidences.id
- shipment_status_history.id
- shipments.id
- user_profiles.id
- users.id

### Claves primarias compuestas

- user_roles(user_id, role_id)
- roles_permissions(role_id, permission_id)

## 9. Claves foráneas

| Tabla origen | Columna | Tabla destino |
|---|---|---|
| addresses | client_id | clients.id |
| assignments | assigned_by | users.id |
| assignments | courier_id | couriers.id |
| assignments | shipment_id | shipments.id |
| auth_sessions | user_id | users.id |
| couriers | user_id | users.id |
| shipment_evidences | shipment_id | shipments.id |
| shipment_evidences | uploaded_by | users.id |
| refresh_tokens | session_id | auth_sessions.id |
| shipments | client_id | clients.id |
| shipments | created_by | users.id |
| shipment_status_history | shipment_id | shipments.id |
| shipment_status_history | changed_by | users.id |
| users | user_profile_id | user_profiles.id |
| roles_permissions | permission_id | permissions.id |
| roles_permissions | role_id | roles.id |
| user_roles | role_id | roles.id |
| user_roles | user_id | users.id |

Las claves foráneas garantizan la integridad
referencial de las entidades relacionadas.

El esquema proporcionado no define acciones
ON DELETE CASCADE ni ON UPDATE CASCADE.

Por lo tanto, se aplica el comportamiento
predeterminado NO ACTION de PostgreSQL.

Las eliminaciones físicas de registros deben
considerar las dependencias existentes.

## 10. Restricciones de integridad

### 10.1. Restricciones UNIQUE

Además de las claves primarias, existen las
siguientes restricciones UNIQUE:

| Tabla | Columnas |
|---|---|
| couriers | user_id |
| permissions | code |
| roles | name |
| shipment_evidences | shipment_id, tipo |
| refresh_tokens | token_hash |
| user_profiles | numero_documento |
| users | user_profile_id |
| users | username |

También existen tres índices únicos explícitos,
documentados en la sección de índices.

### 10.2. Restricciones CHECK

| Tabla | Restricción |
|---|---|
| addresses | chk_addresses_direccion |
| assignments | chk_assignments_dates |
| auth_sessions | chk_auth_sessions_expiration |
| auth_sessions | chk_auth_sessions_revocation |
| auth_sessions | chk_auth_sessions_token_version |
| clients | chk_clients_nombre_razon_social |
| refresh_tokens | chk_refresh_tokens_hash |
| refresh_tokens | chk_refresh_tokens_used_at |
| shipment_evidences | chk_evidences_file_path |
| shipments | chk_shipments_destino_direccion |
| shipments | chk_shipments_destino_nombre |
| shipments | chk_shipments_origen_direccion |
| shipments | chk_shipments_origen_nombre |
| user_profiles | chk_user_profiles_correo |
| users | chk_users_token_version |

Estas restricciones permiten garantizar reglas
básicas de integridad directamente en PostgreSQL.

## 11. Índices

El esquema contiene seis índices explícitos.

Todos utilizan B-tree.

### 11.1. idx_auth_sessions_expires_at

Tabla: auth_sessions.

Columna: expires_at.

Facilita las consultas relacionadas con las
fechas de expiración de las sesiones.

### 11.2. idx_auth_sessions_user_id

Tabla: auth_sessions.

Columna: user_id.

Facilita la consulta de sesiones asociadas
a un usuario.

### 11.3. idx_refresh_tokens_session_id

Tabla: refresh_tokens.

Columna: session_id.

Facilita la consulta de refresh tokens
asociados a una sesión.

### 11.4. uq_assignments_active_shipment

Tabla: assignments.

Columna: shipment_id.

Condición:

WHERE unassigned_at IS NULL

Tipo: índice único parcial.

Impide que un domicilio tenga simultáneamente
más de una asignación activa.

### 11.5. uq_refresh_tokens_unused_session

Tabla: refresh_tokens.

Columna: session_id.

Condición:

WHERE used_at IS NULL

Tipo: índice único parcial.

Impide que una sesión tenga simultáneamente
más de un refresh token sin utilizar.

### 11.6. uq_user_profiles_correo

Tabla: user_profiles.

Expresión:

lower(trim(correo))

Tipo: índice único sobre una expresión.

Impide duplicar correos electrónicos que solo
difieran en mayúsculas, minúsculas o espacios
exteriores.

### Consideraciones adicionales

PostgreSQL genera automáticamente índices para
las claves primarias y restricciones UNIQUE.

Las claves foráneas no generan automáticamente
índices sobre sus columnas de origen.

La necesidad de índices adicionales debe
evaluarse según las consultas reales y el
rendimiento del sistema.

No se deben agregar índices indiscriminadamente.

## 12. Funciones, triggers y automatizaciones

El archivo schema.sql proporcionado no contiene
definiciones de:

- Funciones personalizadas.
- Procedimientos almacenados.
- Triggers.
- Vistas.
- Vistas materializadas.

Las columnas created_at y updated_at utilizan
now() como valor predeterminado.

Esto permite asignar una fecha inicial al
insertar un registro.

Sin embargo, DEFAULT now() no actualiza
automáticamente updated_at cuando se ejecuta
una modificación.

La actualización de updated_at debe gestionarse
mediante el backend o un mecanismo adicional
que deberá verificarse.

Las transiciones de estado, la creación de
registros relacionados y las reglas operativas
no están automatizadas mediante triggers
en el esquema proporcionado.

## 13. Datos iniciales (seed.sql)

El archivo seed.sql contiene los datos iniciales
necesarios para establecer el catálogo de roles
y permisos.

No contiene usuarios, contraseñas, clientes,
mensajeros, domicilios ni sesiones reales.

### 13.1. Roles iniciales

| ID | Nombre |
|---|---|
| 1 | ADMIN |
| 2 | OPERADOR |
| 3 | MENSAJERO |

### 13.2. Permisos iniciales

| ID | Código | Descripción |
|---|---|---|
| 1 | USERS_VIEW | Consultar usuarios |
| 2 | USERS_CREATE | Crear usuarios |
| 3 | USERS_UPDATE | Modificar usuarios |
| 4 | USERS_TOGGLE | Activar o desactivar usuarios |
| 5 | CLIENTS_VIEW | Consultar clientes |
| 6 | CLIENTS_CREATE | Registrar clientes |
| 7 | CLIENTS_UPDATE | Modificar clientes |
| 8 | COURIERS_VIEW | Consultar mensajeros |
| 9 | COURIERS_UPDATE | Modificar información de mensajeros |
| 10 | COURIERS_TOGGLE | Activar o desactivar mensajeros |
| 11 | SHIPMENTS_VIEW | Consultar domicilios |
| 12 | SHIPMENTS_CREATE | Crear domicilios |
| 13 | SHIPMENTS_ASSIGN | Asignar mensajeros a domicilios |
| 14 | SHIPMENTS_CANCEL | Cancelar domicilios |
| 15 | SHIPMENTS_AVAILABLE | Consultar domicilios disponibles |
| 16 | SHIPMENTS_TAKE | Tomar un domicilio disponible |
| 17 | SHIPMENTS_ASSIGNED | Consultar domicilios asignados |
| 18 | SHIPMENTS_PICKUP | Registrar recogida de un domicilio |
| 19 | SHIPMENTS_DELIVER | Registrar entrega de un domicilio |

### 13.3. Matriz de roles y permisos

| Permiso | ADMIN | OPERADOR | MENSAJERO |
|---|---|---|---|
| USERS_VIEW | Sí | No | No |
| USERS_CREATE | Sí | No | No |
| USERS_UPDATE | Sí | No | No |
| USERS_TOGGLE | Sí | No | No |
| CLIENTS_VIEW | Sí | Sí | No |
| CLIENTS_CREATE | Sí | Sí | No |
| CLIENTS_UPDATE | Sí | Sí | No |
| COURIERS_VIEW | Sí | Sí | No |
| COURIERS_UPDATE | Sí | Sí | No |
| COURIERS_TOGGLE | Sí | Sí | No |
| SHIPMENTS_VIEW | Sí | Sí | No |
| SHIPMENTS_CREATE | Sí | Sí | No |
| SHIPMENTS_ASSIGN | Sí | Sí | No |
| SHIPMENTS_CANCEL | Sí | Sí | No |
| SHIPMENTS_AVAILABLE | Sí | No | Sí |
| SHIPMENTS_TAKE | Sí | No | Sí |
| SHIPMENTS_ASSIGNED | Sí | No | Sí |
| SHIPMENTS_PICKUP | Sí | No | Sí |
| SHIPMENTS_DELIVER | Sí | No | Sí |
| Total | 19 | 10 | 5 |

El seed establece 34 asociaciones entre roles
y permisos.

ADMIN posee todos los permisos.

OPERADOR posee los permisos comprendidos
entre los identificadores 5 y 14.

MENSAJERO posee los permisos comprendidos
entre los identificadores 15 y 19.

### 13.4. Secuencias

El seed establece las secuencias de las tablas:

- permissions_id_seq: 19.
- roles_id_seq: 3.

En ambos casos se utiliza setval con el
tercer argumento establecido en true.

Los siguientes identificadores generados
normalmente serán:

- permissions: 20.
- roles: 4.

### 13.5. Consideraciones de ejecución

El archivo seed.sql utiliza:

OVERRIDING SYSTEM VALUE

Esto permite insertar identificadores explícitos
en columnas GENERATED ALWAYS AS IDENTITY.

El seed no es idempotente.

Ejecutarlo repetidamente sobre una base de datos
que ya contiene los mismos registros puede
producir errores de claves primarias o unicidad.

Debe ejecutarse sobre una base de datos
preparada para recibir los datos iniciales.

Los archivos fueron generados mediante pg_dump
18.4 y contienen metacomandos de psql, como
restrict y unrestrict.

Se debe utilizar una herramienta compatible
con el formato de exportación.

## 14. Modelo de autenticación y sesiones

La estructura relacional de autenticación es:

users
    auth_sessions
        refresh_tokens

### users

Controla:

- Estado del usuario.
- Hash de contraseña.
- Cambio obligatorio de contraseña.
- Versión global de tokens.

### auth_sessions

Controla:

- Identidad de la sesión.
- Usuario asociado.
- Versión de tokens de la sesión.
- Fecha de creación.
- Fecha de expiración.
- Fecha de revocación.

### refresh_tokens

Controla:

- Sesión asociada.
- Hash del refresh token.
- Fecha de creación.
- Fecha de utilización.

### Rotación de refresh tokens

El esquema permite implementar la rotación
de refresh tokens.

Flujo conceptual previsto:

1. El backend recibe un refresh token.
2. Calcula su hash.
3. Consulta el registro correspondiente.
4. Verifica que no haya sido utilizado.
5. Verifica la validez de la sesión.
6. Marca el refresh token como utilizado.
7. Genera un nuevo refresh token.
8. Almacena el hash del nuevo token.
9. Emite la respuesta de autenticación.

La modificación del token anterior y la creación
del nuevo deben realizarse de forma atómica.

El índice uq_refresh_tokens_unused_session
complementa el control de concurrencia.

El esquema no implementa por sí mismo:

- Generación de JWT.
- Generación de refresh tokens.
- Rotación de refresh tokens.
- Detección de reutilización.
- Revocación automática de sesiones.
- Comparación de token_version.
- Validación del cambio obligatorio de contraseña.

Estas operaciones corresponden al backend.

Las duraciones de access tokens y sesiones
se definen en la arquitectura y configuración
del backend, no en este esquema SQL.

La implementación completa debe verificarse
mediante el código fuente y las pruebas.

## 15. Reglas de negocio y responsabilidades

### 15.1. Reglas garantizadas por PostgreSQL

- Un número de documento no puede duplicarse.
- Un username no puede duplicarse.
- Un correo de usuario normalizado no puede duplicarse.
- Un usuario puede tener como máximo un registro
  de mensajero.
- Un cliente debe tener nombre o razón social.
- Una dirección no puede estar vacía.
- Los nombres y direcciones de origen y destino
  de un domicilio no pueden estar vacíos.
- Un domicilio puede tener como máximo una
  asignación activa.
- Un domicilio puede tener como máximo una
  evidencia de cada tipo.
- Las fechas de finalización de asignaciones
  deben ser coherentes.
- Las fechas de expiración y revocación de
  sesiones deben ser coherentes.
- Las versiones de tokens no pueden ser negativas.
- Los hashes de refresh tokens deben ser únicos.
- Los hashes de refresh tokens deben cumplir
  el formato hexadecimal establecido.
- Una sesión puede tener como máximo un
  refresh token sin utilizar.
- Las relaciones deben respetar la integridad
  referencial.

### 15.2. Reglas que requieren validación del backend

Las siguientes reglas corresponden al diseño
funcional del proyecto y no están garantizadas
directamente por el esquema SQL:

- Impedir el acceso de usuarios inactivos.
- Restringir operaciones cuando el usuario
  deba cambiar su contraseña inicial.
- Validar roles y permisos.
- Verificar el rol de los mensajeros.
- Impedir asignaciones a mensajeros desactivados.
- Limitar los domicilios activos por mensajero.
- Calcular la disponibilidad de los mensajeros.
- Controlar las transiciones entre estados.
- Impedir operaciones sobre domicilios cancelados.
- Registrar el estado inicial de cada domicilio.
- Mantener la coherencia entre estados y asignaciones.
- Exigir evidencias para las operaciones correspondientes.
- Verificar la existencia y validez de los archivos.
- Gestionar la expiración de las sesiones.
- Gestionar la revocación de tokens y sesiones.
- Gestionar la rotación de refresh tokens.
- Actualizar los campos updated_at.
- Controlar operaciones concurrentes.

La implementación de estas reglas debe comprobarse
en los servicios, dependencias, endpoints y pruebas.

## 16. Gestión de entornos

SendBox debe mantener una separación entre:

- Base de datos de desarrollo.
- Base de datos de pruebas.
- Base de datos de producción, cuando corresponda.

### Base de datos de desarrollo

Utilizada para implementar funcionalidades,
realizar consultas y verificar manualmente
el comportamiento del sistema.

### Base de datos de pruebas

Utilizada exclusivamente para pruebas
automatizadas y operaciones controladas.

Debe mantener una estructura compatible con
la base de datos de desarrollo.

Debe contener los roles y permisos necesarios
para ejecutar las pruebas.

Las pruebas no deben utilizar la base de
datos habitual de desarrollo.

### Base de datos de producción

Se contempla para el despliegue final.

Debe contar con configuraciones y credenciales
independientes.

No se deben utilizar datos reales de producción
para pruebas sin medidas de protección apropiadas.

### Inicialización de una base de datos

Orden conceptual:

1. Crear la base de datos correspondiente.
2. Aplicar schema.sql.
3. Aplicar seed.sql.
4. Verificar tablas y restricciones.
5. Verificar roles y permisos.
6. Configurar la conexión del backend.
7. Ejecutar las pruebas correspondientes.

Los comandos exactos, nombres de bases de datos
y configuraciones deben documentarse en TESTING.md
o en la documentación de despliegue.

## 17. Consideraciones de seguridad

- Las contraseñas no deben almacenarse en texto plano.
- Los refresh tokens originales no deben almacenarse
  en la base de datos.
- Las credenciales de PostgreSQL deben mantenerse
  fuera del código fuente.
- Los secretos deben configurarse mediante variables
  de entorno.
- Los archivos .env reales no deben subirse a GitHub.
- Las aplicaciones frontend no deben acceder
  directamente a PostgreSQL.
- Los hashes de contraseñas y tokens no deben
  exponerse mediante respuestas de la API.
- Las evidencias deben contar con controles
  de acceso desde el backend.
- Las operaciones relacionadas deben utilizar
  transacciones cuando sea necesario.
- Las exportaciones que contengan información real
  deben protegerse adecuadamente.

El esquema SQL no sustituye los mecanismos
de seguridad del backend.

## 18. Aspectos pendientes de verificar

Los siguientes aspectos requieren revisión del
código fuente o confirmación de las decisiones
funcionales.


### 18.1. Permisos del operador

Decisión confirmada el 2026-12-09.

El operador no puede crear usuarios del sistema.

La creación de usuarios es una responsabilidad
exclusiva del administrador.

El archivo seed.sql es consistente con esta decisión.

Cualquier documento anterior que indique que el
operador puede crear usuarios debe considerarse
desactualizado respecto a esta regla de negocio.

Debe verificarse que el backend aplique correctamente
esta restricción.

No se contempla modificar esta regla, salvo que
exista un requerimiento futuro que lo justifique.


### 18.2. Permisos del administrador

ADMIN posee los 19 permisos, incluyendo
los permisos operativos de MENSAJERO.

Debe verificarse si el backend permite estas
operaciones directamente al administrador
o si exige condiciones adicionales.


### 18.3. Cantidad de roles por usuario

Decisión confirmada el 2026-12-09.

Cada usuario debe tener un único rol:

- ADMIN.
- OPERADOR.
- MENSAJERO.

La estructura actual de user_roles permite
técnicamente múltiples roles por usuario.

Sin embargo, esta capacidad no corresponde a
la regla de negocio vigente.

Pendientes:

- Verificar la validación de esta regla en el backend.
- Evaluar una restricción UNIQUE sobre user_id.
- Garantizar que cada usuario tenga exactamente
  un rol mediante los mecanismos correspondientes.
- Validar la restricción mediante pruebas.

No modificar la estructura hasta revisar
la implementación existente.


### 18.4. Perfil de usuario opcional

users.user_profile_id permite NULL.

Debe verificarse si esta característica es
intencional y cómo afecta la autenticación
mediante número de documento.


### 18.5. Actualización de fechas

Estado: pendiente de revisión e implementación,
si corresponde.

El comportamiento esperado es que updated_at
se actualice automáticamente cuando se modifica
un registro.

El esquema actual utiliza DEFAULT now(), pero
no contiene triggers para actualizar este campo.

Pendientes:

- Revisar los modelos ORM de SQLAlchemy.
- Verificar si existe una configuración onupdate.
- Evaluar la implementación de triggers en PostgreSQL.
- Definir un mecanismo consistente de actualización.
- Implementar el mecanismo si todavía no existe.
- Validar su funcionamiento mediante pruebas.

La solución técnica definitiva todavía no ha
sido seleccionada.


### 18.6. Estado actual de los domicilios

Debe verificarse el criterio utilizado para
obtener el estado más reciente de un domicilio.

También debe verificarse la coherencia entre
el historial de estados y las asignaciones.

### 18.7. Concurrencia de asignaciones

El esquema garantiza una asignación activa
por domicilio.

No garantiza el límite de domicilios activos
por mensajero.

Debe verificarse el mecanismo transaccional
que evita superar dicho límite cuando se
realizan solicitudes concurrentes.


### 18.8. Autenticación y sesiones

Estado: en desarrollo.

El esquema PostgreSQL contiene las tablas
auth_sessions y refresh_tokens.

Los modelos ORM correspondientes han sido
incorporados al backend.

El desarrollo del flujo completo de refresh
tokens todavía no ha finalizado, según lo
confirmado el 2026-12-09.

Pendientes:

- Revisar el estado actual de la implementación.
- Completar los componentes faltantes.
- Verificar los servicios de autenticación.
- Verificar los endpoints correspondientes.
- Validar la rotación de refresh tokens.
- Validar la revocación de sesiones.
- Validar la expiración de sesiones.
- Ejecutar las pruebas correspondientes.
- Ejecutar las pruebas de regresión.

No considerar terminado este módulo hasta
completar su implementación y validación.


### 18.9. Verificación de correo

Existe el campo email_verified.

No se identifican tablas específicas para
tokens de verificación de correo.

Debe verificarse el alcance y estado de
implementación de esta funcionalidad.

### 18.10. Lista de espera

El esquema actual no contiene una tabla
específica para la lista de espera de mensajeros.

Esta funcionalidad permanece planificada
para una etapa posterior del desarrollo.

### 18.11. Correspondencia con SQLAlchemy

Debe comprobarse que los modelos ORM coincidan
con las definiciones de schema.sql respecto a:

- Nombres de tablas.
- Nombres de columnas.
- Tipos de datos.
- Nulabilidad.
- Valores predeterminados.
- Enumeraciones.
- Claves primarias.
- Claves foráneas.
- Restricciones de unicidad.
- Relaciones.
- Índices.

### 18.12. Estrategia de migraciones

Debe verificarse cómo se gestionarán los cambios
futuros de la estructura de la base de datos.

No se puede confirmar la existencia de una
infraestructura de migraciones únicamente
a partir de schema.sql y seed.sql.

No incorporar herramientas adicionales sin
evaluar primero la estrategia actual.

## 19. Control y mantenimiento de la documentación

Fecha de creación: 2026-12-09.

Commit de referencia del backend: f8b218d.

Archivos de referencia:

- schema.sql.
- seed.sql.

Versión de PostgreSQL de los archivos: 18.4.

Este documento describe el esquema contenido
en los archivos SQL proporcionados.

No confirma que todas las reglas de negocio
estén implementadas en el backend.

Cuando se modifique la estructura de PostgreSQL,
se deben revisar y actualizar:

- schema.sql.
- seed.sql, cuando corresponda.
- Modelos ORM.
- Esquemas de Pydantic afectados.
- Servicios y endpoints afectados.
- Pruebas automatizadas.
- DATABASE.md.
- BUSINESS_RULES.md, cuando corresponda.
- DECISIONS.md, si existe una decisión relevante.
- CURRENT_STATE.md.

En caso de contradicción entre la documentación,
el código fuente y el esquema SQL, se debe
informar al desarrollador antes de realizar
modificaciones.

No se deben corregir automáticamente las
discrepancias sin comprender su origen y
confirmar el comportamiento esperado.
