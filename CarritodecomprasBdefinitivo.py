#Carrito de compras 

carrito = []
precios = []

while True:
    
    print()
    print("MENÚ DE COMPRAS")
    print()
    print("1. AGREGAR")
    print("2. MOSTRAR")
    print("3. ELIMINAR")
    print("4. CALCULAR")
    print("5. RENUNCIAR")
    print()
    opcion = input("Elige una opcion: ")
    print()

    if opcion == "1":
        producto = input("Producto: ")
        precio = float(input("Precio: "))
        carrito.append(producto)
        precios.append(precio)
        print("Agregado a tu carrito")

    elif opcion == "2":
        if not carrito:
            print("Tu está Carrito vacio")
        else:
            print("Lo que llevas en tu carrito:")
            for b in range(len(carrito)):
                print(b + 1, carrito[b],"$", precios[b])
                
    elif opcion == "3":
        if not carrito:
            print("Nada que eliminar")
        else:
            borrar = input("Producto a eliminar: ").strip().lower() 
            if borrar in carrito:
                indice = carrito.index(borrar)
                carrito.pop(indice)
                precios.pop(indice)
                print(f"¡{borrar} Eliminado!")
            else:
                print("Producto no encontrado")

                

    
    elif opcion == "4":
        total = sum(precios)
        print("Total: $", total)

    elif opcion == "5":
        print("Saliendo")
        break

    else:
        print("Invalido")

            






















