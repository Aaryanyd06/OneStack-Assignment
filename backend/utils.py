import re

def sanitize_column_name(name, max_length=50):
    if not name:
        return None

    name = str(name).lower()

    # remove newlines and bullets
    name = name.replace("\n", " ").replace("•", " ")

    # keep only alphanumerics and spaces
    name = re.sub(r"[^a-z0-9 ]", "", name)

    # normalize spaces → underscore
    name = re.sub(r"\s+", "_", name).strip("_")

    # ignore useless headers
    if len(name) < 3:
        return None

    return name[:max_length]
