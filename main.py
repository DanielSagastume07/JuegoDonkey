from ursina import Ursina, window, camera, color, application
from mapa import construir_nivel
from entidades import Jugador, Meta
from enemigos import Enemigo

app = Ursina()

window.icon = ''
window.color = color.black
window.fullscreen = False

camera.orthographic = True
camera.fov = 28                      # Ampliado para ver los 7 pisos
camera.position = (0, 1.5, -20)

construir_nivel()

# Coordenadas ajustadas a la estructura clásica
mario = Jugador(posicion=(-7, -8.5, 0))         # Abajo a la izquierda
donkey_kong = Enemigo(posicion=(-6, 11, 0))     # En su plataforma exclusiva izquierda
pauline = Meta(posicion=(1, 14.2, 0))           # Arriba en la cima central

def input(key):
    if key == 'escape':
        application.quit()

app.run()