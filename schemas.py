from pydantic import BaseModel
from datetime import datetime

class CreateUsuario(BaseModel):
    nome: str
    email: str
    sexo: str

class ResponseUsuario(BaseModel):
    id: int
    nome: str 
    email: str
    sexo: str

    class Config():
        from_attributes= True

class CreatePost():
    conteudo: str
    criado_em: datetime
    autor_id: int

class ResponsePost():
    id: int
    conteudo: str
    criado_em: datetime
    autor_id: int
    
    class Config():
        from_attributes = True