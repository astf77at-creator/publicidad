"""Prompts por tipo de prenda para la API de imágenes.

ESTILO v2 (dic-2026): editorial urbano tipo campaña Zara / Massimo Dutti.
Modelo en la calle, luz natural de día nublado, arquitectura de piedra,
outfit completo en tonos neutros. Una pose por imagen, 6 poses por producto,
y la espalda SIEMPRE entra en las 6.
"""

REGLA_MAESTRA = (
    "Estilo: fotografía editorial de moda urbana tipo campaña de Zara o Massimo "
    "Dutti. La modelo está en una banqueta amplia de la ciudad, junto a columnas "
    "y muros de piedra o concreto claro, con el fondo suavemente desenfocado "
    "(poca profundidad de campo). Luz natural de día nublado, suave y pareja, sin "
    "sombras duras. Paleta neutra y cálida: beige, gris piedra, café, crema; "
    "colores apagados y naturales, nada saturado. Modelo joven, delgada, de "
    "belleza natural, maquillaje mínimo, cabello suelto con movimiento natural, "
    "expresión serena y segura, sin sonrisa forzada; el rostro se ve completo y "
    "natural. La prenda es la protagonista: nítida, bien iluminada, con su textura, "
    "costuras, botones y cierres visibles. Fotografía realista, no ilustración. "
    "No agregues texto, marcas de agua, logotipos, marcos ni elementos gráficos."
)

# El outfit completo que acompaña a la prenda: piezas neutras que NO compiten.
STYLING = (
    "Styling: completa el outfit con piezas neutras y sobrias que no compitan con "
    "la prenda: pantalón de vestir recto en café o gris oscuro, o jeans rectos de "
    "lavado medio si la prenda es una parte superior; blusa o top liso en crema o "
    "blanco si la prenda es una parte inferior; calzado de piel sencillo; y, si "
    "encaja, una bolsa pequeña de piel en tono taupe al hombro. Nada de estampados "
    "ni colores fuertes en las piezas de acompañamiento."
)

# Uniformidad: las 6 imágenes del mismo producto deben verse como UNA sola sesión.
CONSISTENCIA = (
    "MUY IMPORTANTE — uniformidad de sesión: la imagen debe verse como parte de "
    "una sola sesión de fotos, con la MISMA modelo (mismo rostro, peinado, tono "
    "de piel y maquillaje), el MISMO outfit de acompañamiento, el MISMO calzado, "
    "la MISMA locación urbana y la MISMA luz que el resto de la serie. Respeta "
    "EXACTAMENTE el color, el tono y el estampado de la prenda de la referencia; "
    "no los cambies, no los avives ni inventes detalles que no estén en las fotos."
)

# Se añade cuando se pasa una imagen ANCLA (la primera pose ya generada).
ANCLA = (
    "La última imagen de referencia es una toma PREVIA de esta misma sesión: "
    "replica idénticamente a esa misma modelo, su outfit, su calzado, la locación "
    "y la luz; lo único que cambia es la pose y el encuadre indicado."
)

# Contexto de decoro para evitar falsos positivos de moderación.
DECORO = (
    "Contexto: es una fotografía de catálogo de MODA COMERCIAL para una tienda "
    "de ropa (e-commerce), totalmente decorosa, profesional y NO sugerente. La "
    "modelo lleva la prenda de forma apropiada y con cobertura adecuada. Si la "
    "prenda es un body, maillot, traje de baño u otra prenda ajustada de una "
    "pieza, estilízala como TOP combinándola con pantalón de tiro alto, como un "
    "conjunto de calle. No generes ropa interior, desnudos ni contenido "
    "sugerente: es una imagen de producto de moda apta para catálogo."
)

# Refuerzo que se añade al REINTENTAR una pose que OpenAI rechazó por moderación.
# (Lo usa main.py en el reintento anti-moderación; es obligatorio conservarlo.)
REFUERZO_SEGURO = (
    "IMAGEN DE CATÁLOGO ABSOLUTAMENTE RECATADA Y NO SUGERENTE: postura de pie, "
    "natural, sobria y profesional; sin poses insinuantes, sin enfatizar glúteos, "
    "caderas ni entrepierna, sin primeros planos del cuerpo. Encuadre neutro que "
    "solo muestra la prenda como producto. Apta para una tienda online familiar."
)

