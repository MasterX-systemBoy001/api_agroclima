import math


class LecturaSensor:
    def __init__(self, identificador_lote, valor_temperatura, valor_humedad):
        if isinstance(valor_temperatura, bool) or isinstance(valor_humedad, bool):
            raise TypeError("Los valores del sensor deben ser numericos")

        self.identificador_lote = str(identificador_lote).strip()
        if not self.identificador_lote:
            raise ValueError("El identificador del lote no puede estar vacio")

        self.valor_temperatura = float(valor_temperatura)
        self.valor_humedad = float(valor_humedad)
        if not math.isfinite(self.valor_temperatura) or not math.isfinite(self.valor_humedad):
            raise ValueError("Los valores del sensor deben ser finitos")
        if not 0.0 <= self.valor_humedad <= 100.0:
            raise ValueError("La humedad debe estar entre 0 y 100")

        self.estado_conservacion = self.evaluar_cadena_frio()

    def evaluar_cadena_frio(self):
        if self.valor_temperatura > 6.0:
            return "ALERTA: RIESGO DE DESCOMPOSICION"
        elif self.valor_temperatura < 4.0:
            return "ALERTA: RIESGO DE CONGELAMIENTO"
        return "TEMPERATURA OPTIMA DE EXPORTACION"

    def convertir_a_diccionario(self):
        return {
            "identificador_lote": self.identificador_lote,
            "temperatura": self.valor_temperatura,
            "humedad": self.valor_humedad,
            "estado": self.estado_conservacion
        }