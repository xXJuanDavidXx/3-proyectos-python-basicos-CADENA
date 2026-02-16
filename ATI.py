#Analizador de texto inteligente.

class AnalizadorDeTexto:
    def __init__(self, texto):
        self.texto = texto
        self.texto_limpio = "" # LISTO
        self.total_palabras = 0
        self.total_caracteres = 0
        self.total_vocales = 0
        self.total_consonantes = 0
        self.palabra_mas_larga = ""
        self.total_repeticion_de_palabras = {}
        self.total_palindormos = {}


    def limpiar_texto(self):
        black_list = ".,;:-_[}´!¿?¡=)(/&%$#"

        new_text = ""

        for char in self.texto:

            if char not in black_list:
                new_text += char

        self.texto_limpio = new_text

    def contar_palabras(self):
        self.total_palabras = len(self.texto_limpio.split())


    def contar_caracteres(self):
        self.total_caracteres = len(self.texto_limpio.replace(" ", ""))


    def contar_vocales(self):
        VOCALES = ["A", "E", "I", "O", "U"]
        vocales = ["a", "e", "i", "o", "u"]
        total = 0

        for char in self.texto_limpio:

            if char in VOCALES or char in vocales:
                total += 1

        self.total_vocales = total

    def contar_consonantes(self):
        CONSONANTES = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "Ñ", "P", "Q", "R", "S", "T", "V", "W", "X", "Y", "Z"]
        consonantes = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "ñ", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z"]
        total = 0

        for char in self.texto_limpio:
            if char in CONSONANTES or char in consonantes:
                total += 1

        self.total_consonantes = total


    def buscar_palabra_mas_larga(self):
        largo = 0
        palabra_larga = ""

        for palabra in self.texto_limpio.split():
            if len(palabra) > largo:
                largo = len(palabra)
                palabra_larga = palabra

        self.palabra_mas_larga = palabra_larga


    def repeticion_de_palabras(self):

        repeticiones = {}

        for palabra in self.texto_limpio.split():

            if palabra not in repeticiones:
                repeticiones[palabra] = 1
            else:
                repeticiones[palabra] += 1

        self.total_repeticion_de_palabras = repeticiones



    def palindromo(self, palabra: str) -> bool:

        if palabra == palabra[::-1]:
            return True
        else:
            return False


    def contar_palindromos(self):
        palindromos = {}

        for palabra in self.texto_limpio.split():

            if len(palabra) > 2:
                esPalindromo = self.palindromo(palabra)

                if esPalindromo:
                    if palabra not in palindromos:
                        palindromos[palabra] = 1
                    elif esPalindromo:
                        palindromos[palabra] += 1


        self.total_palindormos = palindromos


    def ejecutar_y_mostrar_informacion(self):
        self.limpiar_texto()
        self.contar_palabras()
        self.contar_caracteres()
        self.contar_vocales()
        self.contar_consonantes()
        self.buscar_palabra_mas_larga()
        self.repeticion_de_palabras()
        self.contar_palindromos()

        print(f"""
        
        {"-"*10}Resultados del informe{"-"*10}
        
        
        Texto: {self.texto_limpio}
        \n\n

        Total palabras: {self.total_palabras}
        Total caractares: {self.total_caracteres}
        Total volcales: {self.total_vocales}
        Total consonantes: {self.total_consonantes}
        Palabra mas larga: {self.palabra_mas_larga}
        \n\n
        
        Total repeticiones por palabra:\n {"\n".join(f"{clave}:{valor}" for clave, valor in self.total_repeticion_de_palabras.items())}
        
        \n\n
        
        Total palindromos: {"\n".join(f"{clave}:{valor}" for clave, valor in self.total_palindormos.items()) if self.total_palindormos else "no hay palindromos"}
        
        """)

if __name__ == "__main__":

    while True:

        print(f"""
        {"-"*10}Analizador de textos{"-"*10}
        
        [+] 1 para averiguar si una palabra es palindromo
        
        [+] Solo escriba un texto para analizarlo y sacar el informe
        
        [*] Escriba 'salir' para detener la ejecucion 
        """)
        texto = input("CLI[>] ")
        if texto == "salir":
            print("saliendo... ya me canse")
            break

        elif texto == "1":
            ATI = AnalizadorDeTexto(" ")
            palabra = input("Escriba la palabra para saber si es palindromo > ")

            if ATI.palindromo(palabra):
                print(f"\n{palabra} es palindromo\n")
                input("Enter para continuar ")
            else:
                print(f"{palabra} no es palindromo\n")
                input("Enter para continuar ")

        else:
            ATI = AnalizadorDeTexto(texto)
            ATI.ejecutar_y_mostrar_informacion()
            input("\nEnter para continuar\n")



