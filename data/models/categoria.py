
from datetime import datetime

from sqlalchemy import (
    String,
    Text,
    Integer,
    Boolean,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    text
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class Categoria(Base):

    # Nombre de la tabla en SQLite
    __tablename__ = "categorias"

    # Restricciones de la tabla
    __table_args__ = (

        # Un usuario no puede repetir nombres de categorías
        UniqueConstraint(
            "usuario_id",
            "nombre",
            name="uq_categoria_usuario_nombre"
        ),
    )

    # Identificador único de la categoría
    categoria_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Usuario propietario de la categoría
    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.usuario_id", ondelete="CASCADE"),
        nullable=False
    )

    # Nombre de la categoría
    nombre: Mapped[str] = mapped_column(
        String(80),
        nullable=False
    )

    # Descripción opcional
    descripcion: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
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

    # Estado de la categoría
    activo: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    # Relación con el usuario propietario
    usuario: Mapped["Usuario"] = relationship(
        back_populates="categorias"
    )

    # Tareas asociadas a la categoría
    tareas: Mapped[list["Tarea"]] = relationship(
        back_populates="categoria"
    )
