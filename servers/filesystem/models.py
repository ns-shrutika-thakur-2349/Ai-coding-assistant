from pydantic import BaseModel


class FileResponse(BaseModel):
    success: bool
    message: str
    content: str | None = None

class SearchMatch(BaseModel):
    file: str
    line: int
    content: str


class SearchResponse(BaseModel):
    success: bool
    query: str
    matches: list[SearchMatch]

class WriteFileResponse(BaseModel):
    success: bool
    message: str
    path: str