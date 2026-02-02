# Expense Tracker MCP

An MCP (Model Context Protocol) server for tracking and managing personal expenses with categorization and spending analytics.

## Overview

This project provides a Model Context Protocol server that integrates expense tracking capabilities into AI-powered applications. It allows you to add, retrieve, and analyze expenses with support for categories, subcategories, and detailed notes.

## Features

- **Add Expenses**: Record new expenses with date, amount, category, and notes
- **List Expenses**: Retrieve expenses within a date range
- **Spending Summary**: Get expense summaries by category and date range
- **Categorization**: Organize expenses with categories and subcategories
- **Persistent Storage**: SQLite database for reliable data persistence
- **MCP Integration**: Seamless integration with AI applications via Model Context Protocol

## Installation

### Prerequisites
- Python 3.11 or higher
- pip or compatible package manager

### Setup

1. Clone this repository:
```bash
git clone <repository-url>
cd Expense-tracker-MCP
```

2. Install dependencies:
```bash
pip install -e .
```

Or using Poetry (if configured):
```bash
poetry install
```

## Usage

### Starting the MCP Server

```bash
python main.py
```

### Available Tools

#### `add_expense(date, amount, category, subcategory, note)`
Add a new expense to the database.

**Parameters:**
- `date` (str): Date in format YYYY-MM-DD
- `amount` (float): Expense amount
- `category` (str): Expense category
- `subcategory` (str, optional): Subcategory for organization
- `note` (str, optional): Additional notes about the expense

**Example:**
```
add_expense("2025-02-03", 25.50, "Food", "Groceries", "Weekly shopping")
```

#### `list_expenses(start_date, end_date)`
List all expenses within a date range.

**Parameters:**
- `start_date` (str): Start date in format YYYY-MM-DD
- `end_date` (str): End date in format YYYY-MM-DD

**Example:**
```
list_expenses("2025-02-01", "2025-02-28")
```

#### `summarize(start_date, end_date, category)`
Get spending summary by category within a date range.

**Parameters:**
- `start_date` (str): Start date in format YYYY-MM-DD
- `end_date` (str): End date in format YYYY-MM-DD
- `category` (str, optional): Filter by specific category

**Example:**
```
summarize("2025-02-01", "2025-02-28", "Food")
```

## Database Structure

The project uses SQLite with the following schema:

```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    subcategory TEXT DEFAULT '',
    note TEXT DEFAULT ''
)
```

## Project Structure

```
├── main.py              # MCP server implementation and tools
├── pyproject.toml       # Project metadata and dependencies
├── README.md            # This file
├── categories.json      # Category definitions
├── test.py              # Test suite
└── expenses.db          # SQLite database (created on first run)
```

## Configuration

Categories can be configured in `categories.json`. The database file `expenses.db` is automatically created in the project directory on first run.

## Testing

Run the test suite:
```bash
python test.py
```

## Technologies Used

- **FastMCP**: Model Context Protocol server framework
- **SQLite**: Lightweight database for expense storage
- **Python 3.11+**: Core language

## License

This project is provided as-is for personal use and portfolio purposes.

## Contributing

Feel free to fork this project and submit pull requests with improvements.
