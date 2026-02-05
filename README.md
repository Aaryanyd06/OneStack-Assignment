# Dynamic PDF Data Extraction & Storage System

## 📦 Submission Artifacts

- **Source Code (ZIP):**  
  🔗 https://drive.google.com/file/d/1l7sewAchRzJTa8X7YpYJA5nRBEBUMvMS/view?usp=sharing

- **Application Walkthrough (Video):**  
  🎬 https://drive.google.com/file/d/1kn6U-2vAkN8XS7s453_EvaAiHFh3FRb8/view?usp=sharing  

A complete full-stack system that allows users to upload PDF documents (Invoices, Balance Sheets, Financial Reports, etc.), automatically extract tabular data, dynamically store it in a database, and explore the extracted data through REST APIs and a web interface.

The system is designed to be **schema-agnostic and fully dynamic**, meaning it can handle PDFs with unknown or changing structures without manual database migrations.

---

## Description

This project is an **automated PDF data-extraction pipeline** that performs the following:

- Accepts PDF uploads via API or frontend UI
- Extracts tables from PDFs
- Converts extracted tables into structured JSON
- Dynamically creates SQL tables based on extracted keys
- Automatically updates table schemas when new keys appear
- Stores all extracted data in a relational database
- Exposes clean REST APIs to retrieve and analyze stored data
- Provides a minimal React frontend to explore PDFs and tables

The system is built to work with **any semi-structured PDF**, without requiring predefined schemas.

---

## 🚀 Features

### ✔ Automatic Table Extraction  
Uses **Camelot** (lattice + stream modes) to extract tables from text-based PDFs.

### ✔ Dynamic Schema Creation  
Each extracted table dynamically creates or updates a corresponding SQL table based on column names found in the PDF.

### ✔ Schema Auto-Evolution  
If a new PDF introduces new columns, the system automatically alters the existing table to accommodate them.

### ✔ Clean JSON Conversion  
Extracted tables are converted into normalized JSON before being inserted into the database.

### ✔ REST APIs  
APIs to upload PDFs, list extracted tables, retrieve table data, and analyze numeric columns.

### ✔ Minimal React Frontend  
A simple UI to:
- Upload PDFs
- View extracted PDFs
- Browse extracted tables
- View table data

### ✔ Data Analysis API  
Provides an API endpoint to analyze extracted table data by dynamically detecting numeric columns and computing summary statistics such as minimum, maximum, and average values.


---

## 🏗 System Architecture

PDF Upload
↓
PDF Table Extraction (Camelot)
↓
JSON Conversion & Cleaning
↓
Dynamic SQL Table Creation
↓
MySQL Database
↓
REST APIs
↓
React Frontend


---

## 🧠 How Dynamic Tables Work (Core Logic)

1. **PDF Upload**  
   User uploads a PDF via `/upload`.

2. **Table Extraction**  
   Camelot extracts all tables from the PDF.

3. **Data Normalization**  
   - First row → headers  
   - Remaining rows → row data  
   - Headers sanitized for SQL compatibility  

4. **Dynamic Table Creation**  
   Each table is stored as:
<pdf_name>_table1
<pdf_name>_table2


5. **Schema Update**  
- If new columns appear later, `ALTER TABLE` is applied automatically.
- No migrations or predefined schemas are required.

6. **Data Insertion**  
Rows are inserted into their respective tables.

---

## 🧪 API Documentation

### ▶ Upload PDF

`POST /upload`

**Request**
- Content-Type: `multipart/form-data`
- Field: `file` (PDF)

**Response**
```json
{
"pdf_name": "invoice",
"tables": ["invoice_table1", "invoice_table2"]
}
▶ List All PDFs and Tables
GET /pdfs

Response

{
  "invoice": ["invoice_table1"],
  "balance_sheet": ["balance_sheet_table1"]
}
▶ Fetch Table Data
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

▶ Analyze Extracted Table Data

`GET /table/<table_name>/analysis`

This endpoint analyzes the extracted data and returns:
- total number of rows
- numeric columns detected dynamically
- basic statistics (min, max, average)

**Response**
```json
{
  "table": "invoice_table1",
  "row_count": 10,
  "numeric_columns": ["amount", "tax"],
  "analysis": {
    "amount": {
      "min": 100,
      "max": 9000,
      "avg": 3500
    }
  }
}

🖥 Frontend Overview
The React frontend provides:

PDF upload interface

List of uploaded PDFs

Clickable extracted tables

Tabular display of stored data

Frontend communicates with backend exclusively through REST APIs.

📂 Project Structure
project-root/
│
├── backend/
│   ├── app.py
│   ├── database.py
│   ├── pdf_parser.py
│   ├── schema_manager.py
│   ├── uploads/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── PdfExplorer.js
│   │   │   └── TableViewer.js
│   │   ├── api.js
│   │   ├── App.js
│   │   ├── theme.css
│   │   └── App.css
│   └── package.json
│
└── README.md
⚙ Installation & Local Setup
Prerequisites
Python 3.9+

Node.js 18+

MySQL 8+

Ghostscript (required by Camelot)

Backend Setup
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
Create database:

CREATE DATABASE pdf_data;
Run backend:

python app.py
Backend runs on:

http://127.0.0.1:5000
Frontend Setup
cd frontend
npm install
npm start
Frontend runs on:

http://localhost:3000