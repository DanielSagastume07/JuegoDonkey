from ursina import Entity, color, held_keys, time, raycast, scene


class Jugador(Entity):
    def __init__(self, posicion):
        super().__init__(
            model='cube',
            color=color.blue,
            scale=(0.8, 0.8, 0.8),
            position=posicion,
            collider='box'
        )
        # Propiedades de movimiento
        self.velocidad = 5
        self.velocidad_escalar = 3

        # Propiedades físicas
        self.velocidad_y = 0
        self.gravedad = 22
        self.fuerza_salto = 8.5
        self.en_suelo = False
        self.escalando = False

    def update(self):
        toca_escalera = False

        # 1. ESCÁNER AABB (Para Escaleras y Barriles)
        for entidad in scene.entities:
            if hasattr(entidad, 'type'):
                dist_x = abs(self.x - entidad.x)
                dist_y = abs(self.y - entidad.y)

                # Detectar Escaleras
                if entidad.type == 'escalera':
                    if dist_x < 0.7 and dist_y < (entidad.scale_y / 2 + 0.4):
                        toca_escalera = True

                # Detectar Barriles (GAME OVER)
                elif entidad.type == 'barril':
                    if dist_x < 0.6 and dist_y < 0.6:
                        # Castigo: De vuelta al punto de inicio
                        self.position = (-6, -8.5, 0)
                        self.velocidad_y = 0

        # 2. MÁQUINA DE ESTADOS (Escalando vs Caminando)
        if toca_escalera:
            if held_keys['w'] or held_keys['up arrow'] or held_keys['s'] or held_keys['down arrow']:
                self.escalando = True
        else:
            self.escalando = False

        # 3. EJECUCIÓN DE MOVIMIENTO
        if self.escalando:
            # Estado: ESCALANDO
            self.velocidad_y = 0
            self.en_suelo = True

            if held_keys['w'] or held_keys['up arrow']:
                self.y += self.velocidad_escalar * time.dt
            if held_keys['s'] or held_keys['down arrow']:
                self.y -= self.velocidad_escalar * time.dt

            if held_keys['a'] or held_keys['left arrow']:
                self.x -= self.velocidad * 0.4 * time.dt
            if held_keys['d'] or held_keys['right arrow']:
                self.x += self.velocidad * 0.4 * time.dt
        else:
            # Estado: CAMINANDO
            if held_keys['a'] or held_keys['left arrow']:
                self.x -= self.velocidad * time.dt
            if held_keys['d'] or held_keys['right arrow']:
                self.x += self.velocidad * time.dt

            # Gravedad
            self.velocidad_y -= self.gravedad * time.dt
            self.y += self.velocidad_y * time.dt

            # Detección de Techo
            if self.velocidad_y > 0:
                origen_techo = self.position + (0, 0.4, 0)
                distancia_techo = 0.1 + (self.velocidad_y * time.dt)

                hit_techo = raycast(origen_techo, direction=(0, 1, 0), distance=distancia_techo, ignore=(self,))

                if hit_techo.hit and not (hasattr(hit_techo.entity, 'type') and hit_techo.entity.type == 'escalera'):
                    self.velocidad_y = 0
                    self.y = hit_techo.world_point.y - 0.45

                    # Detección de Suelo
            if self.velocidad_y <= 0:
                origen_rayo = self.position + (0, 0.2, 0)
                distancia_rayo = 0.6 + abs(self.velocidad_y * time.dt)

                hit_info = raycast(origen_rayo, direction=(0, -1, 0), distance=distancia_rayo, ignore=(self,))

                # Ignoramos escaleras y barriles para no pararnos sobre ellos
                ignorar = ['escalera', 'barril']
                if hit_info.hit and not (hasattr(hit_info.entity, 'type') and hit_info.entity.type in ignorar):
                    self.velocidad_y = 0
                    self.en_suelo = True
                    self.y = hit_info.world_point.y + 0.4
                else:
                    self.en_suelo = False
            else:
                self.en_suelo = False

        # 4. CLAMPING (Restricción Matemática Lateral)
        if self.x < -7.8:
            self.x = -7.8
        elif self.x > 7.8:
            self.x = 7.8

        # 5. RED DE SEGURIDAD EXTREMA
        if self.y < -15:
            self.position = (-6, -8.5, 0)
            self.velocidad_y = 0

    def input(self, key):
        # El salto solo se permite si está en el suelo y NO está escalando
        if key == 'space' and self.en_suelo and not self.escalando:
            self.velocidad_y = self.fuerza_salto
            self.en_suelo = False


class Meta(Entity):
    def __init__(self, posicion):
        super().__init__(
            model='cube',
            color=color.magenta,
            scale=(0.6, 1.2, 0.6),
            position=posicion
        )
        # Añadimos la etiqueta type para que sea identificable
        self.type = 'meta'