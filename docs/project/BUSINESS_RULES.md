
# SendBox - Reglas de negocio

## 1. Propósito del documento

Este documento establece las reglas de negocio
que determinan el comportamiento funcional de
SendBox.

Su propósito es garantizar que las funcionalidades
del sistema se desarrollen de manera consistente
con los requerimientos y decisiones del proyecto.

Las reglas de negocio deben respetarse
independientemente de la tecnología utilizada
para implementar una funcionalidad.

Las validaciones críticas deben realizarse
en el backend y, cuando corresponda, mediante
restricciones de integridad en PostgreSQL.

Las validaciones del frontend complementan
las del backend, pero no las sustituyen.

### Clasificación de las reglas

- Confirmada: comportamiento funcional establecido.
- Planificada: comportamiento definido cuya
  implementación se encuentra pendiente.
- Por confirmar: comportamiento que requiere
  una decisión adicional.

Una regla confirmada no implica necesariamente
que su implementación esté finalizada.

El estado de implementación debe consultarse
en CURRENT_STATE.md y contrastarse con el
código fuente y las pruebas.

## 2. Usuarios del sistema

### RN-USR-01. Sistema cerrado

SendBox es un sistema de uso interno.

No se permite el registro público de usuarios.

Únicamente pueden acceder las personas que
posean una cuenta registrada en el sistema.

Los clientes no requieren una cuenta de usuario
dentro del alcance actual.

### RN-USR-02. Creación de usuarios

Únicamente el administrador puede crear
usuarios del sistema.

El operador y el mensajero no tienen
autorización para crear usuarios.

Esta regla fue confirmada el 2026-12-09.

### RN-USR-03. Identidad del usuario

Cada usuario debe estar asociado a una
identidad individual.

El número de documento debe ser único.

El correo electrónico debe ser único después
de aplicar la normalización correspondiente.

El username es independiente del número
de documento.

No se deben crear cuentas duplicadas para
una misma persona como consecuencia de
un cambio de cargo o reincorporación.

### RN-USR-04. Información del usuario

El sistema debe gestionar la información
personal necesaria para identificar al usuario.

La información contempla:

- Nombre.
- Número de documento.
- Teléfono, cuando corresponda.
- Correo electrónico.

El correo electrónico es obligatorio según
el esquema actual de PostgreSQL.

### RN-USR-05. Estado de acceso

El campo users.active determina si un
usuario está habilitado para acceder
al sistema.

Un usuario inactivo:

- No puede iniciar sesión.
- No puede continuar utilizando sesiones
  de autenticación anteriores.
- No puede realizar operaciones protegidas.

La desactivación no elimina su información
ni sus operaciones históricas.

### RN-USR-06. Activación y desactivación

Únicamente el administrador puede activar
o desactivar cuentas de usuario.

Un administrador no debe desactivar
su propia cuenta mediante esta operación.

La desactivación de un usuario debe
invalidar sus credenciales de sesión.

Cuando el usuario sea un mensajero, deben
aplicarse adicionalmente las reglas de
desactivación progresiva.

### RN-USR-07. Conservación de usuarios

No se contempla la eliminación física
de usuarios dentro del alcance actual.

Cuando una persona deja de trabajar en
la empresa, su cuenta debe desactivarse.

Se deben conservar:

- Identidad.
- Perfil.
- Historial de operaciones.
- Domicilios creados.
- Asignaciones.
- Cambios de estado.
- Evidencias registradas.

### RN-USR-08. Reactivación de usuarios

El administrador puede reactivar una
cuenta previamente desactivada.

La reactivación debe conservar la identidad
y el historial del usuario.

Si el usuario posee un registro de mensajero,
la reactivación de la cuenta no debe habilitar
automáticamente su disponibilidad operativa.

La habilitación operativa debe gestionarse
de manera independiente.

## 3. Roles y permisos

### RN-ROL-01. Roles disponibles

Actualmente existen tres roles:

- ADMIN.
- OPERADOR.
- MENSAJERO.

Los roles y permisos se encuentran
predefinidos dentro del alcance actual.

No se contempla una interfaz para crear
roles o modificar dinámicamente el catálogo
de permisos.

### RN-ROL-02. Rol único

Cada usuario debe tener exactamente
un rol vigente.

