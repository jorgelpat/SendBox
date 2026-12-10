
# SendBox - Contexto general del proyecto

## 1. Descripción

SendBox es un sistema de información diseñado para gestionar
servicios de mensajería y domicilios.

El sistema permite centralizar la gestión de clientes, usuarios,
mensajeros, domicilios, asignaciones, estados y evidencias de
recogida y entrega.

Está compuesto por una aplicación web administrativa, una
aplicación móvil para mensajeros, una API REST y una base
de datos relacional.

## 2. Origen del proyecto

SendBox nace como un proyecto académico del programa
Tecnólogo en Análisis y Desarrollo de Software (ADSO)
del Servicio Nacional de Aprendizaje (SENA).

El proyecto busca aplicar los conocimientos adquiridos
durante la formación mediante la construcción de un
sistema de software funcional.

## 3. Objetivos del proyecto

### Objetivo general

Desarrollar un sistema de información que permita gestionar,
controlar y realizar seguimiento a los servicios de mensajería
y domicilios.

### Objetivos específicos

- Centralizar la información de los servicios de mensajería.
- Gestionar usuarios, clientes y mensajeros.
- Facilitar la creación y asignación de domicilios.
- Controlar los estados de los servicios.
- Registrar evidencias de recogida y entrega.
- Garantizar la seguridad e integridad de la información.
- Validar las funcionalidades mediante pruebas de software.
- Implementar una arquitectura que permita futuras ampliaciones.

## 4. Objetivos académicos y profesionales

- Aplicar los conocimientos adquiridos durante la formación ADSO.
- Comprender el ciclo completo de desarrollo de software.
- Adquirir experiencia práctica en desarrollo full stack.
- Fortalecer los conocimientos en programación, bases de datos,
  arquitectura, seguridad y pruebas.
- Construir un proyecto funcional para el portafolio profesional.
- Facilitar la búsqueda de oportunidades laborales y pasantías
  relacionadas con el desarrollo de software.
- Contemplar una posible ampliación del proyecto para la etapa
  productiva del SENA, sujeta a aprobación institucional.

## 5. Actores del sistema

### Administrador (ADMIN)

Usuario con el mayor nivel de privilegios dentro del sistema.

Responsabilidades:

- Gestionar usuarios.
- Gestionar operadores y mensajeros.
- Gestionar clientes.
- Gestionar domicilios.
- Supervisar las operaciones del sistema.
- Acceder a las funcionalidades del operador.
- Crear usuarios del sistema.
- Asignar el rol correspondiente a cada usuario.

### Operador (OPERADOR)

Usuario encargado de gestionar las operaciones de mensajería
desde la aplicación web.

Responsabilidades:

- Registrar y consultar clientes.
- Crear domicilios.
- Asignar domicilios a mensajeros.
- Consultar y realizar seguimiento a los servicios.
- Gestionar las operaciones de mensajería según sus permisos.

### Mensajero (MENSAJERO)

Usuario encargado de realizar los servicios de mensajería
mediante la aplicación móvil.

Responsabilidades:

- Iniciar sesión.
- Consultar domicilios disponibles.
- Consultar domicilios asignados.
- Tomar domicilios disponibles.
- Actualizar los estados correspondientes a sus servicios.
- Registrar evidencias fotográficas.
- Finalizar los servicios de mensajería.

### Cliente

Persona natural o jurídica que solicita un servicio de
mensajería.

El cliente se registra dentro del sistema como parte de
la información necesaria para gestionar los domicilios.

En el alcance actual, el cliente no dispone de una cuenta
de acceso ni de una aplicación propia.

## 6. Componentes tecnológicos

| Componente | Tecnología |
|---|---|
| Frontend web | React |
| Frontend móvil | React Native |
| Entorno móvil | Expo |
| Backend | FastAPI |
| Lenguaje del backend | Python |
| Base de datos | PostgreSQL |
| Comunicación | API REST |
| Servidor web y proxy inverso | Nginx (planificado) |
| Control de versiones | Git |
| Repositorio remoto | GitHub |
| Entorno de desarrollo | Visual Studio Code |

La aplicación web y la aplicación móvil utilizan el mismo
backend y la misma base de datos a través de la API REST.

## 7. Alcance funcional

Las siguientes funcionalidades forman parte del alcance
del proyecto. Su inclusión no significa necesariamente
que ya estén implementadas o validadas.

### Autenticación y seguridad

