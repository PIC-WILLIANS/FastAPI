from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
import schemas
from database import Session as SessionLocal


app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/User", response_model=list[schemas.ResponseUsuario])
def ver_usuarios(db: Session = Depends(get_db)):
    usuarios = db.query(models.User).all()
    return usuarios


@app.post("/User", response_model=schemas.ResponseUsuario)
def criar_user(user: schemas.CreateUsuario, db:Session = Depends(get_db)):
    novo_user = models.User(
        nome = user.nome,
        email = user.email,
        sexo = user.sexo
    )

    db.add(novo_user)
    db.commit()
    db.refresh(novo_user)

    return novo_user


