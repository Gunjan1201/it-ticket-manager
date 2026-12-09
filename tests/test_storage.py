
import pytest

from ticket_manager.exceptions import StorageError
from ticket_manager.models import Ticket
from ticket_manager.storage import TicketStorage


def sample_ticket():

    return Ticket(
        id=1001,
        title="Laptop not working",
        description="Laptop does not start",
        requested_by="John",
        priority="High",
    )


def test_save_and_load_tickets(tmp_path):

    file_path = tmp_path / "tickets.json"

    storage = TicketStorage(file_path)

    original_ticket = sample_ticket()

    storage.save_tickets([original_ticket])

    loaded_tickets = storage.load_tickets()

    assert len(loaded_tickets) == 1
    assert loaded_tickets[0].id == 1001
    assert loaded_tickets[0].title == "Laptop not working"


def test_load_missing_file(tmp_path):

    file_path = tmp_path / "missing.json"

    storage = TicketStorage(file_path)

    tickets = storage.load_tickets()

    assert tickets == []


def test_load_corrupted_json(tmp_path):

    file_path = tmp_path / "tickets.json"

    file_path.write_text("{invalid json", encoding="utf-8")

    storage = TicketStorage(file_path)

    with pytest.raises(StorageError):
        storage.load_tickets()


def test_load_empty_file(tmp_path):

    file_path = tmp_path / "tickets.json"

    file_path.write_text("", encoding="utf-8")

    storage = TicketStorage(file_path)

    assert storage.load_tickets() == []
