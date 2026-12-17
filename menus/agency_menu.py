"""Agency screens."""

from models.trek_package import DIFFICULTIES, PERMIT_TYPES
from services.trek_service import TrekService
from utils.errors import TrekError
from utils.validators import get_menu_choice, get_positive_int, get_text

FIELDS = ("name", "route", "days", "price", "max_group",
          "difficulty", "permit_type")
CHOICES = {"difficulty": DIFFICULTIES, "permit_type": PERMIT_TYPES}


def ask(field):
    """Ask for one trek value in the right way."""
    label = field.replace("_", " ").capitalize()
    if field in CHOICES:
        print(f"{label}:")
        return CHOICES[field][get_menu_choice(CHOICES[field]) - 1]
    if field in ("days", "price", "max_group"):
        return get_positive_int(f"{label}: ")
    return get_text(f"{label}: ")


def show_treks(treks):
    if not treks:
        print("You have no packages yet.")
    for t in treks:
        status = "active" if t.active else "inactive"
        print(f"{t.trek_id} | {t.name} | {t.route} | {t.days} days | "
              f"NPR {t.price} | max {t.max_group} | {t.difficulty} | "
              f"{t.permit_type} | {status}")


def run_agency_menu(agency):
    service = TrekService()
    while True:
        print(f"\n=== AGENCY DASHBOARD: {agency.name} ===")
        choice = get_menu_choice(agency.get_menu_options())
        if choice == 9:
            return
        try:
            if choice == 1:
                details = {field: ask(field) for field in FIELDS}
                print("Added", service.create(agency, details))
            elif choice == 2:
                show_treks(service.list_own(agency))
            elif choice == 3:
                trek_id = get_text("Trek ID: ").upper()
                field = FIELDS[get_menu_choice(FIELDS) - 1]
                service.update(agency, trek_id, {field: ask(field)})
                print("Updated.")
            elif choice == 4:
                trek_id = get_text("Trek ID: ").upper()
                if input("Are you sure? (y/n): ").lower() == "y":
                    print(service.delete(agency, trek_id))
            elif choice == 8:
                print(f"{agency.agency_id} | {agency.name} | "
                      f"{agency.email} | {agency.phone} | {agency.address}")
            else:
                print("Booking features come in Stage 9.")
        except (TrekError, ValueError) as error:
            print(error)