class MotorLogistica:
    def __init__(self):
        self.usuarios = []
        self.comercios = []
        self.repartidores = []
        self.pedidos = []

    def registrar_usuario(self, usuario):
        self.usuarios.append(usuario)
        print(f"✅ Usuario {usuario.nombre} registrado con éxito.")

    def registrar_comercio(self, comercio):
        self.comercios.append(comercio)
        print(f"✅ Comercio {comercio.nombre} registrado con éxito.")
    
    def registrar_repartidor(self, repartidor):
        self.repartidores.append(repartidor)
        print(f"✅ Repartidor {repartidor.nombre} registrado con éxito.")

    def mostrar_flota(self):
        print("🚚 Flota de repartidores:")
        for repartidor in self.repartidores:
            print(repartidor)