
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    String,
    text
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class Recordatorio(Base):

    __tablename__ = "recordatorios"

    # Identificador único del recordatorio
    recordatorio_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Tarea relacionada con el recordatorio
    tarea_id: Mapped[int] = mapped_column(
        ForeignKey("tareas.tarea_id", ondelete="CASCADE"),
        nullable=False
    )

    # Fecha y hora en que debe activarse el aviso
    fecha_hora: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    # Mensaje opcional que acompañará la notificación
    mensaje: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    # Estado actual del recordatorio
    estado: Mapped[str] = mapped_column(
        String(15),
        server_default=text("'Pendiente'"),
        nullable=False
    )

    # Fecha en que se registró el recordatorio
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False
    )

    # Fecha en que se envió la notificación
    fecha_enviado: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    # Restricciones de integridad
    __table_args__ = (
        CheckConstraint(
            "estado IN ('Pendiente', 'Enviado', 'Cancelado')",
            name="ck_recordatorio_estado"
        ),

        CheckConstraint(
            "estado != 'Enviado' OR fecha_enviado IS NOT NULL",
            name="ck_recordatorio_fecha_enviado"
        ),
    )

    # Relación con la tarea
    tarea: Mapped["Tarea"] = relationship(
        back_populates="recordatorios"
    )
