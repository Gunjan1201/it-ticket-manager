class TicketNotFoundError(Exception):
    """Raised when a requested ticket does not exist."""


class InvalidTicketOperationError(Exception):
    """Raised when an operation is not allowed."""


class StorageError(Exception):
    """Raised when ticket storage cannot be read or written."""