Un usuario no puede desempeñar
simultáneamente varios roles dentro
del alcance actual.

Esta regla fue confirmada el 2026-12-09.

La estructura de user_roles permite
técnicamente múltiples asociaciones.

Sin embargo, el backend debe garantizar
la regla de negocio vigente.

La posible incorporación de una restricción
adicional en PostgreSQL permanece pendiente
de evaluación.

### RN-ROL-03. Administrador

El administrador posee los 19 permisos
definidos actualmente en seed.sql.

Sus responsabilidades incluyen:

- Consultar usuarios.
- Crear usuarios.
- Modificar usuarios.
- Activar y desactivar usuarios.
- Gestionar clientes.
- Gestionar mensajeros.
- Gestionar domicilios.
- Asignar domicilios.
- Cancelar domicilios.
- Supervisar las operaciones del sistema.

El catálogo actual también le concede
los permisos operativos de mensajería.

Debe verificarse si determinadas operaciones
requieren adicionalmente que el usuario
posea un registro de mensajero habilitado.

Poseer un permiso no elimina las demás
restricciones de negocio.

### RN-ROL-04. Operador

El operador es responsable de las
operaciones administrativas y logísticas
del servicio de mensajería.

Sus permisos actuales permiten:

- Consultar clientes.
- Registrar clientes.
- Modificar clientes.
- Consultar mensajeros.
- Modificar información de mensajeros.
- Activar o desactivar mensajeros.
- Consultar domicilios.
- Crear domicilios.
- Asignar domicilios.
- Cancelar domicilios.

El operador no puede crear usuarios.

Tampoco posee los permisos de consulta,
modificación o activación de cuentas
de usuario definidos en seed.sql.

La activación operativa de un mensajero
es diferente de la activación de su
cuenta de usuario.

### RN-ROL-05. Mensajero

El mensajero es responsable de realizar
los servicios de recogida y entrega.

Sus permisos actuales permiten:

- Consultar domicilios disponibles.
- Tomar domicilios disponibles.
- Consultar domicilios asignados.
- Registrar la recogida.
- Registrar la entrega.

El mensajero no puede realizar operaciones
administrativas reservadas a otros roles.

### RN-ROL-06. Autorización

Toda operación protegida debe comprobar
que el usuario posee los permisos necesarios.

La autorización debe considerar, cuando
corresponda:

- Estado del usuario.
- Permisos.
- Rol vigente.
- Estado operativo del mensajero.
- Domicilio asignado.
- Estado actual del domicilio.
- Condiciones específicas de la operación.

La autorización no debe depender
exclusivamente de ocultar botones
o elementos en el frontend.

### RN-ROL-07. Escalabilidad

La existencia de tres roles y la asignación
de un único rol por usuario corresponden
al alcance funcional actual.

Estas reglas pueden evolucionar si
la empresa presenta nuevas necesidades.

No se deben implementar roles adicionales
ni funcionalidades de gestión dinámica
sin requerimientos que los justifiquen.

## 4. Cambio de rol y reincorporación

Estado: propuesta funcional pendiente
de aprobación definitiva.

### RN-CAR-01. Cambio de cargo

Un usuario puede cambiar de cargo
durante su permanencia o reincorporación
a la empresa.

El cambio de cargo no debe requerir
la creación de una nueva cuenta.

El administrador debe poder gestionar
el cambio del rol correspondiente.

### RN-CAR-02. Conservación de identidad

El cambio de rol debe conservar:

- Identificador del usuario.
- Perfil.
- Número de documento.
- Historial de operaciones.
- Registros históricos relacionados.

El rol anterior debe sustituirse por
el nuevo rol vigente.

### RN-CAR-03. Mensajero que cambia de cargo

Cuando un mensajero cambia a un rol
administrativo:

- Debe dejar de recibir nuevas asignaciones.
- Deben resolverse sus domicilios pendientes.
- Su registro en couriers debe permanecer
  desactivado.
- Su historial de mensajería debe conservarse.
- Su cuenta debe quedar asociada al nuevo rol.

No se debe eliminar el registro de couriers.

### RN-CAR-04. Reincorporación como mensajero

Cuando un antiguo mensajero vuelve
a desempeñar dicho cargo, debe reutilizarse
su registro existente en couriers.

No se debe crear un segundo registro
de mensajero para el mismo usuario.

