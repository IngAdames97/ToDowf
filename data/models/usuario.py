
from datetime import datetime

from sqlalchemy import String, Boolean, DateTime, text 
from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class Usuario(Base):

    # Nombre de la tabla en SQLite
    __tablename__ = "usuarios"

    # Identificador único del usuario
    usuario_id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    # Nombre de usuario: no puede repetirse
    nombre_usuario: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    # Correo electrónico: tampoco puede repetirse
    correo: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    # Aquí almacenaremos el hash de la contraseña,
    # nunca la contraseña original.
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Fecha y hora en que se registra el usuario
    fecha_registro: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP"),
        
    )

    # Permite activar o desactivar una cuenta
    activo: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    # Proyectos que pertenecen al usuario
    proyectos: Mapped[list["Proyecto"]] = relationship(
        back_populates="usuario"
    )

    # Categorías que pertenecen al usuario
    categorias: Mapped[list["Categoria"]] = relationship(
        back_populates="usuario"
    )

    # Etiquetas que pertenecen al usuario
    etiquetas: Mapped[list["Etiqueta"]] = relationship(
        back_populates="usuario"
    )

    # Tareas que pertenecen al usuario
    tareas: Mapped[list["Tarea"]] = relationship(
        back_populates="usuario"
        
    )

    # Comentarios que pertenecen al usuario

    comentarios: Mapped[list["Comentario"]] = relationship(
        back_populates="usuario"
    )

    # Sesiones que pertenecen al usuario
    sesiones: Mapped[list["Sesion"]] = relationship(
        back_populates="usuario",
        cascade="all, delete-orphan"
    )
    





