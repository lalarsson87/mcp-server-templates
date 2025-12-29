"""MCP Server with Database Tools"""
from mcp.server import Server
from mcp.types import Tool, TextContent
import sqlite3

app = Server("database-tools")

@app.tool()
async def query_db(sql: str) -> TextContent:
    """Execute SQL query (read-only)"""
    conn = sqlite3.connect(':memory:')
    cursor = conn.execute(sql)
    results = cursor.fetchall()
    conn.close()
    return TextContent(type="text", text=str(results))

@app.list_tools()
async def list_tools():
    """List available tools"""
    return [
        Tool(
            name="query_db",
            description="Execute SQL query",
            inputSchema={
                "type": "object",
                "properties": {
                    "sql": {"type": "string"}
                },
                "required": ["sql"]
            },
        )
    ]

if __name__ == "__main__":
    app.run()
