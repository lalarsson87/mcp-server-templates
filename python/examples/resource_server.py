"""MCP Server with Resources"""
from mcp.server import Server
from mcp.types import Resource, TextContent

app = Server("resource-server")

@app.resource("config://database")
async def get_config() -> TextContent:
    """Get database configuration"""
    return TextContent(
        type="text",
        text="postgresql://localhost/mydb"
    )

@app.list_resources()
async def list_resources():
    """List available resources"""
    return [
        Resource(
            uri="config://database",
            name="Database Config",
            mimeType="text/plain",
        )
    ]

if __name__ == "__main__":
    app.run()
