from fastapi import APIRouter, HTTPException

from schemas import PeticionNomina
from services import calcular_nomina

router = APIRouter(prefix="/recursos-humanos", tags=["Recursos Humanos"])


EMPLEADOS_DB = {
    "1001": {"nombre": "Ana", "salario_hora": 15000},
    "1002": {"nombre": "Carlos", "salario_hora": 25000},
    "1003": {"nombre": "María", "salario_hora": 12000},
}


@router.post("/nomina")
def procesar_nomina(peticion: PeticionNomina):
    """
    Recibe el listado de trabajadores con sus horas trabajadas y tipo de
    contrato para un mes de liquidación, y retorna el total que debe pagar
    la empresa junto con el detalle de pago de cada trabajador.
    """
    
    documentos_no_encontrados = [
        trabajador.documento
        for trabajador in peticion.trabajadores
        if trabajador.documento not in EMPLEADOS_DB
    ]

    if documentos_no_encontrados:
        raise HTTPException(
            status_code=404,
            detail=f"Empleados no encontrados: {', '.join(documentos_no_encontrados)}",
        )

    resultado = calcular_nomina(peticion, EMPLEADOS_DB)

    return {
        "mes_liquidacion": peticion.mes_liquidacion,
        **resultado,
    }
