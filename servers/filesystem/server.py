from mcp.server.fastmcp import FastMCP

from tools import (
    read_file,
    list_directory_content,
    search_files_content,
    write_text_file_content,
)
mcp = FastMCP("Filesystem Server")


@mcp.tool()
def read_text_tool(path: str) -> str:
    """
    Read a text file from disk.
    """
    return read_file(path)

@mcp.tool()
def list_directory(path: str) -> dict:
    """
    List all files and folders inside a directory.
    """
    return list_directory_content(path)


@mcp.tool()
def search_files(
    query: str,
    directory: str = ".",
    extensions: list[str] | None = None,
):
    """
    Search for text inside files.
    """
    return search_files_content(
        query,
        directory,
        extensions,
    )

@mcp.tool()
def write_text_file(
    path: str,
    content: str,
):
    """
    Write text content to a file.
    """
    return write_text_file_content(
        path,
        content,
    )


if __name__ == "__main__":
    mcp.run()