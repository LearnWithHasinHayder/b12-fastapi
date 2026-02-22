from fastapi import FastAPI
from sqlmodel import SQLModel, Field, Relationship, create_engine, Session, select
from sqlalchemy.orm import selectinload

app = FastAPI()


# -------------------------
# Models
# -------------------------

class Author(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str

    # One author has many books
    books: list["Book"] = Relationship(back_populates="author")


class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str

    # Foreign key connects book → author
    author_id: int = Field(foreign_key="author.id")

    # Relationship allows access to author object
    author: Author | None = Relationship(back_populates="books")


# -------------------------
# Database setup
# -------------------------

engine = create_engine("sqlite:///database.db")

SQLModel.metadata.create_all(engine)


# -------------------------
# Create Author
# -------------------------

@app.post("/authors")
# def create_author(name: str):
def create_author(author:Author):

    with Session(engine) as session:

        # author = Author(name=name)

        session.add(author)
        session.commit()
        session.refresh(author)

        return author


# -------------------------
# Create Book
# -------------------------

@app.post("/books")
# def create_book(title: str, author_id: int):
def create_book(book:Book):

    with Session(engine) as session:

        # book = Book(
        #     title=title,
        #     author_id=author_id
        # )

        session.add(book)
        session.commit()
        session.refresh(book)

        return book


# -------------------------
# Get All Authors
# -------------------------

@app.get("/authors")
def get_authors():

    with Session(engine) as session:

        authors = session.exec(select(Author)).all()
        # authors = session.exec(select(Author).options(selectinload(Author.books))).all()

        return authors


# -------------------------
# Get One Author with Books
# -------------------------

@app.get("/authors/{author_id}")
def get_author(author_id: int):

    with Session(engine) as session:

        author = session.exec(
            select(Author).where(Author.id == author_id)
        ).first()

        return author


# -------------------------
# Get All Books
# -------------------------

@app.get("/books")
def get_books():

    with Session(engine) as session:

        books = session.exec(select(Book)).all()

        return books;
    
# -------------------------
# Get Single Book
# -------------------------

@app.get("/books/{book_id}")
def get_books(book_id:int):

    with Session(engine) as session:

        books = session.exec(select(Book).where(Book.id==book_id)).first()

        return books


# -------------------------
# Get Books of Specific Author
# -------------------------

@app.get("/authors/{author_id}/books")
def get_books_by_author(author_id: int):

    with Session(engine) as session:

        books = session.exec(
            select(Book).where(Book.author_id == author_id)
        ).all()

        return books
    
@app.get("/books/{book_id}/author")
def get_author_by_book(book_id: int):

    with Session(engine) as session:

        book = session.exec(
            select(Book).where(Book.id == book_id)
        ).first()

        return book.author