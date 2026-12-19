"""Trekker screens."""

from models.trek_package import DIFFICULTIES
from services.trek_service import TrekService
from utils.errors import TrekError
from utils.validators import get_menu_choice, get_optional_positive_int
from services.booking_service import BookingService
from utils.validators import (get_future_date, get_menu_choice,
                              get_optional_positive_int,
                              get_positive_int, get_text)

from services.permit_service import PermitService

def show_list(treks):
    if not treks:
        print("No treks found.")
    for t in treks:
        print(f"{t.trek_id} | {t.name} | {t.route} | {t.days} days | "
              f"NPR {t.price} | {t.difficulty}")


def show_details(service, trekker, treks):
    """Show full details for a trek chosen from the list above."""
    if not treks:
        return
    trek_id = input("Trek ID for full details (blank to go back): ")
    trek_id = trek_id.strip().upper()
    if not trek_id:
        return
    for t in treks:
        if t.trek_id == trek_id:
            print(f"\n{t.name} ({t.trek_id})")
            print(f"Agency:      {service.agency_name(t.agency_id)}")
            print(f"Route:       {t.route}")
            print(f"Duration:    {t.days} days")
            print(f"Price:       NPR {t.price} per person")
            print(f"Max group:   {t.max_group}")
            print(f"Difficulty:  {t.difficulty}")
            print(f"Permit type: {t.permit_type}")
            return
    print("That ID is not in the list above.")


def search(service, trekker):
    routes = service.routes(trekker)
    print("Available routes:", ", ".join(routes) or "none")
    keyword = input("Name or route contains (blank to skip): ").strip()
    max_price = get_optional_positive_int("Maximum price (blank to skip): ")
    max_days = get_optional_positive_int("Maximum days (blank to skip): ")
    difficulty = ""
    if input("Filter by difficulty? (y/n): ").strip().lower() == "y":
        difficulty = DIFFICULTIES[get_menu_choice(DIFFICULTIES) - 1]
    results = service.search(trekker, keyword, max_price, max_days,
                             difficulty)
    show_list(results)
    show_details(service, trekker, results)

def show_permits(permits):
    if not permits:
        print("You have no permit applications yet.")
    for p in permits:
        line = (f"{p.permit_id} | booking {p.booking_id} | "
                f"{p.permit_type} | {p.status}")
        if p.status == "Rejected":
            line += f" | Reason: {p.rejection_reason}"
        print(line)

def show_bookings(rows):
    if not rows:
        print("You have no bookings yet.")
    for booking, trek_name in rows:
        print(f"{booking.booking_id} | {trek_name} | "
              f"{booking.start_date} | {booking.group_size} people | "
              f"NPR {booking.total_price()} | {booking.status}")

def run_trekker_menu(trekker):
    service = TrekService()
    bookings = BookingService()
    permits = PermitService()
    while True:
        print(f"\n=== TREKKER DASHBOARD: {trekker.name} ===")
        choice = get_menu_choice(trekker.get_menu_options())
        if choice == 10:
            print("Logged out.")
            return
        try:
            if choice == 1:
                treks = service.list_active(trekker)
                show_list(treks)
                show_details(service, trekker, treks)
            elif choice == 2:
                search(service, trekker)
            elif choice == 3:
                show_list(service.list_active(trekker))
                trek_id = get_text("Trek ID to book: ").upper()
                start = get_future_date("Start date (YYYY-MM-DD): ")
                people = get_positive_int("Number of people: ")
                print("Booking requested:",
                      bookings.book(trekker, trek_id, start, people))
            elif choice == 4:
                show_bookings(bookings.list_own(trekker))
            elif choice == 5:
                booking_id = get_text("Booking ID: ").upper()
                start = get_future_date("New start date (YYYY-MM-DD): ")
                people = get_positive_int("New number of people: ")
                bookings.change(trekker, booking_id, start, people)
                print("Booking updated.")
            elif choice == 6:
                booking_id = get_text("Booking ID: ").upper()
                if input("Are you sure? (y/n): ").strip().lower() == "y":
                    bookings.cancel(trekker, booking_id)
                    print("Booking cancelled.")
            elif choice == 7:
                approved = [row for row in bookings.list_own(trekker)
                            if row[0].status == "Approved"]
                if not approved:
                    print("You have no Approved bookings.")
                else:
                    show_bookings(approved)
                    booking_id = get_text("Booking ID to apply for: ").upper()
                    print("Application submitted:",
                          permits.apply(trekker, booking_id))
            elif choice == 8:
                permit_id = get_text("Permit ID to withdraw: ").upper()
                permits.withdraw(trekker, permit_id)
                print("Application withdrawn.")
            elif choice == 9:
                show_permits(permits.list_own(trekker))
        except TrekError as error:
            print(error)