from entidades import Usuario, Comercio, Repartidor
from motor import MotorLogistica
from pedido import Pedido

# 2. CREACIÓN DE OBJETOS
# Acordate de pasarle: nombre, correo, coord_x, coord_y
cliente = Usuario("Ana", "ana@mail.com", 0, 0)
local = Comercio("Burger King", "bk@mail.com", 2, 2)

repartidor_1 = Repartidor("Carlos", "carlos@mail.com", 1, 1)
repartidor_2 = Repartidor("Laura", "laura@mail.com", 10, 10)

# Creamos el cerebro del sistema
app = MotorLogistica()

# 3. INTERACCIÓN

# Registramos a Ana 
app.registrar_usuario(cliente)

app.registrar_comercio(local)

app.registrar_repartidor(repartidor_1)
app.registrar_repartidor(repartidor_2)

app.mostrar_flota()

print("\n--- NUEVO PEDIDO ---")
# 1. Creamos el pedido acá abajo, ahora que todo lo demás ya existe
pedido_1 = Pedido(cliente, local, "Hamburguesa con papas")
pedido_2 = Pedido(cliente, local, "Ensalada César")

# 2. LLAMAMOS al método asignar_repartidor que escribiste en tu archivo pedido.py
# ¿Quién tiene el método? ¡El pedido! ¿A quién le asignamos? A Carlos (repartidor_1)
pedido_1.asignar_repartidor(repartidor_2) 
pedido_2.asignar_repartidor(repartidor_1)
# NOTA: Revisá si en tu archivo pedido.py lo escribiste con una 's' o con dos (asignar_repartidor)

print("\n--- ESTADO FINAL ---")
# 3. Volvemos a mostrar la flota para ver el cambio de estado
app.mostrar_flota()