Si un usuario nunca ha sido mensajero,
debe crearse su registro operativo
cuando corresponda.

### RN-CAR-05. Seguridad del cambio de rol

El cambio de rol debe invalidar las
sesiones y tokens anteriores.

El usuario debe autenticarse nuevamente
para acceder con los permisos vigentes.

Las operaciones relacionadas con el cambio
de rol deben mantener la consistencia
transaccional.

### RN-CAR-06. Historial de roles

El esquema actual no almacena un historial
específico de cambios de rol.

No se contempla incorporar una tabla
adicional únicamente para esta finalidad
sin un requerimiento que lo justifique.

La conservación del historial de operaciones
del usuario sigue siendo obligatoria.

## 5. Autenticación y contraseñas

### RN-AUT-01. Inicio de sesión

El usuario debe autenticarse mediante:

- Número de documento.
- Contraseña.

El username interno no sustituye al
número de documento como identificador
de acceso dentro del alcance actual.

### RN-AUT-02. Contraseña inicial

Cuando se crea un usuario, el sistema
debe generar una contraseña temporal
aleatoria.

No se debe utilizar el número de documento
como contraseña inicial.

La contraseña temporal debe almacenarse
mediante un hash seguro.

### RN-AUT-03. Cambio obligatorio de contraseña

Las cuentas nuevas deben cambiar su
contraseña temporal durante el primer
inicio de sesión.

El campo must_change_password determina
si el usuario debe realizar este proceso.

Mientras exista un cambio obligatorio
pendiente, el acceso a las funcionalidades
habituales debe permanecer restringido.

### RN-AUT-04. Almacenamiento de contraseñas

Las contraseñas no deben almacenarse
en texto plano.

El backend debe utilizar un mecanismo
seguro de generación y verificación
de hashes.

Las contraseñas originales no deben
poder recuperarse desde PostgreSQL.

### RN-AUT-05. Cambio de contraseña

El usuario debe poder cambiar su
propia contraseña mediante un proceso
de autenticación y validación.

El sistema debe invalidar los tokens
anteriores cuando se modifiquen
las credenciales de acceso.

### RN-AUT-06. Restablecimiento administrativo

Únicamente el administrador puede
restablecer las credenciales de otro
usuario mediante el procedimiento
administrativo.

El administrador debe confirmar su
propia contraseña antes de ejecutar
esta operación.

El restablecimiento administrativo
no debe utilizarse sobre su propia cuenta.

El sistema debe:

- Generar una contraseña temporal aleatoria.
- Sustituir el hash anterior.
- Establecer must_change_password en true.
- Invalidar las credenciales de sesión anteriores.

El restablecimiento puede aplicarse
a usuarios activos o inactivos.

Restablecer una contraseña no debe
activar automáticamente una cuenta.


### RN-AUT-07. Información confidencial

El sistema debe invalidar las credenciales
de sesión cuando se realicen cambios
confidenciales que afecten la seguridad
de la cuenta.

Las modificaciones del número de documento
y del correo electrónico deben incrementar
token_version y revocar los JWT anteriores.

Los cambios de nombre y teléfono no deben
provocar la revocación de credenciales.

Si el documento o el correo no presentan
un cambio efectivo, debe conservarse
la versión vigente.

La comparación del correo debe considerar
su normalización.

Si se modifican simultáneamente el documento
y el correo, token_version debe incrementarse
una sola vez.

Las solicitudes rechazadas no deben modificar
los datos ni invalidar las credenciales.

Estas condiciones se encuentran contempladas
en test_update_user_endpoint.py.

La integración de estas reglas con la
revocación de auth_sessions y refresh_tokens
debe verificarse cuando se complete
el módulo de sesiones.


### RN-AUT-08. Verificación de correo

La estructura de datos contempla
el campo email_verified.

El alcance funcional y el procedimiento
completo de verificación de correo
permanecen pendientes de comprobar.

No debe considerarse implementada
esta funcionalidad únicamente por
la existencia del campo.

## 6. Sesiones de autenticación

Estado del módulo: en desarrollo.

Las siguientes reglas corresponden
al diseño previsto de autenticación.

### RN-SES-01. Access token

El backend utiliza JWT como mecanismo
de autorización de solicitudes protegidas.

La duración prevista del access token
es de 30 minutos.

