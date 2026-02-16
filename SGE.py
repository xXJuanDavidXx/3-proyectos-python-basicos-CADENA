#SISTEMA DE GESTIÓN DE ESTUDIANTES
import os
import time

class SistemaDeGestionEstudiantil:
    def __init__(self):
        self.estudiantes = []


    def agregar_estudiantes(self, nombre:str, edad:int, notas:list[float]) -> dict:
        """
        Recibe la información de un estudiante calcula su promedio guarda y retorna.
        """

        promedio = sum(notas) / len(notas)
        aprobado = False
        if promedio >= 3.0:
            aprobado = True

        estudiante = {"nombre":nombre, "edad": edad, "notas": notas, "promedio":promedio, "aprobado":aprobado}

        self.estudiantes.append(estudiante)
        return estudiante


    def mostrar_estudiantes(self):

        for e in self.estudiantes:
            print(f"""
            nombre: {e["nombre"]}
            edad: {e["edad"]}
            notas: {e["notas"]}
            promedio: {e["promedio"]}
            aprobado: {e["aprobado"]}
            """)

    def mostrar_aprobados(self):

        for e in self.estudiantes:

            if e["aprobado"]:
                print(f"""
                nombre: {e["nombre"]}
                edad: {e["edad"]}
                notas: {e["notas"]}
                promedio: {e["promedio"]}
                aprobado: {e["aprobado"]}
                """)

    def buscar_estudiante(self, nombre:str ):
        """Busca un estudiante en la lista"""

        for e in self.estudiantes:

            if e["nombre"] == nombre:
                print(f"""
                nombre: {e["nombre"]}
                edad: {e["edad"]}
                notas: {e["notas"]}
                promedio: {e["promedio"]}
                aprobado: {e["aprobado"]}
                """)
                return

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

if __name__ == "__main__":

    SGE = SistemaDeGestionEstudiantil()#Nota importante, instanciar el objeto dentro del bucle hace que se sobreescriba... ;-;


    while True:

        print(f"""
        {"-"*10}Sistema de Gestion estudiantil{"-"*10}
        
        [+]Opciones de interacción 
        
        [1] Agregar un estudiante
        
        [2] Listar todos los estudiantes
        
        [3] Consultar aprobados
        
        [4] Consultar un estudiante 
            
        [5] Salir...
        """)

        try:

            cursor = input("CLI[>]")

            if cursor == "1":
                limpiar()
                while True:
                    print(f"""
                    {"-"*10} Vas a agregar estudiantes {"-"*10}
                        
                    [+] Opciones
                    
                    [1] Agregar estudiante 
                    
                    [2] Volver a la pantalla anterior
                    
                    [3] (Ctrl + c) para interrumpir 
                    """)

                    try:
                        cursor2 = input("CLI[>]")
                        if cursor2 == "1":

                            nombre = input("Nombre > ")
                            edad = int(input("Edad > "))
                            print("[+]Escriba las notas separadas por espacios \n Ejemplo: 1.2 3.5 5.0")
                            rcv_notas = input("Notas > ").split()
                            notas = list(map(float, rcv_notas))
                            estudiante = SGE.agregar_estudiantes(nombre,edad,notas)

                            print(f"""
                            {"-"*10}Agrego al Estudiante{"-"*10}                        
                            nombre: {estudiante["nombre"]}
                            edad: {estudiante["edad"]}
                            notas: {estudiante["notas"]}
                            promedio: {estudiante["promedio"]}
                            aprobado: {estudiante["aprobado"]}
                            """)

                            input("Cualquier tecla para continuar > ")



                        elif cursor2 == "2":
                            print("Volviendo al menu anterior")
                            break

                        else:
                            print(f"[!!!] SOLO [1] O [2] O [Ctrl + c ] NO {cursor2} [!!!]")

                    except KeyboardInterrupt:
                        print("[¡] Registro del estudiante interrumpido por el usuario [!]")
                        continue

                    except ValueError:
                        print("[!!!] ESTA INGRESANDO TEXTO EN CAMPOS QUE SON NUMERO")
                        print(f"""
                        Campos que son numeros
                        
                        Edad: Numero entero
                        Notas: Numeros flotantes
                        """)
                        print("Reiniciando registro...")
                        time.sleep(2)
                        continue


            elif cursor == "2":
                limpiar()
                print(f"{"-"*10}Listando estudiantes{"-"*10}")
                SGE.mostrar_estudiantes()
                input("\n\nCualquier tecla para continuar > ")

            elif cursor == "3":
                limpiar()
                print(f"{"-" * 10}Listando estudiantes aprobados{"-" * 10}")
                SGE.mostrar_aprobados()
                input("\n\nCualquier tecla para continuar > ")

            elif cursor == "4":
                limpiar()
                print(f"{"-" * 10}Consultar un estudiante{"-" * 10}")
                nombre = input("\n\nNombre del estudiante a buscar > ")
                SGE.buscar_estudiante(nombre)
                input("\n\nCualquier tecla para continuar > ")

            elif cursor == "5":
                print("Saliendo del SGE... no vuelva porfavor xd")
                time.sleep(5)
                break

        except Exception as e:
            print("Paso: ", e)






























