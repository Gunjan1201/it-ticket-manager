from ticket_manager.exceptions import InvalidTicketOperationError, TicketNotFoundError
from ticket_manager.models import (
    Priority,
    Ticket,
    TicketCreate,
    TicketStatus,
    TicketUpdate,
)
from ticket_manager.storage import TicketStorage


class TicketService:
    """Contains business logic for ticket management."""

    def __init__(self, storage: TicketStorage):
        self.storage = storage
        self.tickets: list[Ticket] = storage.load_tickets()

    def _save(self) -> None:
        """Save the current ticket list."""
        self.storage.save_tickets(self.tickets)

    def _find_ticket(self, ticket_id: int) -> Ticket:
        """Find a ticket or raise an error."""

        for ticket in self.tickets:
            if ticket.id == ticket_id:
                return ticket

        raise TicketNotFoundError(f"Ticket {ticket_id} was not found.")

    def create_ticket(self, data: TicketCreate) -> Ticket:
        """Create and save a new ticket."""

        next_id = max((ticket.id for ticket in self.tickets), default=1000) + 1

        ticket = Ticket(id=next_id, **data.model_dump())

        self.tickets.append(ticket)
        self._save()

        return ticket

    def get_all_tickets(self) -> list[Ticket]:
        """Return all tickets."""

        return list(self.tickets)

    def get_ticket(self, ticket_id: int) -> Ticket:
        """Retrieve one ticket."""

        return self._find_ticket(ticket_id)

    def filter_tickets(
        self, status: TicketStatus | None = None, priority: Priority | None = None
    ) -> list[Ticket]:
        """Filter tickets by status and/or priority."""

        results = self.tickets

        if status is not None:
            results = [ticket for ticket in results if ticket.status == status]

        if priority is not None:
            results = [ticket for ticket in results if ticket.priority == priority]

        return list(results)

    def update_ticket(self, ticket_id: int, updates: TicketUpdate) -> Ticket:
        """Update an existing ticket."""

        ticket = self._find_ticket(ticket_id)

        if ticket.status == "Closed":
            raise InvalidTicketOperationError("Closed tickets cannot be updated.")

        update_data = updates.model_dump(exclude_unset=True)

        if not update_data:
            raise InvalidTicketOperationError("No update information was provided.")

        if any(value is None for value in update_data.values()):
            raise InvalidTicketOperationError(
                "Updated fields cannot contain null values."
            )

        for field, value in update_data.items():
            setattr(ticket, field, value)

        self._save()

        return ticket

    def assign_ticket(self, ticket_id: int, technician: str) -> Ticket:
        """Assign a ticket to a technician."""

        ticket = self._find_ticket(ticket_id)

        if ticket.status == "Closed":
            raise InvalidTicketOperationError("Cannot assign a closed ticket.")

        technician = technician.strip()

        if not technician:
            raise InvalidTicketOperationError("Technician name cannot be empty.")

        ticket.assigned_to = technician

        if ticket.status == "Open":
            ticket.status = "In Progress"

        self._save()

        return ticket

    def close_ticket(self, ticket_id: int) -> Ticket:
        """Close an existing ticket."""

        ticket = self._find_ticket(ticket_id)

        if ticket.status == "Closed":
            raise InvalidTicketOperationError("Ticket is already closed.")

        ticket.status = "Closed"

        self._save()

        return ticket

    def delete_ticket(self, ticket_id: int) -> None:
        """Delete a ticket."""

        ticket = self._find_ticket(ticket_id)

        self.tickets.remove(ticket)

        self._save()
