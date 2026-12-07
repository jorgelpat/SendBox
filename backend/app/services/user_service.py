from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.core.security import generate_temporary_password, hash_password, verify_password
from app.models import User, UserProfile, Role, UserRole, Courier
from app.schemas.user import UserCreate
from app.schemas.user_profile import UserProfileUpdate
from app.services.assignment_service import count_active_shipments



class DocumentoDuplicadoError(Exception):
    pass

class CorreoDuplicadoError(Exception):
    pass

class RolNoEncontradoError(Exception):
    pass

class UsuarioNoEncontradoError(Exception):
    pass

class DatosInvalidosError(Exception):
    pass

class AutodesactivacionError(Exception):
    pass

class DomiciliosActivosError(Exception):
    pass

class AutorrestablecimientoError(Exception):
    pass

class ContrasenaAdministradorIncorrectaError(Exception):
    pass

class SesionAdministradorInvalidaError(Exception):
    pass


def create_user(db: Session, data: UserCreate) -> tuple[User, str]:

    # Comprobar si el documento ya existe
    consulta = select(UserProfile.id).where(
        UserProfile.numero_documento == data.profile.numero_documento
    )

    if db.scalar(consulta) is not None:
        raise DocumentoDuplicadoError(
            "El número de documento ya está registrado"
        )

    # verificar si el correo ya está regisntrado
    consulta_correo = select(UserProfile.id).where(
        func.lower(func.trim(UserProfile.correo)) == data.profile.correo
    )

    if db.scalar(consulta_correo) is not None:
        raise CorreoDuplicadoError(
            "El correo electrónico ya está registrado"
        )

    # Buscar el rol solicitado
    consulta_rol = select(Role).where(
        Role.name == data.role
    )
    role = db.scalar(consulta_rol)

    if role is None:
        raise RolNoEncontradoError(
            f"El rol {data.role} no está registrado"
        )

    # Generar contraseña temporal segura
    temporary_password = generate_temporary_password()
    hashed_password = hash_password(temporary_password)

    # Crear perfil
    profile = UserProfile(
        **data.profile.model_dump()
    )

    db.add(profile)
    db.flush()

    # Crear usuario con identificador interno único
    user = User(
        user_profile_id=profile.id,
        username=f"usr_{profile.id}",
        password_hash=hashed_password,
        active=True,
        must_change_password=True
    )

    db.add(user)
    db.flush()

    # Asociar usuario con rol
    user_role = UserRole(
        user_id=user.id,
        role_id=role.id
    )

    db.add(user_role)
    db.flush()

    return user, temporary_password


