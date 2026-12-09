from fastapi import APIRouter, status, HTTPException, Query
from schemas.books import SBookAdd, SBook, SBookSearch
from database import SessionDep
from models.books import BooksModel
from repository import BooksRepository

router = APIRouter(prefix='/books', tags=['books'])

@router.post('/', response_model=SBook, status_code=status.HTTP_201_CREATED)
async def add_book(data: SBookAdd, session: SessionDep):
    book = await BooksRepository.add_book(data, session)
    return book



@router.get('/', response_model=list[SBook], status_code=status.HTTP_200_OK)
async def get_all_books(session: SessionDep):
    all_books = await BooksRepository.get_all_books(session)
    return all_books



@router.get('/{id}', response_model=SBook)
async def get_one_book(id: int, session: SessionDep):
    if not id: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Книга не найдена')
    concrete_book = await BooksRepository.get_one_books(session, id)
    return concrete_book



@router.put('/{id}', response_model=SBook)
async def update_book(id: int, json: SBookAdd, session: SessionDep):
    return await BooksRepository.update_book(session, id, json)


@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(id: int, session: SessionDep):
    return await BooksRepository.delete_book(session, id)


@router.get('/search')
async def search_book(params_search: SBookSearch = Query()):
    return await BooksRepository.search_book(params_search)