El token debe ser válido y corresponder
a un usuario autorizado.

### RN-SES-02. Refresh token

El sistema contempla refresh tokens
para renovar las credenciales de acceso
sin solicitar nuevamente la contraseña
durante una sesión válida.

Los refresh tokens deben ser:

- Aleatorios.
- Opacos.
- Almacenados mediante hash.
- Asociados a una sesión.

El valor original no debe almacenarse
en PostgreSQL.

### RN-SES-03. Duración de la sesión

La duración prevista de una sesión
de autenticación es de 7 días.

Una sesión expirada no debe permitir
la renovación de credenciales.

### RN-SES-04. Rotación

Cada renovación válida debe utilizar
un refresh token que no haya sido
utilizado anteriormente.

El refresh token utilizado debe marcarse
como consumido.

Debe generarse un nuevo refresh token.

La operación debe mantener la consistencia
transaccional.

Una sesión no puede tener simultáneamente
más de un refresh token sin utilizar.

### RN-SES-05. Reutilización

El sistema no debe aceptar un refresh
token que ya haya sido utilizado.

El comportamiento exacto de revocación
ante una reutilización debe contrastarse
con el diseño y las pruebas del backend.

### RN-SES-06. Múltiples sesiones

Un usuario puede mantener sesiones
de autenticación independientes.

La existencia de múltiples sesiones
no implica que el usuario tenga
múltiples roles.

### RN-SES-07. Revocación

El sistema debe contemplar:

- Revocación individual de sesiones.
- Revocación global de sesiones.
- Invalidación de tokens mediante
  token_version.

Una sesión revocada no debe permitir
continuar utilizando sus credenciales.

### RN-SES-08. Cambio obligatorio de contraseña

La renovación de credenciales debe
respetar las restricciones asociadas
a must_change_password.

No debe utilizarse un refresh token
para evadir el cambio obligatorio
de contraseña.

### RN-SES-09. Usuario inactivo

Un usuario inactivo no debe poder
utilizar ni renovar sus credenciales
de autenticación.

### RN-SES-10. Estado de implementación

El flujo completo de refresh tokens
se encuentra en desarrollo.

Las reglas de este apartado representan
el comportamiento esperado.

Su implementación debe validarse
mediante pruebas automatizadas.

## 7. Clientes

### RN-CLI-01. Registro de clientes

El sistema permite registrar personas
naturales o empresas que solicitan
servicios de mensajería.

El cliente no necesita una cuenta
de usuario para solicitar servicios
dentro del alcance actual.

### RN-CLI-02. Identificación

Cada cliente debe poseer al menos:

- Nombre.
- Razón social.

Al menos uno de estos campos debe
contener información válida.

Ambos campos pueden contener información.

### RN-CLI-03. Información de contacto

El cliente puede tener:

- Teléfono.
- Correo electrónico.

Estos campos son opcionales según
el esquema actual.

### RN-CLI-04. Gestión de clientes

El administrador y el operador pueden
consultar, registrar y modificar clientes
según los permisos definidos.

### RN-CLI-05. Relación con domicilios

Un cliente puede solicitar múltiples
domicilios.

Todo domicilio debe estar asociado
a un cliente registrado.

El cliente que solicita el servicio
puede ser diferente de la persona
que entrega o recibe el envío.

## 8. Direcciones

### RN-DIR-01. Direcciones del cliente

Un cliente puede tener múltiples
direcciones registradas.

Cada dirección debe pertenecer
a un cliente existente.

### RN-DIR-02. Información de la dirección

La dirección debe contener información
válida y no puede estar vacía.

Puede utilizarse un nombre opcional
para identificarla.

### RN-DIR-03. Conservación histórica

Los domicilios deben conservar sus
propias direcciones de origen y destino.

Modificar una dirección registrada
del cliente no debe alterar automáticamente
las direcciones almacenadas en domicilios
anteriores.

## 9. Mensajeros

### RN-MEN-01. Identidad del mensajero

Todo mensajero debe estar asociado
a un usuario registrado.

Un usuario no puede tener más de
un registro en couriers.

Para operar como mensajero debe
cumplir las condiciones funcionales
correspondientes a dicho rol.

### RN-MEN-02. Medio de transporte

Dentro del alcance actual, los servicios
de mensajería se realizan mediante
motocicletas.

