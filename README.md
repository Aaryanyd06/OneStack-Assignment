# Dynamic PDF Data Extraction & Storage System

A full-stack application that allows users to upload PDF documents (Invoices, Balance Sheets, Financial Reports, etc.), extract structured tabular data, dynamically store it in a database, and explore the extracted data through REST APIs and a web interface.

The system automatically adapts to new PDF formats by updating the database schema at runtime based on extracted JSON keys.

---

## Features

- Upload PDFs through REST API or Web UI
- Extract tables from PDFs using Camelot
- Convert extracted tables into structured JSON
- Dynamically create and update SQL tables
- Store multiple PDFs and their extracted tables
- View extracted tables in a React frontend
- Analyze numeric columns via API
- No manual database migrations required

---

## Tech Stack

**Frontend**
- React
- Fetch API
- Custom CSS

**Backend**
- Python
- Flask
- SQLAlchemy

**Database**
- MySQL

**PDF Processing**
- Camelot (lattice + stream modes)

---

## Project Structure

project-root/
│
├── backend/
│ ├── app.py
│ ├── database.py
│ ├── pdf_parser.py
│ ├── schema_manager.py
│ ├── uploads/
│ ├── requirements.txt
│
├── frontend/
│ ├── src/
│ │ ├── components/
│ │ │ ├── PdfExplorer.js
│ │ │ └── TableViewer.js
│ │ ├── api.js
│ │ ├── App.js
│ │ ├── theme.css
│ │ └── App.css
│ ├── package.json
│
└── README.md


---

## Local Setup Instructions

### Prerequisites

Ensure the following are installed on your system:

- Python 3.9 or later
- Node.js 18 or later
- MySQL 8.0 or later
- Ghostscript (required by Camelot)

#### Install Ghostscript

**Ubuntu**
```bash
sudo apt install ghostscript
Mac (Homebrew)

brew install ghostscript
Windows
Download from: https://www.ghostscript.com/download/

Backend Setup (Flask)
cd backend
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
Database Configuration
Create a MySQL database:

CREATE DATABASE pdf_data;
Update database.py if required:

DB_URL = "mysql+pymysql://<username>:<password>@localhost:3306/pdf_data"
Run Backend Server
python app.py
Backend runs at:

http://127.0.0.1:5000
Frontend Setup (React)
cd frontend
npm install
npm start
Frontend runs at:

http://localhost:3000
API Documentation
Upload PDF & Extract Tables
Endpoint

POST /upload
Request

Content-Type: multipart/form-data

Field: file (PDF)

Response

{
  "pdf_name": "invoice",
  "tables": ["invoice_table1", "invoice_table2"]
}
List Uploaded PDFs and Tables
Endpoint

GET /pdfs
Response

{
  "invoice": ["invoice_table1"],
  "balance_sheet": ["balance_sheet_table1"]
}
Fetch Table Data
Endpoint

GET /table/<table_name>
Response

{
  "columns": ["date", "amount", "description"],
  "rows": [
    {
      "date": "2023-01-01",
      "amount": "5000",
      "description": "Sales"
    }
  ]
}
Analyze Table Data
Endpoint

GET /table/<table_name>/analysis
Response

{
  "rows": 10,
  "columns": ["amount"],
  "numeric_columns": ["amount"],
  "stats": {
    "amount": {
      "min": 100,
      "max": 9000,
      "avg": 3500
    }
  }
}
Dynamic Schema Design
Tables are created dynamically using extracted JSON keys

New keys in subsequent uploads automatically alter the table schema

All data is stored as TEXT for flexibility

No predefined schema or migrations required

