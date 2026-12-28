
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    Text,
    text
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class Comentario(Base):

    __tablename__ = "comentarios"

    # Identificador único del comentario
    comentario_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Tarea a la que pertenece el comentario
    tarea_id: Mapped[int] = mapped_column(
        ForeignKey("tareas.tarea_id", ondelete="CASCADE"),
        nullable=False
    )

    # Usuario que escribió el comentario
    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.usuario_id", ondelete="CASCADE"),
        nullable=False
    )

    # Contenido del comentario
    contenido: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Fecha en que se creó el comentario
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False
    )

    # Fecha de la última edición
    fecha_edicion: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    # Evita comentarios vacíos o compuestos únicamente por espacios
    __table_args__ = (
        CheckConstraint(
            "length(trim(contenido)) > 0",
            name="ck_comentario_contenido"
        ),
    )

    # Relación con la tarea
    tarea: Mapped["Tarea"] = relationship(
        back_populates="comentarios"
    )

    # Relación con el usuario autor
    usuario: Mapped["Usuario"] = relationship(
        back_populates="comentarios"
    )
