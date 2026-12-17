"""Admin screens."""

from services.user_service import UserService
from utils.errors import RecordNotFoundError, TrekError
from utils.validators import (get_email, get_menu_choice,
                              get_new_password, get_text)

ACTIONS = ("View", "Create", "Update", "Deactivate", "Reactivate", "Back")
RECORD_FILES = {3: "treks.json", 4: "bookings.json", 5: "permits.json"}


def create(admin, auth, role):
    if role is None:
        roles = ("trekker", "agency", "officer")
        role = roles[get_menu_choice(("Trekker", "Agency", "Officer")) - 1]
    details = {"name": get_text("Name: "), "email": get_email(),
               "password": get_new_password()}
    if role == "agency":
        details["phone"] = get_text("Phone: ")
        details["address"] = get_text("Address: ")
    auth.create_account(admin, role, **details)
    print("Account created.")


def show(admin, service, role):
    for user_id, name, email, user_role, active in service.list_users(
            admin, role):
        status = "active" if active else "inactive"
        print(f"{user_id} | {name} | {email} | {user_role} | {status}")
        if role == "agency":
            agency_id, record = service.get_agency(admin, user_id)
            print(f"    {agency_id} | {record['phone']} | "
                  f"{record['address']}")


def manage(admin, auth, service, role=None):
    while True:
        choice = get_menu_choice(ACTIONS)
        if choice == 6:
            return
        try:
            if choice == 1:
                show(admin, service, role)
                continue
            if choice == 2:
                create(admin, auth, role)
                continue
            user_id = get_text("User ID: ").upper()
            ids = {row[0] for row in service.list_users(admin, role)}
            if user_id not in ids:
                raise RecordNotFoundError("No such ID in this list.")
            if choice == 3:
                name = input("New name (blank to keep): ").strip()
                email = (get_email() if input(
                    "Change email? (y/n): ").lower() == "y" else "")
                service.update_user(admin, user_id, name, email)
                if role == "agency":
                    service.update_agency(
                        admin, user_id,
                        input("New phone (blank to keep): ").strip(),
                        input("New address (blank to keep): ").strip())
            else:
                service.set_active(admin, user_id, choice == 5)
            print("Saved.")
        except TrekError as error:
            print(error)


def run_admin_menu(admin, auth):
    service = UserService()
    while True:
        print(f"\n=== ADMIN DASHBOARD: {admin.name} ===")
        choice = get_menu_choice(admin.get_menu_options())
        if choice == 7:
            return
        if choice == 1:
            manage(admin, auth, service)
        elif choice == 2:
            manage(admin, auth, service, "agency")
        elif choice in RECORD_FILES:
            records = service.view_records(admin, RECORD_FILES[choice])
            for record_id, record in records.items():
                print(record_id, record)
            if not records:
                print("No records yet.")
        else:
            print("Reports will be built in Stage 9.")