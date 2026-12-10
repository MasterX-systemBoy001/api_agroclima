from modelo_sensor import LecturaSensor

def ejecutar_pruebas_unitarias():
    lectura_optima = LecturaSensor("LOTE-01", 5.2, 85.0)
    assert lectura_optima.estado_conservacion == "TEMPERATURA OPTIMA DE EXPORTACION", "Error en rango optimo"

    lectura_calor = LecturaSensor("LOTE-02", 9.1, 78.0)
    assert lectura_calor.estado_conservacion == "ALERTA: RIESGO DE DESCOMPOSICION", "Error alerta calor"

    lectura_frio = LecturaSensor("LOTE-03", 2.0, 80.0)
    assert lectura_frio.estado_conservacion == "ALERTA: RIESGO DE CONGELAMIENTO", "Error alerta congelamiento"

    print("==================================================")
    print(">>> TODAS LAS PRUEBAS UNITARIAS PASARON EXITOSAMENTE <<<")
    print("==================================================")

if __name__ == "__main__":
    ejecutar_pruebas_unitarias()