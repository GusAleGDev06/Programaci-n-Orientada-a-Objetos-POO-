"""
Caja Registradora - Modelos
Modelos orientados a objetos para el sistema de caja registradora de un almacén.
"""

class Descuento:
    """Representa un descuento aplicable a un producto."""

    def __init__(self, porcentaje: float):
        if not (0 <= porcentaje <= 100):
            raise ValueError("El porcentaje de descuento debe estar entre 0 y 100.")
        self._porcentaje = porcentaje

    @property
    def porcentaje(self) -> float:
        return self._porcentaje

    def calcular(self, precio: float) -> float:
        """Retorna el monto a descontar."""
        return precio * (self._porcentaje / 100)

    def __repr__(self):
        return f"Descuento({self._porcentaje}%)"


class Producto:
    """Representa un producto disponible en el almacén."""

    def __init__(self, codigo: str, nombre: str, precio: float, descuento: Descuento = None):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._codigo = codigo
        self._nombre = nombre
        self._precio = precio
        self._descuento = descuento

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def precio(self) -> float:
        return self._precio

    @property
    def descuento(self) -> Descuento:
        return self._descuento

    @property
    def precio_con_descuento(self) -> float:
        if self._descuento:
            return self._precio - self._descuento.calcular(self._precio)
        return self._precio

    def tiene_descuento(self) -> bool:
        return self._descuento is not None

    def __repr__(self):
        return f"Producto({self._codigo}, '{self._nombre}', ${self._precio})"


class ItemCompra:
    """Representa un producto agregado al ticket de compra con su cantidad."""

    def __init__(self, producto: Producto, cantidad: int = 1):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero.")
        self._producto = producto
        self._cantidad = cantidad

    @property
    def producto(self) -> Producto:
        return self._producto

    @property
    def cantidad(self) -> int:
        return self._cantidad

    @property
    def subtotal_sin_descuento(self) -> float:
        return self._producto.precio * self._cantidad

    @property
    def subtotal(self) -> float:
        return self._producto.precio_con_descuento * self._cantidad

    @property
    def ahorro(self) -> float:
        return self.subtotal_sin_descuento - self.subtotal

    def __repr__(self):
        return f"ItemCompra({self._producto.nombre} x{self._cantidad})"


class Catalogo:
    """Catálogo de productos disponibles en el almacén, consultable por código."""

    def __init__(self):
        self._productos: dict[str, Producto] = {}

    def agregar_producto(self, producto: Producto):
        self._productos[producto.codigo] = producto

    def buscar(self, codigo: str) -> Producto:
        producto = self._productos.get(codigo)
        if producto is None:
            raise ValueError(f"Producto con código '{codigo}' no encontrado.")
        return producto

    def existe(self, codigo: str) -> bool:
        return codigo in self._productos

    def __len__(self):
        return len(self._productos)


class Compra:
    """
    Representa la compra activa de un cliente.
    Permite escanear productos, calcular subtotales y finalizar la compra.
    """

    def __init__(self, catalogo: Catalogo):
        self._catalogo = catalogo
        self._items: list[ItemCompra] = []
        self._finalizada = False

    @property
    def items(self) -> list:
        return list(self._items)

    @property
    def finalizada(self) -> bool:
        return self._finalizada

    def escanear(self, codigo: str, cantidad: int = 1):
        """Escanea un producto por código y lo agrega a la compra."""
        if self._finalizada:
            raise RuntimeError("No se puede escanear en una compra ya finalizada.")
        producto = self._catalogo.buscar(codigo)
        # Si el producto ya está en la compra, incrementar cantidad
        for item in self._items:
            if item.producto.codigo == codigo:
                self._items[self._items.index(item)] = ItemCompra(producto, item.cantidad + cantidad)
                return
        self._items.append(ItemCompra(producto, cantidad))

    def subtotal(self) -> float:
        """Subtotal sin aplicar descuentos."""
        return sum(item.subtotal_sin_descuento for item in self._items)

    def total(self) -> float:
        """Total con descuentos aplicados."""
        return sum(item.subtotal for item in self._items)

    def ahorro_total(self) -> float:
        """Monto total ahorrado por descuentos."""
        return sum(item.ahorro for item in self._items)

    def finalizar(self):
        """Finaliza la compra y aplica los descuentos."""
        if self._finalizada:
            raise RuntimeError("La compra ya fue finalizada.")
        if not self._items:
            raise RuntimeError("No se puede finalizar una compra sin productos.")
        self._finalizada = True

    def calcular_cambio(self, monto_pagado: float) -> float:
        """Calcula el cambio a devolver al cliente."""
        if not self._finalizada:
            raise RuntimeError("Debe finalizar la compra antes de calcular el cambio.")
        if monto_pagado < self.total():
            raise ValueError(
                f"El monto pagado (${monto_pagado:.2f}) es insuficiente. "
                f"Total a pagar: ${self.total():.2f}"
            )
        return round(monto_pagado - self.total(), 2)

    def cantidad_productos(self) -> int:
        return sum(item.cantidad for item in self._items)

    def __repr__(self):
        return f"Compra({len(self._items)} items, total=${self.total():.2f})"