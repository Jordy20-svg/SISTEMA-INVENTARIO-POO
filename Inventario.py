import json
import os
from producto import Producto


class Inventario:
    def _init_(self, archivo="inventario.json"):
        self.productos = {}  # Diccionario {id: Producto}
        self.archivo = archivo
        self.cargar()

    def agregar_producto(self, producto):
        if producto.id in self.productos:
            print("❌ El producto ya existe.")
        else:
            self.productos[producto.id] = producto
            print("✅ Producto agregado correctamente.")

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            print("🗑 Producto eliminado.")
        else:
            print("❌ Producto no encontrado.")

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            if cantidad is not None:
                self.productos[id_producto].cantidad = cantidad
            if precio is not None:
                self.productos[id_producto].precio = precio
            print("🔄 Producto actualizado.")
        else:
            print("❌ Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        return [
            p for p in self.productos.values()
            if nombre.lower() in p.nombre.lower()
        ]

    def mostrar_todos(self):
        if not self.productos:
            print("📦 Inventario vacío.")
        else:
            for producto in self.productos.values():
                print(producto)

    # -------------------------
    # Guardar y Cargar
    # -------------------------
    def guardar(self):
        with open(self.archivo, "w") as f:
            json.dump(
                {id: p.to_dict() for id, p in self.productos.items()},
                f,
                indent=4
            )
        print("💾 Inventario guardado.")

    def cargar(self):
        if os.path.exists(self.archivo):
            with open(self.archivo, "r") as f:
                data = json.load(f)
                for id_producto, info in data.items():
                    self.productos[id_producto] = Producto.from_dict(info)