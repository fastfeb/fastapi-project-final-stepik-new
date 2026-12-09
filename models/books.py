from database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import false

class BooksModel(Base):
    __tablename__ = 'book'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column()
    author: Mapped[str]
    year: Mapped[int]
    pages: Mapped[int]
    is_read: Mapped[bool] = mapped_column(server_default=false())
