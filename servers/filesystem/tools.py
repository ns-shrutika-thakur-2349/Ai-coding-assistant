from pathlib import Path
from models import (
    SearchMatch,
    SearchResponse,
    WriteFileResponse,
) 

TEXT_EXTENSIONS = {
    ".py",
    ".txt",
    ".md",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".ini",
    ".env",
    ".csv",
    ".html",
    ".css",
    ".js",
    ".ts",
}


def read_file(path: str) -> str:
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"{path} does not exist.")

    if file_path.suffix.lower() not in TEXT_EXTENSIONS:
        raise ValueError(
            f"{file_path.suffix} is not a supported text file."
        )

    return file_path.read_text(encoding="utf-8")




def list_directory_content(path: str) -> dict:
    directory = Path(path)

    if not directory.exists():
        raise FileNotFoundError(f"{path} does not exist.")

    if not directory.is_dir():
        raise ValueError(f"{path} is not a directory.")

    directories = []
    files = []

    for item in directory.iterdir():
        if item.is_dir():
            directories.append(item.name)
        else:
            files.append(item.name)

    return {
        "success": True,
        "path": str(directory.resolve()),
        "directories": sorted(directories),
        "files": sorted(files),
    }


def search_files_content(
    query: str,
    directory: str = ".",
    extensions: list[str] | None = None,
):
    root = Path(directory)

    matches = []

    for file in root.rglob("*"):

        if not file.is_file():
            continue

        if extensions and file.suffix not in extensions:
            continue

        try:
            lines = file.read_text(
                encoding="utf-8",
                errors="ignore"
            ).splitlines()
        except Exception:
            continue

        for line_no, line in enumerate(lines, start=1):

            if query.lower() in line.lower():

                matches.append(
                    SearchMatch(
                        file=str(file),
                        line=line_no,
                        content=line.strip(),
                    )
                )

    return SearchResponse(
        success=True,
        query=query,
        matches=matches,
    ).model_dump()


def write_text_file_content(path: str, content: str):
    file_path = Path(path)

    if file_path.suffix.lower() not in TEXT_EXTENSIONS:
        raise ValueError(
            f"{file_path.suffix} is not a supported text file."
        )

    file_path.parent.mkdir(parents=True, exist_ok=True)

    file_path.write_text(
        content,
        encoding="utf-8"
    )

    return WriteFileResponse(
        success=True,
        message="File written successfully.",
        path=str(file_path.resolve())
    ).model_dump()