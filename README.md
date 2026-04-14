# Excel to Database Loader

A simple and reusable Python script to load Excel files into a relational database using **Pandas** and **SQLAlchemy**.

The script automatically creates database tables based on the Excel file names and inserts the data accordingly.

---

## 📌 Features

- Reads all Excel files from a specified folder
- Automatically creates tables using the file names
- Supports multiple Excel files in a single run
- Ignores empty files
- Easily configurable for different databases
- Clean and generic structure, ready for reuse

---

## 🛠️ Requirements

- Python **3.9+**
- A relational database (PostgreSQL, MySQL, SQL Server, SQLite, etc.)
- Python libraries:
  - `pandas`
  - `sqlalchemy`
  - Database driver (example: `psycopg` for PostgreSQL)

---

## 📦 Installation

Install the required Python packages:

```bash
pip install pandas sqlalchemy psycopg
