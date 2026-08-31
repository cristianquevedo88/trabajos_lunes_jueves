from schemas import PeticionNomina


LIMITE_HORAS_MENSUALES = 160
RECARGO_HORA_EXTRA = 0.25
PORCENTAJE_DEDUCCION_FIJO = 0.08
TOPE_AUXILIO_TRANSPORTE = 2_000_000
VALOR_AUXILIO_TRANSPORTE = 162_000


def calcular_nomina(peticion: PeticionNomina, empleados_db: dict) -> dict:
    """
    Calcula la nómina de todos los trabajadores incluidos en la petición,
    aplicando las reglas de horas extras, deducciones de ley y auxilio de
    transporte. Retorna el total a pagar por la empresa y el detalle por
    trabajador.
    """
    total_nomina_empresa = 0.0
    detalle_pagos = []

    for trabajador in peticion.trabajadores:
        empleado = empleados_db.get(trabajador.documento)

        if empleado is None:
        
            
            raise ValueError(
                f"Empleado con documento {trabajador.documento} no existe en EMPLEADOS_DB"
            )

        salario_hora = empleado["salario_hora"]
        horas_trabajadas = trabajador.horas_trabajadas

        
        salario_base = horas_trabajadas * salario_hora

        
    
        horas_extra = max(0, horas_trabajadas - LIMITE_HORAS_MENSUALES)
        recargo_horas_extra = horas_extra * salario_hora * RECARGO_HORA_EXTRA

        salario_con_extras = salario_base + recargo_horas_extra

        
        
        if trabajador.tipo_contrato == "FIJO":
            deduccion = salario_base * PORCENTAJE_DEDUCCION_FIJO
        else:
            deduccion = 0.0

        salario_despues_deduccion = salario_con_extras - deduccion

        

        if salario_despues_deduccion < TOPE_AUXILIO_TRANSPORTE:
            auxilio_transporte = VALOR_AUXILIO_TRANSPORTE
        else:
            auxilio_transporte = 0

        total_a_pagar = salario_despues_deduccion + auxilio_transporte

        
        total_nomina_empresa += total_a_pagar

        detalle_pagos.append(
            {
                "documento": trabajador.documento,
                "nombre": empleado["nombre"],
                "total_a_pagar": round(total_a_pagar, 2),
            }
        )

    return {
        "total_nomina_empresa": round(total_nomina_empresa, 2),
        "detalle_pagos": detalle_pagos,
    }