No se contempla una gestión independiente
de vehículos dentro del esquema actual.

### RN-MEN-03. Estado operativo

El campo couriers.active determina
si el mensajero está habilitado
para recibir nuevos domicilios.

Este campo es independiente de
users.active.

users.active controla el acceso.

couriers.active controla la habilitación
operativa del mensajero.

### RN-MEN-04. Capacidad máxima

Un mensajero puede tener como máximo
tres domicilios activos simultáneamente.

Los estados considerados activos son:

- ASIGNADO.
- RECOGIDO.

Los domicilios entregados o cancelados
no deben consumir capacidad operativa.

### RN-MEN-05. Disponibilidad

La disponibilidad del mensajero debe
calcularse a partir de:

- Estado de su cuenta.
- Estado operativo.
- Cantidad de domicilios activos.
- Condiciones de autorización.

Un mensajero con tres domicilios
activos no puede recibir uno adicional.

La disponibilidad no debe almacenarse
como un estado independiente que
pueda quedar desactualizado.

### RN-MEN-06. Desactivación operativa

Un mensajero desactivado operativamente:

- No puede recibir nuevas asignaciones.
- No puede tomar nuevos domicilios.
- No debe permanecer en la lista de espera.
- Puede continuar atendiendo los
  domicilios que ya tiene asignados,
  mientras conserve acceso al sistema.

La desactivación operativa no debe
cancelar automáticamente sus domicilios.

### RN-MEN-07. Desactivación progresiva

Cuando un mensajero deja de trabajar
en la empresa, debe aplicarse un
proceso de desactivación progresiva.

Primera etapa:

- Desactivar couriers.active.
- Impedir nuevas asignaciones.
- Permitir finalizar los servicios existentes.

Segunda etapa:

- Verificar que no tenga domicilios activos.
- Desactivar users.active.
- Invalidar sus sesiones de autenticación.

No debe desactivarse directamente
la cuenta de un mensajero que todavía
tenga domicilios activos.

### RN-MEN-08. Reactivación

La reactivación de la cuenta de usuario
no debe habilitar automáticamente
su registro de mensajero.

La habilitación operativa debe realizarse
mediante la operación correspondiente.

### RN-MEN-09. Concurrencia

La validación de capacidad debe impedir
que solicitudes simultáneas provoquen
que un mensajero supere el límite
de tres domicilios activos.

La implementación debe mantener
la consistencia transaccional.

## 10. Domicilios

### RN-DOM-01. Creación

El administrador y el operador pueden
crear domicilios.

Todo domicilio debe registrar:

- Cliente asociado.
- Nombre de origen.
- Dirección de origen.
- Nombre de destino.
- Dirección de destino.
- Usuario que lo creó.
- Fecha de creación.

Los teléfonos de origen y destino
son opcionales según el esquema actual.

### RN-DOM-02. Estado inicial

Todo domicilio debe iniciar con
el estado CREADO.

La creación del domicilio debe
registrar su estado inicial en
shipment_status_history.

### RN-DOM-03. Domicilio sin asignación

Un domicilio puede permanecer
sin mensajero mientras se encuentre
pendiente de asignación.

No es obligatorio asignar un mensajero
durante la creación del domicilio.

### RN-DOM-04. Estado actual

El estado actual debe obtenerse
del historial de estados.

No se debe almacenar un segundo
estado actual independiente en shipments.

El mecanismo de consulta debe producir
un resultado determinista.

### RN-DOM-05. Consulta

El administrador y el operador pueden
consultar domicilios según sus permisos.

El mensajero puede consultar:

- Domicilios disponibles.
- Domicilios que le han sido asignados.

El acceso a otros domicilios debe
respetar las restricciones de autorización.

### RN-DOM-06. Conservación

Los domicilios deben conservarse
como parte del historial operativo.

La cancelación o finalización no debe
implicar su eliminación física.

## 11. Estados de los domicilios

### RN-EST-01. Estados disponibles

Los estados definidos son:

- CREADO.
- ASIGNADO.
- RECOGIDO.
- ENTREGADO.
- CANCELADO.

### RN-EST-02. Flujo principal

El flujo principal previsto es:

CREADO -> ASIGNADO -> RECOGIDO -> ENTREGADO

El estado CANCELADO representa
la interrupción del servicio.

