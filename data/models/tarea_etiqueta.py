
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from data.database.database import Base


class TareaEtiqueta(Base):

    __tablename__ = "tarea_etiquetas"

    # Identificador de la tarea
    tarea_id: Mapped[int] = mapped_column(
        ForeignKey("tareas.tarea_id", ondelete="CASCADE"),
        primary_key=True
    )

    # Identificador de la etiqueta
    etiqueta_id: Mapped[int] = mapped_column(
        ForeignKey("etiquetas.etiqueta_id", ondelete="CASCADE"),
        primary_key=True
    )

    # Relación con la tarea
    tarea: Mapped["Tarea"] = relationship(
        back_populates="etiquetas_asociadas"
    )

    # Relación con la etiqueta
    etiqueta: Mapped["Etiqueta"] = relationship(
    back_populates="tareas_asociadas"
    )
