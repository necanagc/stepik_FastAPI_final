from sqlalchemy import select, delete, insert
from sqlalchemy.ext.asyncio import AsyncSession

from models.books import BooksModel
from schemas.book import SBookAdd
class BookRepository:
    @classmethod
    async def add_book(cls, data: SBookAdd, session: AsyncSession) -> BooksModel:
        book_dict = data.model_dump()
        book = BooksModel(**book_dict)
        session.add(book)
        await session.commit()
        await session.refresh(book)
        return book
    
    @classmethod
    async def get_all(cls, session: AsyncSession):
        query = select(BooksModel)
        result = await session.execute(query)
        books_models = result.scalars().all()
        return books_models
    
    @classmethod
    async def get_book(cls, book_id: int, session: AsyncSession):
        query = select(BooksModel).where(BooksModel.id == book_id)
        result = await session.execute(query)
        book_model = result.scalar_one_or_none()
        return book_model
    
    @classmethod
    async def update_book(cls, new_book: SBookAdd, book_id: int, session: AsyncSession):
        query_select = select(BooksModel).where(BooksModel.id == book_id)
        book_select = await session.execute(query_select)
        book = book_select.scalar_one_or_none()

        if not book:
            return book
        
        new_book = new_book.model_dump()
        for key, value in new_book.items():
            setattr(book, key, value)
        
        await session.commit()
        return book
    
    @classmethod
    async def del_book(cls, book_id: int, session: AsyncSession):
        query = delete(BooksModel).where(BooksModel.id == book_id)
        result = await session.execute(query)
        await session.commit()
        return result.rowcount > 0