from datetime import UTC, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Priority = Literal["Low", "Medium", "High", "Critical"]
TicketStatus = Literal["Open", "In Progress", "Resolved", "Closed"]


class Ticket(BaseModel):
    """Represents an IT support ticket."""

    model_config = ConfigDict(validate_assignment=True)

    id: int
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10)
    requested_by: str = Field(min_length=2)
    priority: Priority = "Medium"
    status: TicketStatus = "Open"
    assigned_to: str | None = None

    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class TicketCreate(BaseModel):
    """Data required to create a ticket."""

    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10)
    requested_by: str = Field(min_length=2)
    priority: Priority = "Medium"


class TicketUpdate(BaseModel):
    """Fields that can be updated on a ticket."""

    title: str | None = Field(default=None, min_length=5, max_length=100)
    description: str | None = Field(default=None, min_length=10)
    priority: Priority | None = None
    status: TicketStatus | None = None
