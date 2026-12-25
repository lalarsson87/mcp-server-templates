"""Query synthetic SQLite data with a fixed, parameterized read operation."""

import sqlite3

from mcp.server.fastmcp import FastMCP

app = FastMCP("database-tools")


@app.tool()
def find_items(category: str, limit: int = 10) -> list[dict[str, object]]:
    """Find example inventory by category (limit 1–100); no arbitrary SQL."""
    if not 1 <= limit <= 100:
        raise ValueError("limit must be between 1 and 100")
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("CREATE TABLE items (id INTEGER, name TEXT, category TEXT)")
        conn.executemany(
            "INSERT INTO items VALUES (?, ?, ?)",
            [
                (1, "Notebook", "stationery"),
                (2, "Pencil", "stationery"),
                (3, "Mug", "kitchen"),
            ],
        )
        conn.execute("PRAGMA query_only = ON")
        rows = conn.execute(
            "SELECT id, name FROM items WHERE category = ? ORDER BY id LIMIT ?",
            (category, limit),
        ).fetchall()
        return [{"id": row[0], "name": row[1]} for row in rows]
    finally:
        conn.close()


if __name__ == "__main__":
    app.run(transport="stdio")
