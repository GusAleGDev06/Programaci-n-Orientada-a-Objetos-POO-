"""
Caja Registradora - Interfaz de Consola
Interfaz interactiva para el cajero. Ejecutar con: python3 caja.py
"""

from models import Descuento, Producto, Catalogo, Compra

# Catálogo de productos del almacén (datos de ejemplo)

def crear_catalogo() -> Catalogo:
    catalogo = Catalogo()
    catalogo.agregar_producto(Producto("A001", "Leche",       150.0, Descuento(10)))
    catalogo.agregar_producto(Producto("A002", "Pan",          50.0))
    catalogo.agregar_producto(Producto("A003", "Arroz 1kg",   120.0, Descuento(15)))
    catalogo.agregar_producto(Producto("A004", "Aceite 1L",   300.0, Descuento(20)))
    catalogo.agregar_producto(Producto("A005", "Azúcar 1kg",   90.0))
    catalogo.agregar_producto(Producto("A006", "Fideos 500g",  80.0, Descuento(5)))
    catalogo.agregar_producto(Producto("A007", "Jabón",        60.0, Descuento(50)))
    catalogo.agregar_producto(Producto("A008", "Café 250g",   250.0, Descuento(10)))
    return catalogo

# Helpers de presentación

def linea(char="─", ancho=44):
    print(char * ancho)

def mostrar_catalogo(catalogo: Catalogo):
    linea()
    print(f"{'PRODUCTOS DISPONIBLES':^44}")
    linea()
    print(f"  {'Código':<8} {'Producto':<18} {'Precio':>7}  {'Desc':>5}")
    linea("·")
    productos = [
        ("A001", "Leche",       150.0, "10%"),
        ("A002", "Pan",          50.0,  "—"),
        ("A003", "Arroz 1kg",   120.0, "15%"),
        ("A004", "Aceite 1L",   300.0, "20%"),
        ("A005", "Azúcar 1kg",   90.0,  "—"),
        ("A006", "Fideos 500g",  80.0,  "5%"),
        ("A007", "Jabón",        60.0, "50%"),
        ("A008", "Café 250g",   250.0, "10%"),
    ]
    for cod, nom, precio, desc in productos:
        print(f"  {cod:<8} {nom:<18} ${precio:>6.2f}  {desc:>5}")
    linea()

def mostrar_items(compra: Compra):
    if not compra.items:
        print("  (sin productos)")
        return
    for item in compra.items:
        p = item.producto
        if p.tiene_descuento():
            desc_str = f"desc. {p.descuento.porcentaje:.0f}%  → ${item.subtotal:.2f}"
            print(f"  {p.nombre:<18} x{item.cantidad}  ${item.subtotal_sin_descuento:.2f}  ({desc_str})")
        else:
            print(f"  {p.nombre:<18} x{item.cantidad}  ${item.subtotal:.2f}")

# Flujo principal

def main():
    catalogo = crear_catalogo()

    print()
    linea("═")
    print(f"{' CAJA REGISTRADORA ':^44}")
    linea("═")

    mostrar_catalogo(catalogo)

    compra = Compra(catalogo)

    # --- Escaneo de productos ---
    while True:
        print()
        print(f"  Subtotal actual: ${compra.subtotal():.2f}  ({compra.cantidad_productos()} productos)")
        print("  Opciones: [código]  /  'ver' para ver ticket  /  'fin' para cerrar compra")
        entrada = input("  > ").strip().upper()

        if entrada == "FIN":
            if not compra.items:
                print(" No hay productos en la compra.")
                continue
            break

        elif entrada == "VER":
            linea()
            print(f"{'TICKET ACTUAL':^44}")
            linea()
            mostrar_items(compra)
            linea()
            print(f"  {'Subtotal (sin desc.):':<28} ${compra.subtotal():.2f}")
            print(f"  {'Total con descuentos:':<28} ${compra.total():.2f}")
            if compra.ahorro_total() > 0:
                print(f"  {'Ahorro:':<28} ${compra.ahorro_total():.2f}")
            linea()

        elif entrada == "":
            continue

        else:
            # Intentar escanear el código ingresado
            # Soporte para ingresar cantidad: "A001 3"
            partes = entrada.split()
            codigo = partes[0]
            cantidad = 1
            if len(partes) == 2:
                try:
                    cantidad = int(partes[1])
                    if cantidad <= 0:
                        raise ValueError
                except ValueError:
                    print(" Cantidad inválida. ")
                    continue

            try:
                compra.escanear(codigo, cantidad)
                p = catalogo.buscar(codigo)
                if p.tiene_descuento():
                    print(f"  ✓ {p.nombre} x{cantidad} agregado  "
                          f"(${p.precio:.2f} c/u, desc. {p.descuento.porcentaje:.0f}%)")
                else:
                    print(f"  ✓ {p.nombre} x{cantidad} agregado  (${p.precio:.2f} c/u)")
            except ValueError as e:
                print(f"  ❌ {e}")

    # --- Finalizar compra ---
    compra.finalizar()

    print()
    linea("═")
    print(f"{'RESUMEN DE COMPRA':^44}")
    linea("═")
    mostrar_items(compra)
    linea()
    print(f"  {'Subtotal (sin descuentos):':<28} ${compra.subtotal():.2f}")
    if compra.ahorro_total() > 0:
        print(f"  {'Ahorro total:':<28} ${compra.ahorro_total():.2f}")
    linea("═")
    print(f"  {'TOTAL A PAGAR:':<28} ${compra.total():.2f}")
    linea("═")

    # --- Cobro y cambio ---
    while True:
        try:
            monto_str = input("\n  ¿Con cuánto paga el cliente? $").strip()
            monto_pagado = float(monto_str)
            cambio = compra.calcular_cambio(monto_pagado)
            print()
            linea("═")
            print(f"  {'Pagó:':<28} ${monto_pagado:.2f}")
            print(f"  {'Total:':<28} ${compra.total():.2f}")
            print(f"  {'CAMBIO A DEVOLVER:':<28} ${cambio:.2f}")
            linea("═")
            print(f"\n  ✅ ¡Gracias por su compra!\n")
            break
        except ValueError as e:
            print(f"  ⚠️  {e}")


if __name__ == "__main__":
    main()