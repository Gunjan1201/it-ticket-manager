from pydantic import ValidationError

from ticket_manager.exceptions import (
    InvalidTicketOperationError,
    StorageError,
    TicketNotFoundError,
)
from ticket_manager.models import Priority, TicketCreate, TicketStatus, TicketUpdate
from ticket_manager.services import TicketService
from ticket_manager.storage import TicketStorage


def display_menu() -> None:
    """Display the application menu."""

    print("\n" + "=" * 45)
    print("       IT TICKET MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1. Create Ticket")
    print("2. View All Tickets")
    print("3. Search Ticket")
    print("4. Filter Tickets")
    print("5. Update Ticket")
    print("6. Assign Ticket")
    print("7. Close Ticket")
    print("8. Delete Ticket")
    print("9. Exit")

    print("=" * 45)


def display_ticket(ticket) -> None:
    """Display individual ticket information."""

    print("\n" + "-" * 45)

    print(f"Ticket ID:    {ticket.id}")
    print(f"Title:        {ticket.title}")
    print(f"Description:  {ticket.description}")
    print(f"Requested By: {ticket.requested_by}")
    print(f"Priority:     {ticket.priority}")
    print(f"Status:       {ticket.status}")
    print(f"Assigned To:  {ticket.assigned_to or 'Unassigned'}")
    print(f"Created At:   {ticket.created_at}")

    print("-" * 45)


def create_ticket(service: TicketService) -> None:
    """Collect information and create a ticket."""

    print("\n--- Create New Ticket ---")

    title = input("Enter ticket title: ")
    description = input("Enter description: ")
    requested_by = input("Enter requester name: ")

    priority = input("Enter priority (Low/Medium/High/Critical): ").strip().title()

    if not priority:
        priority = "Medium"

    data = TicketCreate(
        title=title,
        description=description,
        requested_by=requested_by,
        priority=priority,
    )

    ticket = service.create_ticket(data)

    print("\nTicket created successfully!")
    display_ticket(ticket)


def view_all_tickets(service: TicketService) -> None:
    """Display all tickets."""

    tickets = service.get_all_tickets()

    if not tickets:
        print("\nNo tickets found.")
        return

    print(f"\nTotal tickets: {len(tickets)}")

    for ticket in tickets:
        display_ticket(ticket)


def search_ticket(service: TicketService) -> None:
    """Search for a ticket by ID."""

    ticket_id = int(input("\nEnter ticket ID: "))

    ticket = service.get_ticket(ticket_id)

    display_ticket(ticket)


def filter_tickets(service: TicketService) -> None:
    """Filter tickets by status and priority."""

    print("\n--- Filter Tickets ---")

    print("Available statuses:")
    print("Open, In Progress, Resolved, Closed")

    status = input("Enter status or press Enter to skip: ").strip()

    if status:
        status = " ".join(word.capitalize() for word in status.split())

        if status not in TicketStatus.__args__:
            raise ValueError("Invalid ticket status.")

    priority = input("Enter priority or press Enter to skip: ").strip().title()

    if priority and priority not in Priority.__args__:
        raise ValueError("Invalid ticket priority.")

    results = service.filter_tickets(status=status or None, priority=priority or None)

    if not results:
        print("\nNo matching tickets found.")
        return

    print(f"\nMatching tickets: {len(results)}")

    for ticket in results:
        display_ticket(ticket)


def update_ticket(service: TicketService) -> None:
    """Update ticket details."""

    print("\n--- Update Ticket ---")

    ticket_id = int(input("Enter ticket ID: "))

    print("Leave a field empty to keep its current value.")

    title = input("New title: ").strip()
    description = input("New description: ").strip()
    priority = input("New priority: ").strip().title()

    updates = {}

    if title:
        updates["title"] = title

    if description:
        updates["description"] = description

    if priority:
        updates["priority"] = priority

    if not updates:
        print("\nNo changes entered.")
        return

    data = TicketUpdate(**updates)

    ticket = service.update_ticket(ticket_id, data)

    print("\nTicket updated successfully!")
    display_ticket(ticket)


def assign_ticket(service: TicketService) -> None:
    """Assign a ticket to a technician."""

    print("\n--- Assign Ticket ---")

    ticket_id = int(input("Enter ticket ID: "))

    technician = input("Enter technician name: ")

    ticket = service.assign_ticket(ticket_id, technician)

    print("\nTicket assigned successfully!")
    display_ticket(ticket)


def close_ticket(service: TicketService) -> None:
    """Close a ticket."""

    print("\n--- Close Ticket ---")

    ticket_id = int(input("Enter ticket ID: "))

    ticket = service.close_ticket(ticket_id)

    print("\nTicket closed successfully!")
    display_ticket(ticket)


def delete_ticket(service: TicketService) -> None:
    """Delete a ticket."""

    print("\n--- Delete Ticket ---")

    ticket_id = int(input("Enter ticket ID: "))

    confirmation = (
        input("Are you sure you want to delete this ticket? (y/n): ").strip().lower()
    )

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    service.delete_ticket(ticket_id)

    print("\nTicket deleted successfully!")


def main() -> None:
    """Start and run the application."""

    try:
        storage = TicketStorage()
        service = TicketService(storage)

    except StorageError as error:
        print(f"\nStorage initialization failed: {error}")
        return

    print("\nWelcome to IT Ticket Manager!")

    while True:
        display_menu()

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                create_ticket(service)

            elif choice == "2":
                view_all_tickets(service)

            elif choice == "3":
                search_ticket(service)

            elif choice == "4":
                filter_tickets(service)

            elif choice == "5":
                update_ticket(service)

            elif choice == "6":
                assign_ticket(service)

            elif choice == "7":
                close_ticket(service)

            elif choice == "8":
                delete_ticket(service)

            elif choice == "9":
                print("\nThank you for using IT Ticket Manager!")
                break

            else:
                print("\nInvalid menu choice. Try again.")

        except ValueError as error:
            print(f"\nInvalid input: {error}")

        except ValidationError as error:
            print("\nTicket validation failed:")
            print(error)

        except TicketNotFoundError as error:
            print(f"\n{error}")

        except InvalidTicketOperationError as error:
            print(f"\nOperation not allowed: {error}")

        except StorageError as error:
            print(f"\nStorage error: {error}")

        except KeyboardInterrupt:
            print("\nApplication interrupted.")
            break

        

if __name__ == "__main__":
    main()
