from dataclasses import dataclass


@dataclass
class MCPServerConfig:
    name: str
    command: str
    args: list[str]


FILESYSTEM_SERVER = MCPServerConfig(
    name="filesystem",
    command="python",
    args=["servers/filesystem/server.py"],
)

GIT_SERVER = MCPServerConfig(
    name="git",
    command="python",
    args=["-m", "servers.git.server"],
)