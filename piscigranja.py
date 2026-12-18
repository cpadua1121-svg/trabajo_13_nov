class Piscigranja:

    def __init__(self, numero, tipo, truchas, peso):
        self.numero_poza = numero
        self.tipo_poza = tipo
        self.truchas_vivas = truchas
        self.peso_promedio = peso

    def sembrar(self, cantidad):
        if self.tipo_poza == "grande":
            limite = 2000
        else:
            limite = 800

        if self.truchas_vivas + cantidad > limite:
            print(f"no entra. la poza {self.tipo_poza} solo aguanta {limite} truchas")
        else:
            self.truchas_vivas = self.truchas_vivas + cantidad
            print(f"siembra exitosa. truchas vivas: {self.truchas_vivas}")

    def registrar_peso(self, peso):
        self.peso_promedio = peso
        if self.peso_promedio > 250:
            print(f"peso: {self.peso_promedio}g. ya se puede vender")
        else:
            print(f"peso: {self.peso_promedio}g. aun no se puede vender")

    def mostrar_info(self):
        kilos = (self.truchas_vivas * self.peso_promedio) / 1000
        plata = kilos * 14
        print(f"Numero de poza: {self.numero_poza}")
        print(f"Truchas vivas: {self.truchas_vivas}")
        print(f"Kilos totales: {kilos} kg")
        print(f"Plata por venta: {plata} nuevos soles")


poza1 = Piscigranja("Poza 1", "grande", 1500, 220)
poza2 = Piscigranja("Poza 2", "chica", 500, 260)

poza1.sembrar(300)
poza1.registrar_peso(280)
poza1.mostrar_info()

print("---------------------------------")
poza2.mostrar_info()