from fastmcp import FastMCP
from fastapi import FastAPI
import uvicorn


# Create MCP server
mcp = FastMCP(
    name="HTTP MCP Server"
)


@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """
    Add two numbers
    """
    return a + b


@mcp.tool()
def greet(name: str) -> str:
    """
    Generate greeting message
    """
    return f"Hello {name}"


# Create FastAPI app
app = FastAPI(
    title="MCP HTTP Server"
)


# Mount MCP into FastAPI
app.mount(
    "/mcp",
    mcp.http_app()
)


@app.get("/")
def home():
    return {
        "status": "running",
        "server": "MCP HTTP Server"
    }


if __name__ == "__main__":

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000
    )
    