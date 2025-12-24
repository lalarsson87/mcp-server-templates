"""Minimal MCP Server Example"""
from mcp.server import Server
from mcp.types import Tool, TextContent

app = Server("example-server")

@app.tool()
async def hello(name: str) -> TextContent:
    """Say hello"""
    return TextContent(type="text", text=f"Hello, {name}!")

if __name__ == "__main__":
    app.run()