### RN-EST-03. CREADO

El domicilio ha sido registrado
y se encuentra pendiente de asignación.

### RN-EST-04. ASIGNADO

El domicilio posee un mensajero
responsable de realizar el servicio.

### RN-EST-05. RECOGIDO

El mensajero ha realizado la recogida
del envío.

El domicilio continúa activo hasta
que se complete o se resuelva el servicio.

### RN-EST-06. ENTREGADO

El servicio ha sido completado.

El domicilio deja de consumir
capacidad operativa del mensajero.

### RN-EST-07. CANCELADO

El servicio ha sido cancelado.

Un domicilio cancelado no puede
continuar por el flujo normal
de recogida y entrega.

### RN-EST-08. Transiciones

El backend debe controlar las
transiciones entre estados.

No debe permitirse finalizar un
domicilio cancelado.

Las condiciones exactas de cancelación,
reasignación y retorno a estados
anteriores requieren confirmación
adicional.

### RN-EST-09. Historial

Cada cambio de estado debe registrar:

- Domicilio.
- Nuevo estado.
- Usuario responsable.
- Fecha y hora.

Los estados anteriores deben conservarse.

## 12. Asignaciones

### RN-ASI-01. Asignación administrativa

El administrador y el operador pueden
asignar domicilios a mensajeros.

El mensajero seleccionado debe
cumplir las condiciones de disponibilidad.

### RN-ASI-02. Toma de domicilios

Un mensajero habilitado puede tomar
un domicilio disponible.

Esta operación constituye una
autoasignación.

No debe permitirse tomar un domicilio
que ya posea una asignación activa.

### RN-ASI-03. Validación de capacidad

Antes de asignar o tomar un domicilio,
el sistema debe comprobar que el
mensajero tenga menos de tres
domicilios activos.

### RN-ASI-04. Asignación única

Un domicilio no puede tener
simultáneamente más de una asignación
activa.

La base de datos complementa esta
regla mediante el índice:

uq_assignments_active_shipment.

### RN-ASI-05. Registro de asignación

Toda asignación debe registrar:

- Domicilio.
- Mensajero.
- Usuario que realizó la asignación.
- Fecha de asignación.

Cuando corresponda, debe registrarse
la fecha de finalización de la asignación.

### RN-ASI-06. Historial de asignaciones

Las asignaciones anteriores deben
conservarse.

No se debe eliminar el historial
para sustituir una asignación.

### RN-ASI-07. Consistencia

La creación de una asignación y el
registro del estado correspondiente
deben mantener la consistencia.

No debe existir un domicilio con
una asignación incompatible con
su estado actual.

### RN-ASI-08. Reasignación

La estructura de datos permite
conservar múltiples asignaciones
históricas.

Las condiciones exactas para reasignar
un domicilio deben confirmarse antes
de implementar esta funcionalidad.

## 13. Recogida y entrega

### RN-OPE-01. Registro de recogida

El mensajero responsable puede
registrar la recogida del domicilio
cuando se cumplan las condiciones
del servicio.

Debe registrarse la evidencia
correspondiente.

El domicilio debe pasar al estado
RECOGIDO.

### RN-OPE-02. Registro de entrega

El mensajero responsable puede
registrar la entrega del domicilio
cuando se cumplan las condiciones
del servicio.

Debe registrarse la evidencia
correspondiente.

El domicilio debe pasar al estado
ENTREGADO.

### RN-OPE-03. Secuencia operativa

La recogida debe realizarse antes
de la entrega.

No debe permitirse completar un
domicilio sin cumplir las condiciones
del flujo correspondiente.

### RN-OPE-04. Autorización operativa

El mensajero únicamente puede
registrar operaciones sobre los
domicilios que le correspondan.

El backend debe verificar la
asignación y el estado del domicilio.

### RN-OPE-05. Mensajero desactivado

Un mensajero desactivado operativamente
puede finalizar los domicilios que
ya tenía asignados, siempre que
su cuenta permanezca activa.

No puede recibir nuevos servicios.

### RN-OPE-06. Liberación de capacidad

Cuando un domicilio deja de estar
activo, debe dejar de consumir
capacidad operativa del mensajero.

La disponibilidad debe calcularse
nuevamente según los domicilios
activos restantes.

## 14. Evidencias

### RN-EVI-01. Evidencias requeridas

