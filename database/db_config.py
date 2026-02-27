import os

# Basic MySQL connection settings for the project.
# Override these with environment variables in your system or a .env loader
# so you don't hard-code secrets in the codebase.
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "Mahateja@123"),
    "database": os.getenv("DB_NAME", "insurance_db"),
}

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Mahateja@123",
    "database": "insurance_ai"
}