from mcp.server.fastmcp import FastMCP

from servers.git.tools import (
    git_status,
    git_log,
    git_branch,
    git_diff,
)

mcp = FastMCP("Git Server")

mcp.tool()(git_status)
mcp.tool()(git_log)
mcp.tool()(git_branch)
mcp.tool()(git_diff)

if __name__ == "__main__":
    mcp.run()