from schemas.books import SBookAdd, SBook, SBookSearch
from models.books import BooksModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

class BooksRepository:
    @classmethod
    async def add_book(cls, data: SBookAdd, session: AsyncSession) -> BooksModel:
        book_dict = data.model_dump()
        book = BooksModel(**book_dict)
        session.add(book)
        await session.commit()
        await session.refresh(book)
        return book


    @classmethod
    async def get_all_books(cls, session: AsyncSession) -> list[BooksModel]:
        result = await session.scalars(select(BooksModel))
        return list(result.all())


    @classmethod
    async def get_one_books(cls, session: AsyncSession, id: int) -> BooksModel | None:
        result = await session.get(BooksModel, id)
        return result

    
    @classmethod
    async def update_book(cls, session: AsyncSession, id: int, data: SBookAdd) -> BooksModel:
        result_search = await session.get(BooksModel, id)

        if not result_search:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Данной книги не существует')
        
        for field, value in data.model_dump().items():
            setattr(result_search, field, value)

        await session.commit()
        await session.refresh(result_search)
        return result_search


    @classmethod
    async def delete_book(cls, session: AsyncSession, id: int) -> BooksModel:
        result = await session.get(BooksModel, id)

        if not result:
            raise HTTPException(status_code=status.HTTP_204_NO_CONTENT, detail='Данной книги не существует')
        
        session.delete(result)
        await session.commit()
        return None

    @classmethod
    async def search_book(cls, session: AsyncSession, search_params: SBookSearch):
        query = select(BooksModel)
        if search_params.id is not None:
            query = query.where(BooksModel.id == search_params.id)
        if search_params.title is not None:
            query = query.where(BooksModel.title == search_params.title)
        if search_params.author is not None:
            query = query.where(BooksModel.author == search_params.author)

        result = await session.execute(query)

        return session.scalars().all()







        