El flujo completo de un domicilio
requiere dos evidencias fotográficas:

- Una fotografía de recogida.
- Una fotografía de entrega.

### RN-EVI-02. Tipos de evidencia

Los tipos disponibles son:

- RECOGIDA.
- ENTREGA.

### RN-EVI-03. Evidencia única

Cada domicilio puede tener como
máximo una evidencia de cada tipo.

La base de datos garantiza esta
restricción mediante:

UNIQUE (shipment_id, tipo).

### RN-EVI-04. Registro de evidencia

Cada evidencia debe registrar:

- Domicilio asociado.
- Tipo de evidencia.
- Referencia al archivo.
- Usuario que la registró.
- Fecha y hora.

### RN-EVI-05. Almacenamiento

La base de datos almacena la referencia
al archivo de evidencia.

No almacena directamente el contenido
binario de la fotografía.

### RN-EVI-06. Validación

El backend debe comprobar que el
archivo sea válido y corresponda
a la operación realizada.

El registro de la evidencia debe
mantener coherencia con el estado
del domicilio.

### RN-EVI-07. Seguridad

El acceso a las evidencias debe
estar protegido mediante los
controles de autorización correspondientes.

No deben exponerse archivos sin
verificar los permisos de acceso.

### RN-EVI-08. Modificación de evidencias

Las condiciones para sustituir o
corregir una evidencia incorrecta
permanecen pendientes de definir.

## 15. Cancelaciones

### RN-CAN-01. Autorización

El administrador y el operador
poseen permisos para cancelar
domicilios.

### RN-CAN-02. Estado de cancelación

La cancelación debe registrarse
mediante el estado CANCELADO.

Debe conservarse el usuario que
realizó la operación y la fecha
correspondiente.

### RN-CAN-03. Restricción operativa

Un domicilio cancelado no puede
continuar por el flujo normal
de recogida y entrega.

### RN-CAN-04. Conservación del historial

La cancelación no debe eliminar:

- Domicilio.
- Historial de estados.
- Asignaciones anteriores.
- Evidencias registradas.

### RN-CAN-05. Capacidad del mensajero

Un domicilio cancelado no debe
consumir capacidad operativa.

El sistema debe mantener la coherencia
entre el estado y las asignaciones.

### RN-CAN-06. Condiciones especiales

Debe confirmarse el procedimiento
aplicable cuando:

- El domicilio ya fue recogido.
- El domicilio posee evidencias.
- El domicilio ya fue entregado.
- El servicio requiere devolución.

No deben inventarse transiciones
ni procedimientos para estos casos.

## 16. Lista de espera

Estado: funcionalidad planificada.

Su implementación se realizará
después de completar el flujo
principal de domicilios.

### RN-ESP-01. Propósito

La lista de espera permite organizar
a los mensajeros cuando no existen
domicilios disponibles.

### RN-ESP-02. Registro

Los mensajeros habilitados pueden
registrarse en la lista de espera
cuando se cumplan las condiciones
correspondientes.

### RN-ESP-03. Orden

La lista debe respetar el orden
de llegada de los mensajeros.

Se contempla un comportamiento FIFO:

First In, First Out.

El primer mensajero registrado
tiene prioridad.

### RN-ESP-04. Asignación automática

Cuando se crea un nuevo domicilio
y existe una lista de espera, el
sistema debe contemplar su asignación
automática al primer mensajero
habilitado de la cola.

### RN-ESP-05. Actualización de la cola

Después de recibir una asignación,
el mensajero debe salir de la lista
de espera.

El siguiente mensajero debe pasar
a ocupar la primera posición.

### RN-ESP-06. Desactivación

Un mensajero desactivado no debe
permanecer en la lista de espera.

### RN-ESP-07. Capacidad

La lista de espera no debe permitir
evadir el límite de tres domicilios
activos por mensajero.

### RN-ESP-08. Pendientes funcionales

Antes de implementar esta funcionalidad
deben confirmarse:

- Condiciones exactas de ingreso.
- Salida voluntaria.
- Prevención de registros duplicados.
- Comportamiento cuando el primer
  mensajero deja de estar disponible.
- Reingreso después de una asignación.
- Tratamiento de solicitudes concurrentes.

El esquema actual no contiene una
tabla específica para la lista de espera.

