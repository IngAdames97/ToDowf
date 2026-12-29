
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


class ArchivoAdjunto(Base):

    __tablename__ = "archivos_adjuntos"

    # Identificador único del archivo
    archivo_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Tarea a la que pertenece el archivo
    tarea_id: Mapped[int] = mapped_column(
        ForeignKey("tareas.tarea_id", ondelete="CASCADE"),
        nullable=False
    )

    # Nombre original del archivo
    nombre_archivo: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Ruta donde se almacena físicamente el archivo
    ruta_archivo: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
        unique=True
    )

    # Extensión del archivo
    extension: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    # Tamaño del archivo expresado en bytes
    tamano: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # Fecha en que se adjuntó el archivo
    fecha_subida: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False
    )

    # Restricciones de integridad
    __table_args__ = (
        CheckConstraint(
            "tamano >= 0",
            name="ck_archivo_tamano"
        ),

        CheckConstraint(
            "length(trim(nombre_archivo)) > 0",
            name="ck_archivo_nombre"
        ),

        CheckConstraint(
            "length(trim(ruta_archivo)) > 0",
            name="ck_archivo_ruta"
        ),
    )

    # Relación con la tarea
    tarea: Mapped["Tarea"] = relationship(
        back_populates="archivos_adjuntos"
    )