- Inicio de sesión.
- Gestión de contraseñas.
- Cambio obligatorio de contraseña inicial.
- Autenticación mediante tokens.
- Gestión de roles y permisos.
- Control de acceso a las funcionalidades.
- Gestión de sesiones de autenticación.
- Asignación de un único rol por usuario.
- Creación de usuarios exclusivamente por el administrador.

### Gestión administrativa

- Gestión de usuarios.
- Gestión de clientes.
- Gestión de mensajeros.
- Activación y desactivación de usuarios.
- Control de disponibilidad de mensajeros.

### Gestión de domicilios

- Creación de domicilios.
- Consulta de domicilios.
- Asignación de mensajeros.
- Consulta de domicilios disponibles.
- Consulta de domicilios asignados.
- Actualización de estados.
- Historial de estados.
- Cancelación de domicilios.
- Finalización de domicilios.

### Gestión de evidencias

- Registro de evidencia fotográfica de recogida.
- Registro de evidencia fotográfica de entrega.
- Asociación de evidencias con el domicilio correspondiente.

### Funcionalidades complementarias

- Lista de espera de mensajeros.
- Consultas y reportes operativos básicos.

La lista de espera se desarrollará después de completar
las funcionalidades principales del sistema.

## 8. Límites del alcance actual

El alcance actual no contempla:

- Aplicación independiente para clientes.
- Inicio de sesión por parte de los clientes.
- Pagos electrónicos.
- Pasarelas de pago.
- Facturación electrónica.
- Seguimiento GPS en tiempo real.
- Optimización automática de rutas.

Estas funcionalidades no son necesarias para completar
la versión inicial del proyecto.

Su incorporación futura requerirá una evaluación y una
ampliación explícita del alcance.

## 9. Prioridades del proyecto

1. Completar las funcionalidades principales del backend.
2. Validar las funcionalidades mediante pruebas.
3. Integrar el backend con la aplicación web.
4. Integrar el backend con la aplicación móvil.
5. Validar el funcionamiento integral del sistema.
6. Completar las funcionalidades complementarias.
7. Preparar el despliegue del sistema.
8. Documentar y presentar el proyecto en el portafolio.

El orden detallado de implementación se mantiene en ROADMAP.md.

## 10. Filosofía de desarrollo

SendBox se desarrolla de manera incremental e iterativa.

Cada funcionalidad debe ser diseñada, implementada,
probada y validada antes de continuar con la siguiente.

El proyecto tiene un propósito funcional y educativo.

Por lo tanto, se debe priorizar tanto la construcción
del software como la comprensión de su funcionamiento.

Se debe evitar:

- Introducir complejidad innecesaria.
- Reconstruir funcionalidades que ya funcionan sin justificación.
- Modificar decisiones arquitectónicas sin evaluar su impacto.
- Incorporar funcionalidades que desvíen el objetivo principal.
- Considerar una funcionalidad terminada sin validarla.

## 11. Independencia de la inteligencia artificial

El conocimiento del proyecto debe permanecer dentro del
repositorio y no depender exclusivamente de una conversación,
cuenta, proveedor o modelo de inteligencia artificial.

La documentación debe permitir que cualquier asistente de IA
pueda comprender el proyecto y continuar su desarrollo,
siempre que tenga acceso a los archivos correspondientes.

Las decisiones técnicas, reglas de negocio, pruebas,
problemas conocidos y avances deben mantenerse actualizados
y versionados mediante Git.

## 12. Documentación relacionada

- ARCHITECTURE.md: arquitectura del sistema.
- DATABASE.md: estructura de la base de datos.
- BUSINESS_RULES.md: reglas de negocio.
- DECISIONS.md: decisiones técnicas y sus motivos.
- DEVELOPMENT_GUIDE.md: metodología de desarrollo.
- TESTING.md: infraestructura y estrategia de pruebas.
- ROADMAP.md: planificación del desarrollo.
- CURRENT_STATE.md: estado actual del proyecto.
- KNOWN_ISSUES.md: problemas conocidos.
- SESSION_LOG.md: historial de sesiones de desarrollo.
- AGENTS.md: instrucciones para los asistentes de IA.

## 13. Control de la documentación

Fecha de creación: 2026-12-09.

La información de este documento describe el contexto
general y el alcance del proyecto.

El estado real de implementación debe consultarse en
CURRENT_STATE.md y contrastarse con el código fuente
y los resultados de las pruebas.

En caso de encontrar contradicciones, se deben comunicar
antes de modificar el código o la documentación.
