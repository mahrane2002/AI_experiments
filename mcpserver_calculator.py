from fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("My First MCP Server")


@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """
    Add two numbers
    """
    return a + b


@mcp.tool()
def greet(name: str) -> str:
    """
    Say hello to a user
    """
    return f"Hello {name}"


if __name__ == "__main__":
    mcp.run()