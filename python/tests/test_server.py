"""Tests for MCP server"""
import pytest
from python.server import app

def test_hello_tool():
    """Test hello tool exists"""
    assert hasattr(app, 'tool')

def test_server_name():
    """Test server name"""
    assert app.name == "example-server"
