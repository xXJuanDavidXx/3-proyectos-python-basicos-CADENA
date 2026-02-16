#MINI SISTEMA DE INVENTARIO
import os
import time

class MiniSistemaDeInventario:
    def __init__(self):
        self.productos = {}


    def _calcular_total(self, precio, cantidad):

        total = precio * cantidad

        return total


    def agregar_producto(self, nombre_producto, precio, cantidad):
        """Agrega productos al carrito"""

        total = self._calcular_total(precio, cantidad)
        self.productos[nombre_producto] = {"precio": precio, "cantidad":cantidad, "total":total}



    def actualizar_producto(self, producto, precio = None, cantidad = None):
        """Recibir los datos por desempaquetado

        al momento de llamar la función de acuerdo a lo que se va a actualizar
        especificar con asignación

        Ejemplo:
            precio = precio

        """

        if producto in self.productos:
            if precio:
                self.productos[producto]["precio"] = precio
                total = self._calcular_total(self.productos[producto]["precio"], self.productos[producto]["cantidad"])
                self.productos[producto]["total"] = total

            elif cantidad:
                self.productos[producto]["cantidad"] = cantidad
                total = self._calcular_total(self.productos[producto]["precio"], self.productos[producto]["cantidad"])
                self.productos[producto]["total"] = total

        else:
            print(f"El producto {producto} no se encuentra en los productos registrados")


    def eliminar_producto(self, producto):

        if producto in self.productos:
            self.productos.pop(producto)
            print("se elimino ", producto)
        else:
            print("no se encontro el producto.")


    def _mostrar_informacion(self, prod, info):

        print(f"""
        
        Producto: {prod};  Precio: {info["precio"]} Cantidad: {info["cantidad"]} Total: {info["total"]}
        """)



    def mostrar_inventario(self):

        print(f"{"-" * 10} Productos:{"-" * 10}")
        for prod, info in self.productos.items():
            self._mostrar_informacion(prod, info)



    def mostrar_un_producto(self, producto):


        if producto in self.productos:
            info = self.productos.get(producto)

            self._mostrar_informacion(producto, info)



    def buscar_un_producto(self, texto):

        coincidencias = {}

        for prod in self.productos:

            if texto in prod:
                coincidencias[prod] = self.productos.get(prod)

        print("\n ...Coincidencias... \n")
        for prod, info in coincidencias.items():
            self._mostrar_informacion(prod, info)



def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')



if __name__ == "__main__":

    MSI = MiniSistemaDeInventario()
    while True:
        limpiar_pantalla()
        print(f"""
        {"-"*10}Mini Sistema de Inventario{"-"*10}
        
        Opciones de interacción
        
        [1] Agregar prodcutos 
        
        [2] Actualizar productos
        
        [3] Eliminar productos
         
        [4] Buscar productos
        
        [5] Mostrar inventario
        
        [!!] Cualquier otra cosa para salir
        """)


        try:

            cursor = input("CLI [>] ")
            if cursor == "1":
                limpiar_pantalla()
                print(f"""
        {"-"*10} agregar un producto {"-"*10} 
    
        [!] Se debe proporcionar el nombre, la cantidad y el precio en el orden en que se pide    
        
        [!!!] Ctrl + c para ir al menu anterior
                """)

                while True:
                    try:
                        producto = input("Ingrese el nombre del prodcuto [>] ").lower()
                        cantidad = int(input("Ingrese la cantidad [>] "))
                        precio = int(input("Ingrese el precio [>] "))

                        MSI.agregar_producto(producto, precio, cantidad)
                        print(" \n")
                        MSI.mostrar_un_producto(producto)
                        input("Enter para continuar agregando productos... \n\n")

                    except KeyboardInterrupt:
                        print("\n\nVolviendo al menu anterior..")
                        input("\n\nPresiona enter..")
                        break

                    except ValueError:
                        print("Cantidad y precio deben ser numeros ")
                        print("Reiniciando registro de productos..")
                        time.sleep(2)

            elif cursor == "2":

                limpiar_pantalla()
                print(f"""
    
            {"-"*10}Actualizar un producto {"-"*10} 
    
            [!] Se especifica el producto y el campo a actualizar
                
                """)


                producto = input("Producto a actualizar [>] ").lower()

                while True:
                    try:
                        campo, nuevo_dato = input("""
                [+]Ingresa el nombre del campo a actualizar y el dato separado por espacios
                
                [!!!] Ctrl + c para volver al menu anterior
                        
                    Ejemplo;
                        precio 45
                        
                        cantidad 40
                        
                    CLI[>] """).split()

                        if campo.lower() == "precio":
                            MSI.actualizar_producto(producto, precio=int(nuevo_dato))
                            MSI.mostrar_un_producto(producto)
                            time.sleep(2)
                            input("\nPreciona enter para continuar... ")


                        elif campo.lower() == "cantidad":
                            MSI.actualizar_producto(producto, cantidad=int(nuevo_dato))
                            MSI.mostrar_un_producto(producto)
                            time.sleep(2)
                            input("\nPreciona enter para continuar")


                        else:
                            print("[!!>] Solo precio o cantidad + el valor a actualizar")

                    except ValueError:
                        print(f"\n\n[!!]El dato a actualizar debe ser numerico[!!]\n")
                        time.sleep(2)
                        input("\nPreciona enter para volver a intentar...")

                    except KeyboardInterrupt:
                        print("Volviendo al menu anterior...")
                        time.sleep(2)
                        break

                    except Exception as e:
                        print("\n\n\n[!!!]Error: ", e)

            elif cursor == "3":
                limpiar_pantalla()
                producto_a_eliminar = input(f"""
                {"-"*10}Eliminar un producto {"-"*10} 
                
                Nombre del producto [>] """).lower()

                MSI.eliminar_producto(producto_a_eliminar)
                time.sleep(2)
                input("\n Preciona enter para continuar...")

            elif cursor == "4":
                limpiar_pantalla()
                producto_a_buscar = input(f"""
            {"-" * 10}Buscar producto{"-" * 10} 
            
            ingresar nombre o coincidencias  

            Buscar [>] """).lower()

                MSI.buscar_un_producto(producto_a_buscar)
                time.sleep(2)
                input("\n Preciona enter para continuar...")


            elif cursor == "5":
                limpiar_pantalla()
                MSI.mostrar_inventario()
                time.sleep(2)
                input("\n Preciona enter para continuar...")

            else:
                print("Saliendo U.U")
                time.sleep(2)
                break

        except Exception as e:
            print("Error:", e)



