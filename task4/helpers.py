from pathlib import Path
from decorators import input_error

def parse_input(user_input):
    """Parse user input into command and arguments."""
    parts = user_input.strip().split()
    if not parts:
        return "", []

    command, *args = parts
    return command.lower(), args


@input_error
def add_contact(args, contacts):
    """Add a new contact to the contacts dictionary."""
    name, phone = args  # Raises ValueError if not exactly 2 arguments
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    """Change an existing contact's phone number."""
    name, phone = args  # Raises ValueError if not exactly 2 arguments
    if name not in contacts:
        raise KeyError(name)
    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args, contacts):
    """Show the phone number for a specific contact."""
    name = args[0]  # Raises IndexError if no arguments provided
    if name not in contacts:
        raise KeyError(name)
    return contacts[name]


@input_error
def show_all(contacts):
    """Display all saved contacts."""
    if not contacts:
        return "No contacts saved."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def load_contacts(file_path):
    """Load contacts from a file."""
    path = Path(file_path)
    if not path.exists():
        return {}

    contacts = {}
    with path.open("r", encoding="utf-8") as file:
        for line in file:
            record = line.strip()
            if not record:
                continue

            name, phone = record.split("\t", 1)
            contacts[name] = phone

    return contacts


def save_contacts(file_path, contacts):
    """Save contacts to a file."""
    path = Path(file_path)
    with path.open("w", encoding="utf-8") as file:
        for name, phone in contacts.items():
            file.write(f"{name}\t{phone}\n")
