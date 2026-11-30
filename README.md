# MCP Server Templates

Small runnable Python examples for learning the Model Context Protocol. These
are teaching examples, not production services. They use the Python SDK v1
FastMCP API, pinned in `python/requirements.txt`.

## Run

Use Python 3.11 or newer. From the repository root:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r python/requirements.txt
python python/server.py
```

The process waits for an MCP client on stdin/stdout; it does not serve HTTP or
print an interactive prompt. Configure a stdio-capable MCP client with your
absolute `.venv/bin/python` executable and the absolute path to the example as
its sole argument. Diagnostics go to stderr; stdout is reserved for MCP messages.

| Script | Capability | Example |
|---|---|---|
| `python/server.py` | `hello(name)` tool | `{"name":"Ada"}` returns `Hello, Ada!` |
| `python/examples/resource_server.py` | `config://database` resource | Static placeholder, no secrets |
| `python/examples/database_tools.py` | `find_items(category, limit)` tool | Synthetic inventory only |

The database example recreates an in-memory fixture per call. It uses a fixed,
parameterized SELECT and a limit of 1–100. It does not accept arbitrary SQL or
connect to a real database. Persistence, authorization, deployment and remote
transport security are outside this template's scope.

## Check

Run from the repository root:

```sh
python -m pytest python/tests -q
ruff check python
```

Tests initialize a real stdio session and call the greeting tool, validate the
resource, and check database filtering, limits and injection-shaped input.

See the [official Python SDK](https://github.com/modelcontextprotocol/python-sdk)
for protocol and deployment guidance. There is no license file in this repository;
confirm licensing before redistributing these examples.