def update_user(
    db: Session,
    user_id: int,
    data: UserProfileUpdate,
    current_user: User
) -> User:

    # Guardar datos originales del administrador
    administrador_id = current_user.id
    version_original = current_user.token_version

    # Buscar y bloquear ambos usuarios
    consulta = (
        select(User)
        .where(
            User.id.in_([administrador_id, user_id])
        )
        .order_by(User.id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )

    usuarios = {
        usuario.id: usuario
        for usuario in db.scalars(consulta).all()
    }

    administrador = usuarios.get(administrador_id)
    user = usuarios.get(user_id)

    # Verificar nuevamente la sesión del administrador
    if (
        administrador is None
        or not administrador.active
        or administrador.token_version != version_original
        or administrador.must_change_password
    ):
        raise SesionAdministradorInvalidaError(
            "La sesión del administrador ya no es válida"
        )

    # Verificar existencia del usuario
    if user is None:
        raise UsuarioNoEncontradoError(
            "El usuario no existe"
        )

    # Buscar y bloquear el perfil asociado
    consulta_profile = (
        select(UserProfile)
        .where(UserProfile.id == user.user_profile_id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )

    profile = db.scalar(consulta_profile)

    if profile is None:
        raise UsuarioNoEncontradoError(
            "El usuario no tiene un perfil asociado"
        )

    # Obtener únicamente los campos enviados
    cambios = data.model_dump(exclude_unset=True)

    # Indicador de revocación de sesiones
    revocar_sesiones = False

    # Validar campos obligatorios
    for campo in ("nombre", "numero_documento"):

        if campo in cambios:
            valor = cambios[campo]

            if valor is None or not valor.strip():
                raise DatosInvalidosError(
                    f"El campo {campo} no puede estar vacío"
                )

            cambios[campo] = valor.strip()

    # Validar documento duplicado
    if "numero_documento" in cambios:

        consulta = select(UserProfile.id).where(
            UserProfile.numero_documento == cambios["numero_documento"],
            UserProfile.id != profile.id
        )

        if db.scalar(consulta) is not None:
            raise DocumentoDuplicadoError(
                "El número de documento ya está registrado"
            )

        # Detectar cambio real de documento
        if cambios["numero_documento"] != profile.numero_documento:
            revocar_sesiones = True

    # Validar correo duplicado
    if "correo" in cambios:

        consulta_correo = select(UserProfile.id).where(
            func.lower(func.trim(UserProfile.correo)) == cambios["correo"],
            UserProfile.id != profile.id
        )

        if db.scalar(consulta_correo) is not None:
            raise CorreoDuplicadoError(
                "El correo electrónico ya está registrado"
            )

        # Detectar cambio real de correo
        if cambios["correo"] != profile.correo.strip().lower():
            profile.email_verified = False
            revocar_sesiones = True

    # Actualizar los campos del perfil
    for campo, valor in cambios.items():
        setattr(profile, campo, valor)

    # Revocar sesiones si cambiaron datos sensibles
    if revocar_sesiones:
        user.token_version += 1

    db.flush()

    return user


def update_user_status(
    db: Session,
    user_id: int,
    active: bool,
    current_user: User
) -> User:

    # Guardar datos originales del administrador
    administrador_id = current_user.id
    version_original = current_user.token_version

    # Buscar y bloquear ambos usuarios en orden ascendente
    consulta = (
        select(User)
        .where(
            User.id.in_([administrador_id, user_id])
        )
        .order_by(User.id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )

    usuarios = {
        usuario.id: usuario
        for usuario in db.scalars(consulta).all()
    }

    administrador = usuarios.get(administrador_id)
    user = usuarios.get(user_id)

    # Verificar nuevamente la sesión del administrador
    if (
        administrador is None
        or not administrador.active
        or administrador.token_version != version_original
        or administrador.must_change_password
    ):
        raise SesionAdministradorInvalidaError(
            "La sesión del administrador ya no es válida"
        )

    # Verificar existencia del usuario objetivo
    if user is None:
        raise UsuarioNoEncontradoError(
            "El usuario no existe"
        )

    if not active:

        if user.id == administrador_id:
            raise AutodesactivacionError(
                "No puede desactivar su propia cuenta"
            )

        consulta_courier = (
            select(Courier)
            .where(Courier.user_id == user.id)
            .with_for_update()
            .execution_options(populate_existing=True)
        )

        courier = db.scalar(consulta_courier)

        if courier is not None:

            domicilios_activos = count_active_shipments(
                db,
                courier.id
            )

            if domicilios_activos > 0:
                raise DomiciliosActivosError(
                    f"El mensajero tiene {domicilios_activos} "
                    "domicilio(s) activo(s). Debe inhabilitarlo "
                    "operativamente y finalizar o reasignar "
                    "sus servicios pendientes."
                )

            courier.active = False

        # Revocar sesiones únicamente al desactivar
        # una cuenta que estaba activa
        if user.active:
            user.token_version += 1

    user.active = active

    db.flush()

    return user


def reset_user_password(
    db: Session,
    user_id: int,
    current_user: User,
    current_password: str
) -> tuple[User, str]:

    # Guardar datos originales del administrador
    administrador_id = current_user.id
    version_original = current_user.token_version

    # Buscar y bloquear ambos usuarios en orden ascendente
    consulta = (
        select(User)
        .where(
            User.id.in_([administrador_id, user_id])
        )
        .order_by(User.id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )

    usuarios = {
        usuario.id: usuario
        for usuario in db.scalars(consulta).all()
    }

    # Recuperar administrador y usuario objetivo
    administrador = usuarios.get(administrador_id)
    user = usuarios.get(user_id)

    # Verificar estado y versión del administrador
    if (
        administrador is None
        or not administrador.active
        or administrador.token_version != version_original
    ):
        raise SesionAdministradorInvalidaError(
            "La sesión del administrador ya no es válida"
        )

    # Verificar cambio obligatorio de contraseña
    if administrador.must_change_password:
        raise SesionAdministradorInvalidaError(
            "La sesión del administrador ya no es válida"
        )

    # Verificar contraseña del administrador
    if not verify_password(
        current_password,
        administrador.password_hash
    ):
        raise ContrasenaAdministradorIncorrectaError(
            "La contraseña del administrador es incorrecta"
        )

    # Verificar existencia del usuario objetivo
    if user is None:
        raise UsuarioNoEncontradoError(
            "El usuario no existe"
        )

    # Impedir el autorrestablecimiento
    if user.id == administrador.id:
        raise AutorrestablecimientoError(
            "No puede restablecer su propia contraseña. "
            "Debe utilizar la opción de cambiar contraseña."
        )

    # Generar contraseña temporal
    temporary_password = generate_temporary_password()

    # Actualizar credenciales
    user.password_hash = hash_password(temporary_password)
    user.must_change_password = True
    user.token_version += 1

    db.flush()

    return user, temporary_password

