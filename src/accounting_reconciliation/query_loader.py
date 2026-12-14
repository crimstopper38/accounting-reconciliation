from pathlib import Path

QUERY_DIR = Path(__file__).resolve().parent / "queries"

def load_query(query_name: str) -> str:
    query_path = QUERY_DIR / query_name

    if not query_path.is_file():
        raise FileNotFoundError(
            f"SQL query not found: {query_path}"
        )

    return query_path.read_text(encoding="utf-8")