from pydantic import BaseModel, Field, ConfigDict

class SBookAdd(BaseModel):
    title: str
    author: str
    year: int
    pages: int=Field(..., ge=10)
    is_read: bool=False


class SBook(SBookAdd):
    id: int

    model_config = ConfigDict(from_attributes=True)

class SBookSearch(BaseModel):
    title: str | None=None
    author: str | None=None
    id: int | None=None

    model_config = ConfigDict(from_attributes=True)
