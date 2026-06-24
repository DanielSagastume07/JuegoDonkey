from ursina import Entity, color


class Viga(Entity):
    def __init__(self, x, y, ancho, angulo):
        super().__init__(
            model='cube',
            color=color.orange,
            scale=(ancho, 0.4, 1),
            position=(x, y, 0),
            rotation_z=angulo,
            collider='box'
        )


class Escalera(Entity):
    def __init__(self, x, y, alto):
        super().__init__(
            model='cube',
            color=color.green,
            scale=(0.5, alto, 0.8),
            position=(x, y, -0.1)
        )
        self.type = 'escalera'


def construir_nivel():
    # --- VIGAS (Idénticas a tu captura) ---
    Viga(0, -10, 18, 0)  # Nivel 1
    Viga(1, -6, 16, -2.5)  # Nivel 2
    Viga(-1, -2, 16, 2.5)  # Nivel 3
    Viga(1, 2, 16, -2.5)  # Nivel 4
    Viga(-1, 6, 16, 2.5)  # Nivel 5

    # --- CIMAS (Donkey Kong y Pauline) ---
    Viga(-4, 9.5, 10, 0)  # Nivel 6 (DK)
    Viga(1, 13, 6, 0)  # Nivel 7 (Pauline)

    # --- ESCALERAS (Alturas y centros corregidos milimétricamente) ---

    # Nivel 1 a 2 (Lado Derecho)
    Escalera(x=6, y=-8.1, alto=3.6)
    Escalera(x=3, y=-8.0, alto=3.8)

    # Nivel 2 a 3 (Lado Izquierdo)
    Escalera(x=-6, y=-4.1, alto=3.6)
    Escalera(x=-3, y=-4.0, alto=3.8)

    # Nivel 3 a 4 (Lado Derecho)
    Escalera(x=6, y=-0.1, alto=3.6)
    Escalera(x=3, y=0.0, alto=3.8)

    # Nivel 4 a 5 (Lado Izquierdo)
    Escalera(x=-6, y=3.9, alto=3.6)
    Escalera(x=-3, y=4.0, alto=3.8)

    # Nivel 5 a 6 (Hacia Donkey Kong)
    # Altura ajustada a 3.3 para que no atraviesen la viga de DK
    Escalera(x=-1, y=7.75, alto=3.3)
    Escalera(x=-3, y=7.8, alto=3.3)

    # Nivel 6 a 7 (Hacia Pauline)
    # Altura ajustada a 3.3 para conectar perfectamente ambas cimas
    Escalera(x=0, y=11.25, alto=3.3)
    Escalera(x=2.5, y=11.25, alto=3.3)