"""
Sistema de Gestion de Tareas (TODO MANAGER).

Este modulo proporciona funcionalidades para gestionar
una lista de tareas con persistencia en un archivo JSON.

Author: Tu nombre
Date: 2026-01-27
"""

import json
from datetime import datetime


# Constantes
ARCHIVO_TAREAS = "tareas.json"
FORMATO_FECHA = "%Y-%m-%d %H:%M:%S"


class Tarea:
    """
    Representa una tarea individual.

    Attributes:
        titulo (str): Titulo de la tarea
        completada (bool): Estado de completitud
        fecha_creacion (datetime): Fecha de creacion
    """

    def __init__(self, titulo):
        """Inicializa una nueva tarea."""
        self.titulo = titulo
        self.completada = False
        self.fecha_creacion = datetime.now()


    def marcar_completada(self):
        """Marca la tarea como completada."""
        self.completada = True
    
    def to_dict(self):
        """
        Convierte la tarea a un diccionario para serializacion

        Returns:
            dict: Representacion de la tarea
        """
        return {
            "titulo": self.titulo,
            "completada": self.completada,
            "fecha_creacion": self.fecha_creacion.strftime(FORMATO_FECHA)
        }
    @classmethod
    def from_dict(cls, data):
        """
        crea una instancia de Tarea desde un diccionario.

        args:
            data (dict): Diccionario con los datos de la tarea
        
        return:
            Tarea: Nueva instancia de Tarea.
        """
        tarea = cls(data["titulo"])
        tarea.completada = data["completada"]
        tarea.fecha_creacion = datetime.strptime(data["fecha_creacion"], FORMATO_FECHA)
        return tarea
    
    def __str__(self):
        """Representacion en cadena de la tarea"""
        estado = "✅" if self.completada else "⏳"
        return f"{estado} {self.titulo}"


class GestorTareas:
    """Gestiona la coleccion de tareas."""

    def __init__(self):
        """Inicializa el gestor de tareas."""
        self.tareas = []
        self.cargar_tareas()

    def agregar_tarea(self, titulo):
        """
        Agrega una nueva tarea a la lista.

        Args:
            titulo (str): Titulo de la nueva tarea
        """
        if not titulo.strip():
            raise ValueError("El titulo no puede estar vacio")
        nueva_tarea = Tarea(titulo.strip())
        self.tareas.append(nueva_tarea)
        self.guardar_tareas()

    def listar_tareas(self):
        """Muestra todas las tareas."""
        if not self.tareas:
            print("No hay tareas registradas.")
            return
        
        print("\nLista de tareas:")
        for i, tarea in enumerate(self.tareas, 1):
            print(f"{i}. {tarea}")

    def marcar_completada(self, indice):
        """
        Marca una tarea como completada.

        Args:
            indice (int): Indice de la tarea (1-based).

        Returns:
            bool: True si se marco correctamente, False si el indice es invalido.
        """
        if 1 <= indice <= len(self.tareas):
            self.tareas[indice - 1].marcar_completada()
            self.guardar_tareas()
            return True
        return False    
    
    def eliminar_tarea(self, indice):
        """
        Elimina una tarea de la lista.

        Args:
            indice (int): Indice de la tarea (1-based).

        Returns:
            bool: True si se elimino correctamente, False si el indice es invalido.
        """
        if 1 <= indice <= len(self.tareas):
            del self.tareas[indice - 1]
            self.guardar_tareas()
            return True
        return False

    def guardar_tareas(self):
        """Guarda las tareas en un archivo JSON."""
        with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as f:
            json.dump([tarea.to_dict() for tarea in self.tareas], f, ensure_ascii=False, indent=2)

    def cargar_tareas(self):
        """Carga las tareas desde un archivo JSON."""
        try:
            with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
                datos = json.load(f)
                self.tareas = [Tarea.from_dict(item) for item in datos]
        except FileNotFoundError:
            # Si el archivo no existe, creamos uno vacio
            self.guardar_tareas()
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            print(f"Error al cargar las tareas: {e}. Se creara un nuevo archivo.")
            self.tareas = []
            self.guardar_tareas()        


def main():
    """Funcion principal del programa."""
    gestor = GestorTareas()

    while True:
        print("\n=== TODO Manager ===")
        print("1. Agregar Tarea")
        print("2. Listar Tareas")
        print("3. Completar tarea")
        print("4. Eliminar tarea")
        print("5. Salir")

        opcion = input("\nSelecciona una opcion: ")
        
        if opcion == "1":
            titulo = input("Ingresa el titulo de la tarea: ").strip()
            try:
                gestor.agregar_tarea(titulo)
                print("Tarea agregada exitosamente.")
            except ValueError as ve:
                print(f"Error: {ve}")

        elif opcion == "2":
            gestor.listar_tareas()

        elif opcion == "3":
            gestor.listar_tareas()
            if not gestor.tareas:
                continue
            try:
                indice = int(input("Ingresa el numero de la tarea a completar: "))
                if gestor.marcar_completada(indice):
                    print("Tarea marcada como completada.")
                else:
                    print("Numero de tareas invalido.")
            except ValueError:
                print("Por favor ingresa un numero valido.")

        elif opcion == "4":
            gestor.listar_tareas()
            if not gestor.tareas:
                continue
            try:
                indice = int(input("Ingresa el numero de la tarea a eliminar: "))
                if gestor.elimitar_tarea(indice):
                    print("Tarea eliminada exitosamente.")
                else:
                    print("Numero de tareas invalido.")
            except ValueError:
                print("Por favor ingresa un numero valido.")

        elif opcion == "5":
            print("¡Hasta luego!")
            break

        else:
            print("Opcion invalida. Por favor intenta de nuevo.")

if __name__ == "__main__":
    main()
