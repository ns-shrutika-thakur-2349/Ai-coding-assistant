from mcp.server.fastmcp import FastMCP

from tools import add_numbers, subtract_numbers

mcp = FastMCP("Calculator Server")


@mcp.tool()
def add(a: int, b: int) -> int:
    """
    Add two numbers.
    """
    return add_numbers(a, b)


@mcp.tool()
def subtract(a: int, b: int) -> int:
    """
    Subtract two numbers.
    """
    return subtract_numbers(a, b)


if __name__ == "__main__":
    mcp.run()