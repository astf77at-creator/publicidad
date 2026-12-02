"""Prompts por tipo de prenda para la API de imágenes.

ESTILO v2.1 (dic-2026): editorial urbano tipo campaña Zara / Massimo Dutti.
Modelo en la calle, luz natural de día nublado, arquitectura de piedra,
outfit completo en tonos neutros. TODAS las tomas a CUERPO COMPLETO (de la
cabeza a los pies). Una pose por imagen, 6 poses por producto, y la espalda
SIEMPRE entra en las 6.
"""

import random

# Fondos/locaciones urbanas. Se elige UNO al azar por cada generación (producto)
# y se usa igual en las 6 poses; así cada producto sale en un fondo distinto,
# pero las 6 fotos de un mismo producto comparten el mismo fondo (una sesión).
LOCACIONES = [
    "una banqueta amplia junto a muros de piedra clara y columnas de un edificio clásico",
    "una calle con fachadas de concreto claro y grandes ventanales con reflejos suaves",
    "la entrada de un edificio con arcos y escalones de piedra",
    "un pasillo exterior con columnas de concreto y muros encalados",
    "una plaza urbana con muros de ladrillo claro pintado y escalones de piedra",
    "una acera frente a un muro de piedra texturizada con una columna",
    "una callejuela adoquinada con paredes de piedra antigua y faroles",
    "la fachada de una tienda con grandes vitrinas y marco de concreto claro",
    "un portal con puertas de madera oscura y marco de cantera",
    "una terraza urbana con macetas grandes y muro de concreto claro",
]


def random_locacion() -> str:
    """Devuelve una locación al azar (una por generación)."""
    return random.choice(LOCACIONES)

REGLA_MAESTRA = (
    "Estilo: fotografía editorial de moda urbana tipo campaña de Zara o Massimo "
    "Dutti. La modelo está en la locación urbana indicada para esta sesión, con "
    "el fondo suavemente desenfocado (poca profundidad de campo). Luz natural de "
    "día nublado, suave y pareja, sin "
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
    "ni colores fuertes en las piezas de acompañamiento. "
    "REGLA DE CALZADO: si la prenda es un jean o pantalón de mezclilla (denim), o "
    "el pantalón de acompañamiento es de mezclilla, el calzado debe ser SIEMPRE "
    "tenis (zapatillas) blancos limpios, no calzado de piel."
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
# TODO a CUERPO COMPLETO (cabeza a pies). El orden importa: la PWA toma las
# primeras N (POSES_POR_PRODUCTO, hoy 6).
CUERPO_COMPLETO = (
    "Plano entero a CUERPO COMPLETO: de la cabeza a los pies, con la modelo "
    "ENTERA dentro del cuadro (sin cortar cabeza ni pies) y la prenda bien "
    "visible y nítida."
)

TIPOS: dict[str, dict] = {
    "superior": {
        "label": "Superior (blusa, camisa, top, sweater, chamarra corta)",
        "encuadre": CUERPO_COMPLETO,
        "poses": [
            "de pie, frontal, cuerpo completo, con las manos en los bolsillos del pantalón y la mirada hacia un lado",
            "caminando hacia la cámara por la banqueta, cuerpo completo, paso natural",
            "de pie, tres cuartos, cuerpo completo, con una mano tocando el cuello o el cabello",
            "de espaldas, cuerpo completo, girando un poco la cabeza por encima del hombro, mostrando el corte trasero",
            "de perfil, cuerpo completo, recargada ligeramente en una columna de piedra",
            "de pie, cuerpo completo, pose relajada con el peso en una pierna, mirando a lo lejos",
        ],
    },
    "inferior": {
        "label": "Inferior (pantalón, jean, falda, short)",
        "encuadre": CUERPO_COMPLETO,
        "poses": [
            "caminando hacia la cámara por la banqueta, cuerpo completo",
            "de pie, tres cuartos, cuerpo completo, con una mano en el bolsillo",
            "de perfil, cuerpo completo, mostrando la caída de la prenda",
            "de espaldas, cuerpo completo, mostrando el ajuste y los bolsillos traseros",
            "sentada en un escalón de piedra, cuerpo completo, mostrando la caída sobre la pierna",
            "de pie, cuerpo completo, pose relajada mirando a lo lejos",
        ],
    },
    "completo": {
        "label": "Abrigo, blazer, vestido, mono, conjunto",
        "encuadre": CUERPO_COMPLETO,
        "poses": [
            "de pie, frontal, cuerpo completo, ligeramente girada, con las manos en los bolsillos",
            "caminando por la banqueta, cuerpo completo, con movimiento natural de la tela",
            "de pie, tres cuartos, cuerpo completo, mirando a lo lejos",
            "de espaldas, cuerpo completo, girando la cabeza por encima del hombro, mostrando el corte trasero",
            "de perfil, cuerpo completo, junto a una columna de piedra",
            "de pie, cuerpo completo, pose relajada con una mano en el bolsillo",
        ],
    },
    "calzado": {
        "label": "Calzado (zapatos, botas, sandalias, tenis)",
        "encuadre": (
            CUERPO_COMPLETO + " El CALZADO debe verse grande, claro y nítido."
        ),
        "poses": [
            "de pie, frontal, cuerpo completo, con el calzado bien visible",
            "caminando hacia la cámara por la banqueta, cuerpo completo",
            "de perfil, cuerpo completo, mostrando la silueta del calzado",
            "de espaldas, cuerpo completo, girando la cabeza por encima del hombro",
            "de pie, cuerpo completo, recargada en una columna, un pie adelantado",
            "de pie, cuerpo completo, pose relajada mirando a lo lejos",
        ],
    },
    "accesorio": {
        "label": "Accesorio (bolso, cinturón, gafas, joyería)",
        "encuadre": (
            CUERPO_COMPLETO + " El ACCESORIO debe verse puesto, claro y nítido."
        ),
        "poses": [
            "de pie, frontal, cuerpo completo, con el accesorio puesto y visible",
            "caminando por la banqueta, cuerpo completo, con el accesorio visible",
            "de pie, tres cuartos, cuerpo completo",
            "de espaldas, cuerpo completo, girando la cabeza por encima del hombro",
            "de perfil, cuerpo completo, junto a una columna de piedra",
            "de pie, cuerpo completo, pose relajada mirando a lo lejos",
        ],
    },
}


def build_prompt(tipo: str, descripcion: str, pose: str, anchor: bool = False,
                 locacion: str | None = None) -> str:
    cfg = TIPOS.get(tipo, TIPOS["completo"])
    extra = (" " + ANCLA) if anchor else ""
    loc = locacion or LOCACIONES[0]
    loc_txt = f"La locación de ESTA sesión es: {loc}. "
    return (
        f"Usa las imágenes subidas ÚNICAMENTE como referencia de la prenda (frente y "
        f"trasero): {descripcion}. "
        f"Genera UNA imagen en esta pose: {pose}. "
        f"Reproduce la prenda con fidelidad total en color, patrón, textura, proporción "
        f"y detalles. {cfg['encuadre']} {loc_txt}{REGLA_MAESTRA} {STYLING} {CONSISTENCIA} "
        f"{DECORO}{extra}"
    )


def poses_for(tipo: str, n: int) -> list[str]:
    poses = TIPOS.get(tipo, TIPOS["completo"])["poses"]
    return (poses * ((n // len(poses)) + 1))[:n]
