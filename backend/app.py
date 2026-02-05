from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from sqlalchemy import text
from database import engine

from pdf_parser import extract_tables
from schema_manager import create_table_and_insert

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# 🔹 Ensure metadata table exists
with engine.begin() as conn:
    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS pdf_metadata (
            id INT AUTO_INCREMENT PRIMARY KEY,
            pdf_name VARCHAR(255),
            table_name VARCHAR(255)
        )
    """))


@app.route("/upload", methods=["POST"])
def upload_pdf():
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]
    raw_name = os.path.splitext(file.filename)[0].lower().replace(" ", "_")

    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    tables = extract_tables(path)

    if not tables:
        return jsonify({"error": "No tables found in PDF"}), 400

    with engine.begin() as conn:
        pdf_name = get_unique_pdf_name(raw_name, conn)
        created_tables = []

        for idx, table_records in enumerate(tables, start=1):
            base_table = f"{pdf_name}_table{idx}"
            actual_table = create_table_and_insert(base_table, table_records)

            conn.execute(
                text("""
                    INSERT INTO pdf_metadata (pdf_name, table_name)
                    VALUES (:pdf, :table)
                """),
                {"pdf": pdf_name, "table": actual_table}
            )

            created_tables.append(actual_table)

    return jsonify({
        "pdf_name": pdf_name,
        "tables": created_tables
    })


@app.route("/pdfs", methods=["GET"])
def list_pdfs():
    with engine.connect() as conn:
        rows = conn.execute(text("""
            SELECT pdf_name, table_name FROM pdf_metadata
        """)).fetchall()

    result = {}
    for pdf, table in rows:
        result.setdefault(pdf, []).append(table)

    return jsonify(result)


@app.route("/table/<table_name>", methods=["GET"])
def get_table(table_name):
    with engine.connect() as conn:
        result = conn.execute(text(f"SELECT * FROM {table_name}"))
        rows = result.fetchall()
        columns = list(result.keys())

    return jsonify({
        "columns": columns,
        "rows": [dict(r._mapping) for r in rows]
    })


def get_unique_pdf_name(base_name, conn):
    rows = conn.execute(
        text("SELECT pdf_name FROM pdf_metadata WHERE pdf_name LIKE :n"),
        {"n": f"{base_name}%"}
    ).fetchall()

    if not rows:
        return base_name

    versions = [0]
    for (name,) in rows:
        if name.startswith(base_name + "("):
            try:
                versions.append(int(name.split("(")[1].split(")")[0]))
            except:
                pass

    return f"{base_name}({max(versions) + 1})"


if __name__ == "__main__":
    app.run(debug=True)
