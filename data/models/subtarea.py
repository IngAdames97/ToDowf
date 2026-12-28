
from datetime import datetime

from sqlalchemy import (
    String,
    Text,
    Integer,
    DateTime,
    ForeignKey,
    CheckConstraint,
    text
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class Subtarea(Base):

    # Nombre de la tabla
    __tablename__ = "subtareas"

    # Restricciones de integridad
    __table_args__ = (

        # Estados permitidos
        CheckConstraint(
            "estado IN ('Pendiente', 'En progreso', "
            "'Completada', 'Cancelada')",
            name="ck_subtarea_estado"
        ),

        # El orden no puede ser negativo
        CheckConstraint(
            "orden >= 0",
            name="ck_subtarea_orden"
        ),

        # Una subtarea completada debe tener fecha
        CheckConstraint(
            "estado != 'Completada' OR fecha_completada IS NOT NULL",
            name="ck_subtarea_fecha_completada"
        )
    )

    # Identificador único
    subtarea_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Tarea principal a la que pertenece
    tarea_id: Mapped[int] = mapped_column(
        ForeignKey("tareas.tarea_id", ondelete="CASCADE"),
        nullable=False
    )

    # Título de la subtarea
    titulo: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Descripción opcional
    descripcion: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Estado de la subtarea
    estado: Mapped[str] = mapped_column(
        String(15),
        server_default=text("'Pendiente'"),
        nullable=False
    )

    # Fecha de creación
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False
    )

    # Fecha de finalización
    fecha_completada: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    # Posición de la subtarea dentro de la tarea
    orden: Mapped[int] = mapped_column(
        Integer,
        server_default=text("0"),
        nullable=False
    )

    # Relación con la tarea principal
    tarea: Mapped["Tarea"] = relationship(
        back_populates="subtareas"
    )
