import pytest

from ticket_manager.exceptions import InvalidTicketOperationError, TicketNotFoundError
from ticket_manager.models import TicketCreate, TicketUpdate
from ticket_manager.services import TicketService
from ticket_manager.storage import TicketStorage


@pytest.fixture
def service(tmp_path):

    storage = TicketStorage(tmp_path / "tickets.json")

    return TicketService(storage)


def create_sample_ticket(service):

    return service.create_ticket(
        TicketCreate(
            title="Laptop not working",
            description="Laptop does not start",
            requested_by="John",
            priority="High",
        )
    )


def test_create_ticket(service):

    ticket = create_sample_ticket(service)

    assert ticket.id == 1001
    assert ticket.priority == "High"
    assert ticket.status == "Open"


def test_get_ticket(service):

    created = create_sample_ticket(service)

    ticket = service.get_ticket(created.id)

    assert ticket.id == created.id


def test_ticket_not_found(service):

    with pytest.raises(TicketNotFoundError):
        service.get_ticket(9999)


def test_filter_by_priority(service):

    create_sample_ticket(service)

    results = service.filter_tickets(priority="High")

    assert len(results) == 1


def test_assign_ticket(service):

    ticket = create_sample_ticket(service)

    assigned = service.assign_ticket(ticket.id, "Alex")

    assert assigned.assigned_to == "Alex"
    assert assigned.status == "In Progress"


def test_update_ticket(service):

    ticket = create_sample_ticket(service)

    updated = service.update_ticket(ticket.id, TicketUpdate(priority="Critical"))

    assert updated.priority == "Critical"


def test_close_ticket(service):

    ticket = create_sample_ticket(service)

    closed = service.close_ticket(ticket.id)

    assert closed.status == "Closed"


def test_cannot_update_closed_ticket(service):

    ticket = create_sample_ticket(service)

    service.close_ticket(ticket.id)

    with pytest.raises(InvalidTicketOperationError):
        service.update_ticket(ticket.id, TicketUpdate(priority="Low"))


def test_delete_ticket(service):

    ticket = create_sample_ticket(service)

    service.delete_ticket(ticket.id)

    assert service.get_all_tickets() == []


def test_ticket_persists_after_restart(tmp_path):

    file_path = tmp_path / "tickets.json"

    first_service = TicketService(TicketStorage(file_path))

    created = create_sample_ticket(first_service)

    # Simulate starting the application again.
    second_service = TicketService(TicketStorage(file_path))

    loaded = second_service.get_ticket(created.id)

    assert loaded.title == created.title
    assert loaded.priority == created.priority
