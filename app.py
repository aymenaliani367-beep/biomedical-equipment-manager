import json
from pathlib import Path
from datetime import date

FILE = Path("equipment.json")

def load():
    if FILE.exists():
        return json.loads(FILE.read_text())
    return []

def save():
    FILE.write_text(json.dumps(equipment, indent=4))

equipment = load()

def add_equipment():
    device = {
        "id": max((d["id"] for d in equipment), default=0) + 1,
        "name": input("Equipment name: "),
        "model": input("Model: "),
        "serial": input("Serial number: "),
        "department": input("Department: "),
        "history": []
    }
    equipment.append(device)
    save()
    print("Equipment added successfully!")

def show_equipment():
    if not equipment:
        print("No equipment registered.")
    for device in equipment:
        print(json.dumps(device, indent=2))

def record_service(service_type):
    serial = input("Serial number: ")
    for device in equipment:
        if device["serial"] == serial:
            device["history"].append({
                "type": service_type,
                "date": str(date.today()),
                "details": input("Service details: ")
            })
            save()
            print("Service recorded successfully!")
            return
    print("Equipment not found.")

while True:
    print("\nBIOMEDICAL EQUIPMENT MANAGER")
    print("1. Add equipment")
    print("2. View equipment")
    print("3. Record maintenance")
    print("4. Record repair")
    print("5. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        add_equipment()
    elif choice == "2":
        show_equipment()
    elif choice == "3":
        record_service("Maintenance")
    elif choice == "4":
        record_service("Repair")
    elif choice == "5":
        break
    else:
        print("Invalid option.")
