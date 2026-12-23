
from datetime import date, datetime

from sqlalchemy import (
    String,
    Text,
    Integer,
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    text
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class Proyecto(Base):

    # Nombre de la tabla en SQLite
    __tablename__ = "proyectos"

    # Restricciones de la tabla
    __table_args__ = (

        # Un usuario no puede repetir nombres de proyectos
        UniqueConstraint(
            "usuario_id",
            "nombre",
            name="uq_proyecto_usuario_nombre"
        ),

        # La fecha final no puede ser anterior a la inicial
        CheckConstraint(
            "fecha_fin IS NULL OR fecha_inicio IS NULL "
            "OR fecha_fin >= fecha_inicio",
            name="ck_proyecto_fechas"
        )
    )

    # Identificador único del proyecto
    proyecto_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Usuario propietario del proyecto
    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.usuario_id", ondelete="CASCADE"),
        nullable=False
    )

    # Nombre del proyecto
    nombre: Mapped[str] = mapped_column(
        String(120),
        nullable=False
    )

    # Descripción opcional
    descripcion: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Fecha de inicio
    fecha_inicio: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    # Fecha de finalización
    fecha_fin: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    # Fecha automática de creación
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False
    )

    # Estado del proyecto
    activo: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    # Relación con el usuario propietario
    usuario: Mapped["Usuario"] = relationship(
        back_populates="proyectos"
    )

    # Tareas asociadas al proyecto
    tareas: Mapped[list["Tarea"]] = relationship(
        back_populates="proyecto"
    )