# Para cada tipo: el encuadre base + exactamente 6 poses (una imagen por pose).
# El orden importa: la PWA toma las primeras N (POSES_POR_PRODUCTO, hoy 6).
TIPOS: dict[str, dict] = {
    "superior": {
        "label": "Superior (blusa, camisa, top, sweater, chamarra corta)",
        "encuadre": (
            "Plano americano: de la cabeza a media pierna o a las rodillas, con la "
            "prenda grande en el cuadro y el outfit completo visible."
        ),
        "poses": [
            "de pie, ligeramente girada, con las manos en los bolsillos del pantalón y la mirada hacia un lado, fuera de cámara",
            "caminando hacia la cámara por la banqueta, paso natural",
            "tres cuartos, mirando a lo lejos, con una mano tocando el cuello o el cabello",
            "de espaldas, girando un poco la cabeza por encima del hombro, mostrando el corte trasero de la prenda",
            "de perfil, recargada ligeramente en una columna de piedra",
            "plano medio cerrado de pecho a cadera, sin cortar la prenda, mostrando de cerca la tela, costuras, botones o cierre",
        ],
    },
    "inferior": {
        "label": "Inferior (pantalón, jean, falda, short)",
        "encuadre": (
            "Plano entero: de la cabeza a los pies, con la prenda inferior grande "
            "y nítida; en los detalles, de la cintura a los pies."
        ),
        "poses": [
            "caminando hacia la cámara por la banqueta, cuerpo completo",
            "de pie, tres cuartos, con una mano en el bolsillo",
            "de perfil, mostrando la caída de la prenda",
            "de espaldas, mostrando el ajuste y los bolsillos traseros",
            "sentada en un escalón de piedra, mostrando la caída sobre la pierna",
            "detalle de la cintura a los pies, mostrando la tela, la pretina y el bajo sobre el calzado",
        ],
    },
    "completo": {
        "label": "Abrigo, blazer, vestido, mono, conjunto",
        "encuadre": (
            "Plano medio-largo: de la cabeza hasta justo debajo del bajo de la "
            "prenda; la prenda domina el cuadro."
        ),
        "poses": [
            "de pie, frontal, ligeramente girada, con las manos en los bolsillos",
            "caminando por la banqueta con movimiento natural de la tela",
            "tres cuartos, mirando a lo lejos",
            "de espaldas, girando la cabeza por encima del hombro, mostrando el corte trasero",
            "de perfil, junto a una columna de piedra",
            "detalle cerrado de cuello, solapa o escote, mostrando la tela y los acabados",
        ],
    },
    "calzado": {
        "label": "Calzado (zapatos, botas, sandalias, tenis)",
        "encuadre": (
            "Plano cerrado de pies y tobillos, de la rodilla hacia abajo, sobre la "
            "banqueta de piedra, con el calzado grande y nítido."
        ),
        "poses": [
            "de pie, pies juntos de frente",
            "dando un paso sobre la banqueta",
            "de perfil, mostrando la silueta del calzado",
            "vista trasera del talón",
            "pies cruzados recargada en una columna",
            "detalle cenital desde arriba",
        ],
    },
    "accesorio": {
        "label": "Accesorio (bolso, cinturón, gafas, joyería)",
        "encuadre": (
            "Plano de detalle o plano medio con el accesorio grande y nítido; el "
            "outfit urbano solo como apoyo."
        ),
        "poses": [
            "llevado puesto en plano medio, de pie en la banqueta",
            "caminando con el accesorio visible",
            "detalle frontal cerrado",
            "en la mano, plano cerrado",
            "vista trasera o del cierre/broche",
            "primerísimo plano de textura y material",
        ],
    },
}


def build_prompt(tipo: str, descripcion: str, pose: str, anchor: bool = False) -> str:
    cfg = TIPOS.get(tipo, TIPOS["completo"])
    extra = (" " + ANCLA) if anchor else ""
    return (
        f"Usa las imágenes subidas ÚNICAMENTE como referencia de la prenda (frente y "
        f"trasero): {descripcion}. "
        f"Genera UNA imagen en esta pose: {pose}. "
        f"Reproduce la prenda con fidelidad total en color, patrón, textura, proporción "
        f"y detalles. {cfg['encuadre']} {REGLA_MAESTRA} {STYLING} {CONSISTENCIA} "
        f"{DECORO}{extra}"
    )


def poses_for(tipo: str, n: int) -> list[str]:
    poses = TIPOS.get(tipo, TIPOS["completo"])["poses"]
    return (poses * ((n // len(poses)) + 1))[:n]
