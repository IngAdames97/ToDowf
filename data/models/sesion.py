
from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    String,
    text
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class Sesion(Base):

    __tablename__ = "sesiones"

    # Identificador único de la sesión
    sesion_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Usuario propietario de la sesión
    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.usuario_id", ondelete="CASCADE"),
        nullable=False
    )

    # Identificador aleatorio de la sesión
    # Más adelante almacenaremos su hash
    token: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True
    )

    # Fecha y hora de inicio
    fecha_inicio: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False
    )

    # Fecha y hora de expiración
    fecha_expiracion: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    # Fecha y hora de cierre
    fecha_cierre: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    # Estado de la sesión
    activa: Mapped[bool] = mapped_column(
        Boolean,
        server_default=text("1"),
        nullable=False
    )

    # Restricciones de integridad
    __table_args__ = (
        CheckConstraint(
            "fecha_expiracion > fecha_inicio",
            name="ck_sesion_expiracion"
        ),

        CheckConstraint(
            "activa = 0 OR fecha_cierre IS NULL",
            name="ck_sesion_cierre"
        ),
    )

    # Relación con el usuario
    usuario: Mapped["Usuario"] = relationship(
        back_populates="sesiones"
    )
