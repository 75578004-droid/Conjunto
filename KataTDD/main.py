from src.logica.Conjunto import Conjunto


def main():
    """Función principal para probar la clase Conjunto"""
    # Ejemplo de uso
    conjunto = Conjunto([2, 4, 8, 9, 10, 15])
    print(f"Promedio del conjunto: {conjunto.promedio()}")


if __name__ == "__main__":
    main()
