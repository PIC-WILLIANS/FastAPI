from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func,Text
from database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    nome = Column(String)
    email = Column(String)
    sexo = Column(String)

    posts = relationship("Post", back_populates="autor")


class Post(Base):
    __tablename__= "posts"
    id = Column(Integer, primary_key=True)    
    conteudo = Column(Text)
    criado_em = Column(DateTime(timezone=True), server_default=func.now())
    autor_id = Column(ForeignKey("users.id"))

    autor = relationship("User", back_populates="posts")


from database import db, Base
Base.metadata.create_all(db)


