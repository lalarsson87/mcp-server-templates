"""Behavior and stdio protocol checks for the runnable examples."""

import asyncio
import sys
from pathlib import Path

import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from python.examples.database_tools import find_items
from python.examples.resource_server import app as resource_app


def test_greeting_over_stdio():
    async def check():
        params = StdioServerParameters(
            command=sys.executable,
            args=[str(Path(__file__).parents[1] / "server.py")],
        )
        async with (
            stdio_client(params) as (read, write),
            ClientSession(read, write) as session,
        ):
            await session.initialize()
            tools = await session.list_tools()
            assert [tool.name for tool in tools.tools] == ["hello"]
            result = await session.call_tool("hello", {"name": "Ada"})
            assert not result.isError
            assert result.content[0].text == "Hello, Ada!"
            missing = await session.call_tool("hello", {})
            assert missing.isError

    asyncio.run(asyncio.wait_for(check(), timeout=15))


def test_resource_registration_and_content():
    async def check():
        resources = await resource_app.list_resources()
        assert [str(r.uri) for r in resources] == ["config://database"]
        contents = list(await resource_app.read_resource("config://database"))
        assert contents[0].content == "postgresql://localhost/example"

    asyncio.run(check())


def test_inventory_filter_limit_and_parameterization():
    assert find_items("stationery", 1) == [{"id": 1, "name": "Notebook"}]
    assert find_items("kitchen") == [{"id": 3, "name": "Mug"}]
    assert find_items("missing") == []
    assert find_items("stationery' OR 1=1 --") == []


@pytest.mark.parametrize("limit", [0, -1, 101])
def test_invalid_query_limits(limit):
    with pytest.raises(ValueError, match="between 1 and 100"):
        find_items("stationery", limit)
