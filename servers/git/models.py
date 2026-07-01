from pydantic import BaseModel


class GitResponse(BaseModel):
    success: bool
    output: str