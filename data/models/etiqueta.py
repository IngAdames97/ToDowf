
from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    Boolean,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    text
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class Etiqueta(Base):

    # Nombre de la tabla en SQLite
    __tablename__ = "etiquetas"

    # Restricciones de la tabla
    __table_args__ = (

        # Un usuario no puede repetir nombres de etiquetas
        UniqueConstraint(
            "usuario_id",
            "nombre",
            name="uq_etiqueta_usuario_nombre"
        ),
    )

    # Identificador único de la etiqueta
    etiqueta_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Usuario propietario de la etiqueta
    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.usuario_id", ondelete="CASCADE"),
        nullable=False
    )

    # Nombre de la etiqueta
    nombre: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Color hexadecimal opcional
    color: Mapped[str | None] = mapped_column(
        String(7),
        nullable=True
    )

    # Fecha automática de creación
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False
    )

    # Estado de la etiqueta
    activo: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    # Relación con el usuario propietario
    usuario: Mapped["Usuario"] = relationship(
        back_populates="etiquetas"
    )

    # Relación con las tareas asociadas a esta etiqueta
    tareas_asociadas: Mapped[list["TareaEtiqueta"]] = relationship(
        back_populates="etiqueta",
        cascade="all, delete-orphan"
    )
