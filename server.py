
from mcp.server.fastmcp import FastMCP
import psutil

mcp = FastMCP("CloudOps MCP")


@mcp.tool()
def get_cpu_usage() -> str:
    """Get the current CPU usage percentage."""
    cpu = psutil.cpu_percent(interval=1)
    return f"CPU usage: {cpu}%"


if __name__ == "__main__":
    mcp.run()
