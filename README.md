# MCP Server Templates

Reusable templates and patterns for building Model Context Protocol (MCP) servers.

## What is MCP?

Model Context Protocol enables AI assistants to connect to external data sources and tools through standardized servers.

## Quick Start

```bash
# Clone template
git clone https://github.com/lalarsson87/mcp-server-templates
cd mcp-server-templates/python

# Install dependencies
pip install -r requirements.txt

# Run example server
python server.py
```

## License

MIT

## Examples

### 1. Basic Server (`python/server.py`)
Minimal MCP server with a single tool.

### 2. Resource Server (`python/examples/resource_server.py`)
Server exposing configuration resources.

## Patterns

- **Tools**: Functions AI can call
- **Resources**: Data AI can read
- **Prompts**: Templates AI can use
