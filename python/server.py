"""Small stdio MCP server using the Python SDK v1 FastMCP API."""

from mcp.server.fastmcp import FastMCP

app = FastMCP("example-server")


@app.tool()
def hello(name: str) -> str:
    """Return a greeting for the supplied name."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    app.run(transport="stdio")
