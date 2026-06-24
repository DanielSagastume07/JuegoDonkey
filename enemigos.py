from ursina import Entity, color, time, raycast, destroy


class Barril(Entity):
    def __init__(self, posicion):
        super().__init__(
            model='sphere',
            color=color.white,
            scale=(0.6, 0.6, 0.6),
            position=posicion
        )
        self.velocidad_x = 4.0
        self.velocidad_y = 0
        self.gravedad = 20
        # IMPORTANTE: Arranca hacia la derecha para caer en la zona alta de la rampa
        self.direccion = 1
        self.type = 'barril'
        self.en_suelo = False

    def update(self):
        # 1. Aplicar Gravedad
        self.velocidad_y -= self.gravedad * time.dt

        # 2. Detección predictiva de piso
        origen_rayo = self.position + (0, 0.2, 0)
        distancia_rayo = 0.5 + abs(self.velocidad_y * time.dt)
        hit_info = raycast(origen_rayo, direction=(0, -1, 0), distance=distancia_rayo, ignore=(self,))

        ignorar = ['escalera', 'barril', 'meta']

        if hit_info.hit and not (hasattr(hit_info.entity, 'type') and hit_info.entity.type in ignorar):
            self.velocidad_y = 0
            self.en_suelo = True
            self.y = hit_info.world_point.y + 0.3

            # 3. Lectura de inclinación y trayectoria
            viga = hit_info.entity
            if hasattr(viga, 'rotation_z'):
                if viga.rotation_z > 0:
                    self.direccion = -1  # Rueda Izquierda
                elif viga.rotation_z < 0:
                    self.direccion = 1  # Rueda Derecha
                else:
                    if self.y > 5:
                        self.direccion = 1  # Arriba: Sale derecha
                    else:
                        self.direccion = -1  # Abajo: Sale izquierda (hacia Mario)
        else:
            self.en_suelo = False
            self.y += self.velocidad_y * time.dt

        # 4. Inercia de movimiento
        if self.en_suelo:
            self.x += self.velocidad_x * self.direccion * time.dt
        else:
            self.x += (self.velocidad_x * 0.4) * self.direccion * time.dt

        self.rotation_z -= self.direccion * 250 * time.dt

        # Limpieza de memoria
        if self.y < -15 or self.x < -15 or self.x > 15:
            destroy(self)


class Enemigo(Entity):
    def __init__(self, posicion):
        super().__init__(
            model='cube',
            color=color.white,
            scale=(1.5, 1.5, 1.5),
            position=posicion
        )
        self.temporizador = 0
        self.intervalo = 3.0

    def update(self):
        self.temporizador += time.dt
        if self.temporizador >= self.intervalo:
            self.temporizador = 0
            # DK instancia el barril a su derecha para iniciar la reacción en cadena
            Barril(posicion=(self.x + 1.5, self.y, self.z))