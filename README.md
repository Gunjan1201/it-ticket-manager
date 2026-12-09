# IT Ticket Management System

A command-line IT support ticket management application built with Python. It allows IT support teams to create, track, assign, update, filter and manage support tickets while storing ticket records locally in JSON format.

This project was developed to practise core Python programming and software engineering concepts through a practical IT support use case.

## Features

- **Create tickets:** Record issues with a title, description, requester and priority.
- **View tickets:** Display all tickets or retrieve an individual ticket using its ID.
- **Search and filter:** Find tickets and filter them by status or priority.
- **Update tickets:** Modify ticket information and track status changes.
- **Assign technicians:** Assign tickets to IT support technicians.
- **Close and delete tickets:** Manage ticket lifecycles and remove records when required.
- **Data persistence:** Store and retrieve ticket records using JSON.
- **Input validation:** Validate ticket information using Pydantic.
- **Error handling:** Handle invalid input, missing tickets and storage errors.
- **Automated testing:** Verify application functionality using pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Core application development |
| Pydantic | Data modelling and validation |
| JSON | Local data storage |
| pathlib | File and directory management |
| uv | Dependency and environment management |
| pytest | Automated testing |
| Ruff | Code linting and formatting |
| Git | Version control |

## Project Structure

```text
it-ticket-manager/
│
├── data/
│   └── tickets.json
│
├── src/
│   └── ticket_manager/
│       ├── __init__.py
│       ├── main.py
│       ├── models.py
│       ├── storage.py
│       ├── services.py
│       └── exceptions.py
│
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   ├── test_storage.py
│   └── test_services.py
│
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

### Module Responsibilities

- `main.py` – Handles the command-line interface and user interaction.
- `models.py` – Defines ticket data models, field types and validation rules.
- `storage.py` – Handles JSON file reading, writing and data persistence.
- `services.py` – Contains ticket management operations and business logic.
- `exceptions.py` – Defines custom exceptions for application errors.
- `tests/` – Contains automated tests for models, storage and services.

## Getting Started

### Prerequisites

- Python 3.12 or later
- uv package manager
- Git (optional, for version control)

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/it-ticket-manager.git
cd it-ticket-manager
```

### 2. Install dependencies

```bash
uv sync
```

This creates the project environment and installs the dependencies defined in `pyproject.toml` and `uv.lock`.

### 3. Run the application

```bash
uv run python -m ticket_manager.main
```

The application will display a command-line menu where you can manage IT support tickets.

## Running Tests

Run the automated test suite:

```bash
uv run pytest -v
```

Run Ruff to check code quality:

```bash
uv run ruff check .
```

Check code formatting:

```bash
uv run ruff format --check .
```

Automatically format the project:

```bash
uv run ruff format .
```

## Data Storage

Ticket records are stored locally in `data/tickets.json`.

The application uses JSON serialization to convert Python ticket objects into JSON data and deserialization to load stored records back into Python objects.

The data file is created automatically when tickets are saved. If the file does not exist, the application starts with an empty ticket list.

**Note:** This project uses local JSON storage for learning and development. It is not designed for concurrent access by multiple users.

## Learning Objectives

This project provides practical experience with:

- Python classes, objects and functions
- Lists, dictionaries and data structures
- Type hints and Pydantic models
- Data validation and exception handling
- File handling and JSON serialization
- Object-oriented programming
- Modular application design
- Dependency injection
- Unit testing with pytest
- Dependency management with uv
- Code quality and formatting with Ruff

## Future Improvements

Potential enhancements include:

- Add ticket categories such as Hardware, Software, Network and Access.
- Implement ticket comments and status history.
- Introduce ticket due dates and SLA tracking.
- Add technician and user management.
- Replace JSON storage with PostgreSQL.
- Build REST APIs using FastAPI.
- Add authentication and role-based access control.
- Introduce automated ticket prioritization.

## Author

**Gunjankumar Bhoi**

---

*Built as a hands-on Python project focused on practical IT support workflows and software engineering fundamentals.*
