
from datetime import date, datetime

from sqlalchemy import (
    String,
    Text,
    Integer,
    Date,
    DateTime,
    ForeignKey,
    CheckConstraint,
    text
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class Tarea(Base):

    # Nombre de la tabla en SQLite
    __tablename__ = "tareas"

    # Restricciones de integridad de la tabla
    __table_args__ = (

        # Valores permitidos para la prioridad
        CheckConstraint(
            "prioridad IN ('Baja', 'Media', 'Alta', 'Urgente')",
            name="ck_tarea_prioridad"
        ),

        # Valores permitidos para el estado
        CheckConstraint(
            "estado IN ('Pendiente', 'En progreso', "
            "'Completada', 'Cancelada')",
            name="ck_tarea_estado"
        ),

        # El tiempo estimado no puede ser negativo
        CheckConstraint(
            "tiempo_estimado IS NULL OR tiempo_estimado >= 0",
            name="ck_tarea_tiempo_estimado"
        ),

        # La fecha de vencimiento no puede ser anterior
        # a la fecha de inicio
        CheckConstraint(
            "fecha_vencimiento IS NULL OR fecha_inicio IS NULL "
            "OR fecha_vencimiento >= fecha_inicio",
            name="ck_tarea_fechas"
        ),

        # Una tarea completada debe tener fecha de finalización
        CheckConstraint(
            "estado != 'Completada' OR fecha_completada IS NOT NULL",
            name="ck_tarea_fecha_completada"
        )
    )

    # Identificador único de la tarea
    tarea_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Usuario propietario de la tarea
    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.usuario_id", ondelete="CASCADE"),
        nullable=False
    )

    # Proyecto al que pertenece la tarea
    proyecto_id: Mapped[int | None] = mapped_column(
        ForeignKey("proyectos.proyecto_id", ondelete="SET NULL"),
        nullable=True
    )

    # Categoría de la tarea
    categoria_id: Mapped[int | None] = mapped_column(
        ForeignKey("categorias.categoria_id", ondelete="SET NULL"),
        nullable=True
    )

    # Título de la tarea
    titulo: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Descripción opcional
    descripcion: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Prioridad de la tarea
    prioridad: Mapped[str] = mapped_column(
        String(10),
        server_default=text("'Media'"),
        nullable=False
    )

    # Estado actual de la tarea
    estado: Mapped[str] = mapped_column(
        String(15),
        server_default=text("'Pendiente'"),
        nullable=False
    )

    # Fecha y hora de creación
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False
    )

    # Fecha en que comienza la tarea
    fecha_inicio: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    # Fecha límite para completar la tarea
    fecha_vencimiento: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    # Fecha y hora en que se completó
    fecha_completada: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    # Tiempo estimado expresado en minutos
    tiempo_estimado: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    # Relación con el usuario propietario
    usuario: Mapped["Usuario"] = relationship(
        back_populates="tareas"
    )

    # Relación con el proyecto
    proyecto: Mapped["Proyecto | None"] = relationship(
        back_populates="tareas"
    )

    # Relación con la categoría
    categoria: Mapped["Categoria | None"] = relationship(
        back_populates="tareas"
    )

    # Subtareas pertenecientes a esta tarea
    subtareas: Mapped[list["Subtarea"]] = relationship(
    back_populates="tarea",
        cascade="all, delete-orphan"
    )

    # Comentarios asociados a esta tarea
    comentarios: Mapped[list["Comentario"]] = relationship(
    back_populates="tarea",
        cascade="all, delete-orphan"
    )

    # Etiquetas asociadas a esta tarea
    etiquetas_asociadas: Mapped[list["TareaEtiqueta"]] = relationship(
    back_populates="tarea",
        cascade="all, delete-orphan"
    )

    # Recordatorios asociados a esta tarea
    recordatorios: Mapped[list["Recordatorio"]] = relationship(
        back_populates="tarea",
        cascade="all, delete-orphan"
    )

    # Archivos adjuntos asociados a esta tarea
    archivos_adjuntos: Mapped[list["ArchivoAdjunto"]] = relationship(
        back_populates="tarea",
        cascade="all, delete-orphan"
    )
