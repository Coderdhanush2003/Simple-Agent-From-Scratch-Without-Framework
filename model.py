from sqlalchemy.orm import DeclarativeBase,mapped_column,Mapped
from sqlalchemy import ForeignKey
from pgvector.sqlalchemy import VECTOR

class Base(DeclarativeBase):
    pass

class UserContent(Base):
    __tablename__ = "user_content"
    id:Mapped[int] = mapped_column(primary_key=True)
    text:Mapped[str]

class UserVector(Base):
    __tablename__ = "user_vector"
    id: Mapped[int] = mapped_column(primary_key=True)
    text_id:Mapped[int] = mapped_column(ForeignKey("user_content.id"))
    embeddings:Mapped[list[float]] = mapped_column(VECTOR(768))
    
    

