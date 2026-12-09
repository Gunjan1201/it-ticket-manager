import pytest
from pydantic import ValidationError

from ticket_manager.models import Ticket, TicketCreate


def test_ticket_creation():

    ticket = Ticket(
        id=1001,
        title="Laptop not working",
        description="Laptop does not start",
        requested_by="John",
    )

    assert ticket.id == 1001
    assert ticket.priority == "Medium"
    assert ticket.status == "Open"
    assert ticket.assigned_to is None


def test_invalid_ticket_title():

    with pytest.raises(ValidationError):
        TicketCreate(
            title="Hi", description="Laptop does not start", requested_by="John"
        )


def test_invalid_priority():

    with pytest.raises(ValidationError):
        TicketCreate(
            title="Laptop not working",
            description="Laptop does not start",
            requested_by="John",
            priority="Urgent",
        )


def test_ticket_has_creation_timestamp():

    ticket = Ticket(
        id=1001,
        title="Laptop not working",
        description="Laptop does not start",
        requested_by="John",
    )

    assert ticket.created_at is not None
