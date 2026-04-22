from fastapi import APIRouter, status, HTTPException
from schemas.book import SBook, SBookAdd
from database import SessionDep
from repository.repository import BookRepository

router = APIRouter(
    prefix="/books",
    tags=["Книги"]
)

@router.post("", response_model = SBook,
status_code=status.HTTP_201_CREATED)
async def add_book(book: SBookAdd, session: SessionDep):
    book_model = await BookRepository.add_book(book, session)
    return book_model
    

@router.get("", response_model=list[SBook],
status_code=status.HTTP_200_OK)
async def get_all(session: SessionDep):
    books = await BookRepository.get_all(session)
    if not books:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книг нет")
    return books

@router.get("/{id}", response_model=SBook)
async def get_book(id: int, session: SessionDep):
    book = await BookRepository.get_book(id, session)
    if book:
        return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")


@router.put("/{id}", response_model=SBook)
async def update_book(new_book: SBookAdd, id: int, session: SessionDep):
    book = await BookRepository.update_book(new_book, id, session)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")
    return book

@router.delete("/{id}", status_code = status.HTTP_204_NO_CONTENT)
async def delete_book(id: int, session: SessionDep):
    response = await BookRepository.del_book(id, session)
    if not response:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")
    
    return None