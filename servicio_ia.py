import os

from google import genai


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):

    """Consulta a la API de Gemini para obtener una accion correctiva en campo."""

    clave_api = os.environ.get("GEMINI_API_KEY")

    if not clave_api:
        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."

    try:
        cliente_ia = genai.Client(api_key=clave_api)

        prompt = (
            "Actua como un ingeniero agronomo especialista en exportacion de arandanos en Lambayeque, Peru. "
            f"Una camara frigorifica reporta: Lote={lote}, Temperatura={temperatura}°C, "
            f"Humedad={humedad}%, Estado={estado_alerta}. "
            f"Redacta en maximo 2 oraciones cortas una recomendacion tecnica inmediata para el operario."
        )

        respuesta = cliente_ia.models.generate_content(
            model=os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite"),
            contents=prompt
        )
        texto = getattr(respuesta, "text", None)
        if not texto or not texto.strip():
            return "El servicio de IA no devolvio una recomendacion."
        return texto.strip()

    except Exception as error:
        return f"No se pudo conectar con el servicio de IA: {type(error).__name__}"