## 17. Integridad e historial

### RN-INT-01. Conservación histórica

Las operaciones del sistema deben
conservar su trazabilidad.

No deben eliminarse registros históricos
como consecuencia de:

- Desactivación de usuarios.
- Desactivación de mensajeros.
- Cambios de rol.
- Reasignaciones.
- Cancelaciones.
- Finalización de domicilios.

### RN-INT-02. Responsabilidad de operaciones

Las operaciones relevantes deben
identificar al usuario responsable.

La identidad del usuario debe
conservarse aunque posteriormente
cambie su rol o estado de acceso.

### RN-INT-03. Fechas de creación

Los registros deben conservar
su fecha de creación cuando
corresponda.

### RN-INT-04. Fechas de actualización

El campo updated_at debe reflejar
la última modificación del registro
cuando corresponda.

El mecanismo técnico de actualización
automática permanece pendiente
de revisión.

### RN-INT-05. Transacciones

Las operaciones que modifican
múltiples registros relacionados
deben mantener la consistencia
transaccional.

Si una operación no puede completarse
correctamente, no debe dejar datos
parcialmente modificados.

### RN-INT-06. Seguridad

Las operaciones deben respetar
las restricciones de acceso,
autenticación y autorización.

La interfaz de usuario no debe
considerarse una barrera de seguridad
suficiente.

### RN-INT-07. Integridad referencial

Los registros relacionados deben
respetar las claves foráneas
definidas en PostgreSQL.

No deben eliminarse entidades
necesarias para conservar el
historial de operaciones.

## 18. Reglas pendientes de confirmar

Las siguientes decisiones requieren
confirmación adicional antes de
considerarse definitivas.

### Usuarios y roles

- Procedimiento completo de cambio de rol.
- Condiciones de reincorporación.
- Controles adicionales para cambios
  relacionados con administradores.
- Necesidad futura de historial de roles.
- Alcance de las operaciones de mensajería
  realizadas directamente por ADMIN.

### Autenticación

- Procedimiento completo de verificación
  de correo electrónico.
- Comportamiento exacto ante reutilización
  de refresh tokens.
- Campos confidenciales que requieren
  invalidación de credenciales.

### Domicilios

- Modificación de domicilios después
  de su creación.
- Condiciones exactas de reasignación.
- Cancelación después de la recogida.
- Tratamiento de devoluciones.
- Posibles correcciones de estados.
- Criterio de finalización de asignaciones.

### Evidencias

- Sustitución de fotografías incorrectas.
- Formatos y tamaños permitidos.
- Política de conservación de archivos.

### Lista de espera

- Condiciones detalladas de ingreso.
- Salida voluntaria.
- Reingreso.
- Gestión de mensajeros no disponibles.
- Concurrencia de asignaciones automáticas.

Estas cuestiones no deben resolverse
mediante suposiciones durante el
desarrollo.

Se deben consultar las decisiones
anteriores y solicitar confirmación
cuando sea necesario.

## 19. Control de la documentación

Fecha de creación: 2026-12-09.

Fuentes de referencia:

- Conversaciones de planificación de SendBox.
- Conversaciones de desarrollo del backend.
- Historias de usuario.
- Documentación académica del proyecto.
- schema.sql.
- seed.sql.
- Decisiones confirmadas el 2026-12-09.

Documentos relacionados:

- PROJECT_CONTEXT.md.
- ARCHITECTURE.md.
- DATABASE.md.
- DECISIONS.md.
- TESTING.md.
- CURRENT_STATE.md.
- KNOWN_ISSUES.md.
- ROADMAP.md.

Los identificadores RN permiten
referenciar reglas de negocio
individuales durante el desarrollo,
las pruebas y la documentación.

Cuando una regla de negocio cambie,
deben revisarse:

- La documentación funcional.
- El modelo de datos.
- Los modelos ORM.
- Los servicios del backend.
- Los endpoints.
- Las interfaces.
- Las pruebas automatizadas.

Las decisiones más recientes y
confirmadas prevalecen sobre las
versiones anteriores de una regla.

No se debe asumir que una regla
está implementada únicamente por
estar documentada.

No se deben modificar reglas
confirmadas sin autorización del
desarrollador.

Cuando existan contradicciones,
deben identificarse y comunicarse
antes de realizar modificaciones.
