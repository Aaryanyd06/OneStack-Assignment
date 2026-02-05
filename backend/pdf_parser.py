import camelot

def extract_tables(pdf_path):
    """
    Extract tables from PDF.
    Returns a list of tables, where each table is a list of row dicts.
    """

    all_tables = []

    # Try lattice first (best for bordered tables)
    try:
        tables = camelot.read_pdf(
            pdf_path,
            pages="all",
            flavor="lattice"
        )
    except Exception:
        tables = []

    # If lattice found nothing, try stream
    if not tables or len(tables) == 0:
        try:
            tables = camelot.read_pdf(
                pdf_path,
                pages="all",
                flavor="stream"
            )
        except Exception:
            tables = []

    for table in tables:
        try:
            df = table.df

            # Skip junk tables
            if df is None or df.empty or df.shape[0] < 2:
                continue

            headers = df.iloc[0]
            rows = df.iloc[1:]

            table_records = []

            for _, row in rows.iterrows():
                record = {}
                for h, v in zip(headers, row):
                    key = (
                        str(h)
                        .strip()
                        .lower()
                        .replace(" ", "_")
                        .replace(".", "")
                    )

                    if key:
                        record[key] = v.strip() if isinstance(v, str) else v

                if record:
                    table_records.append(record)

            if table_records:
                all_tables.append(table_records)

        except Exception:
            # If any single table fails, skip it
            continue

    return all_tables
