from sqlalchemy import text
from database import engine
import re


def sanitize_column(name):
    name = str(name).lower().strip()
    name = re.sub(r"[^a-z0-9_]", "_", name)
    name = re.sub(r"_+", "_", name)
    return name


def create_table_and_insert(table_name, records):
    if not records:
        return table_name

    # Collect ALL unique keys (not just first row)
    all_columns = set()
    for r in records:
        all_columns.update(r.keys())

    columns = [sanitize_column(c) for c in all_columns if c]

    with engine.begin() as conn:
        # Create table if not exists
        cols_sql = ", ".join(f"`{c}` TEXT" for c in columns)
        conn.execute(text(f"""
            CREATE TABLE IF NOT EXISTS `{table_name}` (
                id INT AUTO_INCREMENT PRIMARY KEY,
                {cols_sql}
            )
        """))

        # 🔥 Dynamically add missing columns
        existing = conn.execute(text(f"SHOW COLUMNS FROM `{table_name}`"))
        existing_cols = {row[0] for row in existing}

        for col in columns:
            if col not in existing_cols:
                conn.execute(text(
                    f"ALTER TABLE `{table_name}` ADD COLUMN `{col}` TEXT"
                ))

        # Insert rows
        for row in records:
            clean_row = {
                sanitize_column(k): str(v)
                for k, v in row.items()
                if k
            }

            if not clean_row:
                continue

            col_names = ", ".join(f"`{c}`" for c in clean_row.keys())
            values = ", ".join(f":{c}" for c in clean_row.keys())

            conn.execute(
                text(f"""
                    INSERT INTO `{table_name}` ({col_names})
                    VALUES ({values})
                """),
                clean_row
            )

    return table_name
