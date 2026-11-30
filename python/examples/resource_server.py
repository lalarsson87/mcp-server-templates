"""Expose a static example resource, without credentials or network access."""

from mcp.server.fastmcp import FastMCP

app = FastMCP("resource-server")


@app.resource("config://database", mime_type="text/plain")
def get_config() -> str:
    """Return a placeholder database URL; never put real secrets in resources."""
    return "postgresql://localhost/example"


if __name__ == "__main__":
    app.run(transport="stdio")
