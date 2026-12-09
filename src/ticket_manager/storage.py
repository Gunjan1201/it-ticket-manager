import json
from pathlib import Path

from pydantic import ValidationError

from ticket_manager.exceptions import StorageError
from ticket_manager.models import Ticket

# Find the project root directory.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define the default storage location.
DEFAULT_DATA_FILE = PROJECT_ROOT / "data" / "tickets.json"


class TicketStorage:
    """Handles reading and writing tickets to JSON."""

    def __init__(self, file_path: Path = DEFAULT_DATA_FILE):
        self.file_path = file_path

    def load_tickets(self) -> list[Ticket]:
        """Load tickets from JSON and convert them into objects."""

        if not self.file_path.exists():
            return []

        try:
            content = self.file_path.read_text(encoding="utf-8")

            if not content.strip():
                return []

            data = json.loads(content)

            if not isinstance(data, list):
                raise StorageError("Ticket data must contain a JSON list.")

            return [Ticket.model_validate(item) for item in data]

        except (OSError, json.JSONDecodeError, ValidationError) as error:
            raise StorageError(f"Unable to load tickets: {error}") from error

    def save_tickets(self, tickets: list[Ticket]) -> None:
        """Convert tickets into JSON and save them."""

        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)

            data = [ticket.model_dump(mode="json") for ticket in tickets]

            json_content = json.dumps(data, indent=4)

            temporary_file = self.file_path.with_suffix(".tmp")

            temporary_file.write_text(json_content, encoding="utf-8")

            temporary_file.replace(self.file_path)

        except (OSError, TypeError, ValueError) as error:
            raise StorageError(f"Unable to save tickets: {error}") from error
