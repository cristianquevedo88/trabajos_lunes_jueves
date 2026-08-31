from typing import List, Literal

from pydantic import BaseModel, Field


class ReporteTiempo(BaseModel):
    """Reporte de tiempo laborado por un trabajador en el periodo a liquidar."""

    documento: str = Field(..., description="Número de documento del trabajador")
    horas_trabajadas: int = Field(..., ge=0, description="Horas trabajadas en el mes")
    tipo_contrato: Literal["FIJO", "PRESTACION"] = Field(
        ..., description="Tipo de contrato: FIJO o PRESTACION"
    )


class PeticionNomina(BaseModel):
    """Petición para liquidar la nómina de un mes."""

    mes_liquidacion: str = Field(..., description="Mes que se está liquidando, ej. 'Agosto 2026'")
    trabajadores: List[ReporteTiempo] = Field(
        ..., description="Lista de reportes de tiempo de los trabajadores a liquidar"
    )
