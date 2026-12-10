# Formulario CRUD

from pathlib import Path
import sys

FILE_PATH = Path("friendsContact.txt")
DELIMITER = "!"

def ensure_file_exists(path: Path = FILE_PATH) -> None:
    """Crea el archivo de contacto si no existe."""
    if not path.exists():
        path.touch()

def read_contacts(path: Path = FILE_PATH) -> list[tuple[str, int]]:
    """Lee y analiza registros (nombre, número) desde el archivo de contactos."""
    ensure_file_exists(path)
    contacts: list[tuple[str, int]] = []

    with path.open("r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if not clean_line:
                continue

            parts = clean_line.split(DELIMITER, maxsplit=1)
            if len(parts) != 2:
                raise ValueError(f"Registro mal formado en {path}: {clean_line!r}")

            name = parts[0]
            number = int(parts[1])
            contacts.append((name, number))

    return contacts

def write_contacts(contacts: list[tuple[str, int]], path: Path = FILE_PATH) -> None:
    """Escribe todos los registros (nombre, número) de vuelta al archivo de contactos."""
    with path.open("w", encoding="utf-8") as file:
        for name, number in contacts:
            file.write(f"{name}{DELIMITER}{number}\n")

def add_friend(new_name: str, new_number: int, path: Path = FILE_PATH) -> None:
    """Agrega un nuevo contacto si ni el nombre ni el número ya existen."""
    contacts = read_contacts(path)

    exists = any(
        name == new_name or number == new_number
        for name, number in contacts
    )

    if not exists:
        contacts.append((new_name, new_number))
        write_contacts(contacts, path)
        print("Amigo agregado.")
    else:
        print("El nombre o número de contacto ya existe.")

def display_friends(path: Path = FILE_PATH) -> None:
    """Muestra todos los contactos almacenados en el archivo."""
    contacts = read_contacts(path)

    for name, number in contacts:
        print(f"Nombre: {name}")
        print(f"Número de Contacto: {number}\n")

def update_friend(target_name: str, new_number: int, path: Path = FILE_PATH) -> None:
    """Actualiza el número de teléfono de un contacto existente."""
    contacts = read_contacts(path)
    updated = False
    new_contacts: list[tuple[str, int]] = []

    for name, number in contacts:
        if name == target_name:
            new_contacts.append((name, new_number))
            updated = True
        else:
            new_contacts.append((name, number))

    if updated:
        write_contacts(new_contacts, path)
        print("Amigo actualizado.")
    else:
        print("El nombre no existe.")

def delete_friend(target_name: str, path: Path = FILE_PATH) -> None:
    """Elimina un contacto existente por nombre."""
    contacts = read_contacts(path)
    remaining_contacts = [
        (name, number)
        for name, number in contacts
        if name != target_name
    ]

    if len(remaining_contacts) < len(contacts):
        write_contacts(remaining_contacts, path)
        print("Amigo eliminado.")
    else:
        print("El nombre no existe.")

def main(args: list[str]) -> None:
    if not args:
        print(
            "Uso:\n"
            "  py friends_contact.py add <Nombre> <Numero>\n"
            "  py friends_contact.py display\n"
            "  py friends_contact.py update <Nombre> <NuevoNumero>\n"
            "  py friends_contact.py delete <Nombre>"
        )
        return

    command = args[0].lower()

    try:
        if command == "add" and len(args) == 3:
            name = args[1]
            number = int(args[2])
            add_friend(name, number)
        elif command == "display" and len(args) == 1:
            display_friends()
        elif command == "update" and len(args) == 3:
            name = args[1]
            number = int(args[2])
            update_friend(name, number)
        elif command == "delete" and len(args) == 2:
            name = args[1]
            delete_friend(name)
        else:
            print("Invalid command or arguments.")
    except ValueError as exc:
        print(f"Invalid input or file format: {exc}")
    except OSError as exc:
        print(f"File error: {exc}")

if __name__ == "__main__":
    main(sys.argv[1:])