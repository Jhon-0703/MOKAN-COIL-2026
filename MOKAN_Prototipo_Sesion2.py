# Proyecto MOKAN - Prototipo POO - Sesión 2
# Integrantes:
# - [Yhon Alexander Arevalo Perez ] - Colombia
# - [Ingrith Natalia Jaimes Robles] - Colombia
# - [Didier Angel Guaña Patiño] - Ecuador
#
# Prototipo inicial. Validar las clases y campos con las historias de usuario.

class Usuario:
    def __init__(self, nombre, documento, correo, telefono):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        if not documento or not documento.strip():
            raise ValueError("El documento no puede estar vacío")
        if not correo or "@" not in correo:
            raise ValueError("El correo debe ser válido e incluir '@'")

        self.nombre = nombre.strip()
        self.documento = documento.strip()
        self.correo = correo.strip()
        self.telefono = telefono
        self.motocicletas = []

    def registrar(self):
        print("Usuario registrado:", self.nombre)

    def mostrar_informacion(self):
        print(self.nombre, "|", self.documento, "|", self.correo, "|", self.telefono)

    def agregar_motocicleta(self, motocicleta):
        self.motocicletas.append(motocicleta)


class Motocicleta:
    def __init__(self, placa, marca, modelo, kilometraje):
        
        if not placa.strip():
            raise ValueError("La placa no puede estar vacía")

        if kilometraje < 0:
            raise ValueError("El kilometraje no puede ser negativo")

        self.placa = placa
        self.marca = marca
        self.modelo = modelo
        self.kilometraje = kilometraje
        self.placa = placa
        self.marca = marca
        self.modelo = modelo
        self.kilometraje = kilometraje
        self.historial_mantenimientos = []
        self.sensores = []
        

    def actualizar_kilometraje(self, nuevo_kilometraje):
        if nuevo_kilometraje >= self.kilometraje:
            self.kilometraje = nuevo_kilometraje
            return True
        return False

    def agregar_mantenimiento(self, mantenimiento):
        self.historial_mantenimientos.append(mantenimiento)

    def consultar_historial(self):
        return self.historial_mantenimientos

    def agregar_sensor(self, sensor):
        self.sensores.append(sensor)


class Mantenimiento:
    def __init__(self, fecha, tipo, descripcion, kilometraje):
        self.fecha = fecha
        self.tipo = tipo
        self.descripcion = descripcion
        self.kilometraje = kilometraje

    def registrar(self):
        print("Mantenimiento registrado:", self.tipo, "-", self.fecha)

    def mostrar_informacion(self):
        print(self.fecha, "|", self.tipo, "|", self.descripcion,
              "| Kilometraje:", self.kilometraje)


class Sensor:
    def __init__(self, tipo, valor, unidad):
        self.tipo = tipo
        self.valor = valor
        self.unidad = unidad

    def leer_dato(self):
        return str(self.valor) + " " + self.unidad

    def actualizar_valor(self, nuevo_valor):
        self.valor = nuevo_valor


# Objetos de prueba: dos usuarios y dos motocicletas
usuario1 = Usuario("Ana Pérez", "1001", "ana@example.com", "3000000001")
usuario2 = Usuario("Carlos Ruiz", "1002", "carlos@example.com", "3000000002")
usuario1.registrar()
usuario2.registrar()

moto1 = Motocicleta("ABC123", "Honda", "CB125", 12000)
moto2 = Motocicleta("XYZ789", "Yamaha", "FZ", 8500)
usuario1.agregar_motocicleta(moto1)
usuario2.agregar_motocicleta(moto2)

mant1 = Mantenimiento("18/11/2026", "Cambio de aceite",
                      "Cambio de aceite del motor", 12000)
mant2 = Mantenimiento("20/11/2026", "Cambio de filtro",
                      "Revisión y cambio de filtro", 8500)
moto1.agregar_mantenimiento(mant1)
moto2.agregar_mantenimiento(mant2)
mant1.registrar()
mant2.mostrar_informacion()

sensor1 = Sensor("Temperatura", 75.0, "°C")
moto1.agregar_sensor(sensor1)
print("Lectura del sensor:", sensor1.leer_dato())
sensor1.actualizar_valor(78.5)
print("Nueva lectura:", sensor1.leer_dato())

print("Usuario 1:", usuario1.nombre, "- motos:", len(usuario1.motocicletas))
print("Usuario 2:", usuario2.nombre, "- motos:", len(usuario2.motocicletas))
print("Historial moto 1:", len(moto1.consultar_historial()), "mantenimiento(s)")

def validar_mantenimiento(km_actual, km_ultimo_mantenimiento, intervalo=3000):
    """Indica si la moto necesita mantenimiento según el kilometraje."""
    return (km_actual - km_ultimo_mantenimiento) >= intervalo


print("¿Necesita mantenimiento?", validar_mantenimiento(8500, 5000))
