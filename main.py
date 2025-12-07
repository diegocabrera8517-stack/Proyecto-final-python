from utils.helpers import * 
from utils import db_manager
import sys

def mostrar_tabla(productos):
    if not productos:
        print("no se encontraron productos.")
        return
    
    print(f"{'ID' :<5} {'NOMBRE' :<20} {'CATEGORIA' :<15} {'PRECIO' :<10} {'CANTIDAD' :<10} ")
    print("-" * 65)
    for prod in productos:
        print(f"{prod[0]:<5} {prod[1][:18]:<20} {prod[5][:13]:<15} ${prod[4]:<9.2f} {prod[3]:<10}")
        print("-" * 65)
        
def menu_registrar():
    imprimir_titulo("Registrar nuevo producto")
    nombre = validar_input_string("Ingresa el nombre del producto: ")
    desc = input("Ingresar la descripcion (opcional): ").strip()
    categ = validar_input_string("Ingresa la categoria: ")
    cantidad = validar_input_int("cantidad inicial:" )
    precio = validar_input_float("Precio unitario: ")
    
    if db_manager.registrar_producto(nombre, desc, cantidad, precio, categ ):       
        imprimir_exito("Producto registrado correctamente.")
        
def menu_mostrar():
    imprimir_titulo("Listado de productos")
    productos = db_manager.obtener_productos()
    mostrar_tabla(productos) 
    
def menu__actualizar():
    imprimir_titulo("Actualizar productos")
    menu_mostrar()
    id_prod = validar_input_int("Ingrese el ID del producto que quiera modificar: ")
    
    producto_actual = db_manager.buscar_producto_id(id_prod)
    if not producto_actual:
        imprimir_error("Producto no encontrado. ")
        return
    
    print(f"Editando: {producto_actual[1]}")
    print("Deja vacio el campo que no quiera modificar")
    
    nuevo_nombre = input(f"Nombre [{producto_actual[1]}]: ").strip() or producto_actual[1]
    nuevo_desc = input(f"Descripcion[{producto_actual[2]}]: ").strip() or producto_actual[2]
    nuevo_cat = input(f"Categoria[{producto_actual[5]}]: ").strip() or producto_actual[5]
    
    cant_str = input (f"Cantidad[{producto_actual[3]}]: ").strip()
    nueva_cant = int(cant_str) if cant_str.isdigit() else producto_actual[3]
    
    precio_str = input(f"Precio[{producto_actual[4]}]: ").strip()
    nuevo_precio = float(precio_str) if precio_str else producto_actual[4]
    
    if db_manager.actualizar_producto(id_prod , nuevo_nombre, nuevo_desc, nueva_cant, nuevo_precio, nuevo_cat):
        imprimir_exito("Producto actualizado.")
    else:
        imprimir_error("No se pudo actualizar. ")
        
        
def menu_eliminar():
    imprimir_titulo("Eliminar producto")
    menu_mostrar()
    
    id_prod = validar_input_int("ID del producto a eliminar")
    
    
    confirm = input(f"¿Seguro que desea eliminar el ID {id_prod}? (s/n): ").lower()
    if confirm == 's' :
        if db_manager.eliminar_producto(id_prod):
            imprimir_exito("Producto eliminado.")
        else:
            imprimir_error("No se encontro ese ID")
            
def menu_buscar():
    imprimir_titulo("Busqueda de Productos")
    print("1. Buscar por ID")
    print("2. Buscar por nombre o categoria")
    opcion =  input("Opcion: " )
    
    if opcion == "1":
        id_prod = validar_input_int("ID")
        res = db_manager.buscar_producto_id(id_prod)
        if res:
            mostrar_tabla([res])
        else:
            imprimir_error("No encontrado.")
    elif opcion == "2":
        termino = validar_input_string("Termino de busqueda")
        res = db_manager.buscar_producto_texto(termino)
        mostrar_tabla(res)
    else:
        imprimir_error("Opcion invalida.")
        
def menu_reporte():
    imprimir_titulo("Reporte de bajo stock")
    limite = validar_input_int("Ingrese el  limite de cantidad para el reporte")
    res = db_manager.reporte_bajo_stock(limite)
    if res:
        imprimir_exito(f"Se encontraron {len(res)} productos con stock <= {limite}")
        mostrar_tabla(res)
    else:
        imprimir_exito("Todos los productos superan el limite de stock.")
        
def main():
    
    db_manager.inicializar_db()
    
    while True:
        
        print("\n" + "=" * 30 )
        print("Gestion de inventario")
        print("=" * 30) 
        print("1. Registrar producto")
        print("2. Mostrar todos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto")
        print("6. Reporte bajo stock")
        print("7. Salir")
        
        opcion = input("\n Seleccione una opcion: ")
        
        if opcion == '1':
            menu_registrar()
        elif opcion == '2':
            menu_mostrar()
        elif opcion == '3':
            menu__actualizar()
        elif opcion == '4':
            menu_eliminar()
        elif opcion == '5':
            menu_buscar()
        elif opcion == '6':
            menu_reporte()
        elif opcion =='7':
            print("Saliendo del sistema...")
            sys.exit()
        else:
            imprimir_error("Opcion no valida intente nuevamente.")
                                
if __name__ == "__main__":
    main()
                                                                   
                                  