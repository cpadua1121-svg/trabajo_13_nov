class Colmena:

    def __init__(self, codigo, sitio, marcos, kilos, cosechas):
        self.codigo_colmena = codigo
        self.sitio = sitio
        self.marcos = marcos
        self.kilos_miel = kilos
        self.cosechas = cosechas

    def mostrar_info(self):
        print(f"Codigo colmena: {self.codigo_colmena}")
        print(f"Sitio: {self.sitio}")
        print(f"Marcos: {self.marcos}")

        if self.cosechas == 0:
            print("AVISO: esta colmena no dio cosecha en todo el ano. Revisar si esta enferma o murio la reina")
        else:
            promedio = self.kilos_miel / self.cosechas
            frascos = self.kilos_miel / 0.5
            ganancia = frascos * 18
            print(f"Total kilos: {self.kilos_miel} kg")
            print(f"Promedio por cosecha: {promedio} kg")
            print(f"Frascos de medio kilo: {frascos}")
            print(f"Ganancia total: {ganancia} nuevos soles")


colmena1 = Colmena("COL-01", "Chacra 1", 10, 25.0, 2)
colmena2 = Colmena("COL-02", "Chacra 2", 8, 0.0, 0)

colmena1.mostrar_info()

print("---------------------------------")
colmena2.mostrar_info()