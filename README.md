
# IT Ticket Manager

A command-line IT support ticket management application
built using Python.

## Features

- Create IT support tickets
- View and search tickets
- Filter by status and priority
- Update ticket details
- Assign tickets to technicians
- Close and delete tickets
- JSON-based persistent storage
- Input validation using Pydantic
- Automated tests using pytest

## Technology Stack

- Python 3.12+
- Pydantic
- uv
- pytest
- Ruff
- JSON

## Installation

Clone the repository:

git clone YOUR_REPOSITORY_URL

Navigate into the project:

cd it-ticket-manager

Install dependencies:

uv sync

## Run the Application

uv run python -m ticket_manager.main

## Run Tests

uv run pytest

## Code Quality

uv run ruff check .

uv run ruff format .

## Project Structure

The application separates:

- Models
- Business logic
- JSON storage
- Command-line interface
- Automated tests
