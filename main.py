from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

import models

from database import SessionLocal, engine
from schemas import FakultasCreate, FakultasUpdate

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/fakultas/")
def get_all_fakultas(
    db: Session = Depends(get_db)
):

    query = text(
        "SELECT * FROM fakultas"
    )

    data = db.execute(
        query
    ).mappings().fetchall()

    return {
        "total": len(data),
        "data": data
    }


@app.post("/fakultas/")
def create_fakultas(
    fakultas: FakultasCreate,
    db: Session = Depends(get_db)
):

    query = text("""
        INSERT INTO fakultas
        VALUES (:id,:nama)
    """)

    db.execute(
        query,
        {
            "id": fakultas.id,
            "nama": fakultas.nama
        }
    )

    db.commit()

    return {
        "message": "Data berhasil disimpan"
    }


@app.get("/fakultas/{id}")
def get_fakultas(
    id: str,
    db: Session = Depends(get_db)
):

    query = text(
        "SELECT * FROM fakultas WHERE id=:id"
    )

    data = db.execute(
        query,
        {"id": id}
    ).mappings().fetchone()

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Fakultas tidak ditemukan"
        )

    return data


@app.put("/fakultas/{id}")
def update_fakultas(
    id: str,
    fakultas: FakultasUpdate,
    db: Session = Depends(get_db)
):

    query = text("""
        UPDATE fakultas
        SET nama=:nama
        WHERE id=:id
    """)

    result = db.execute(
        query,
        {
            "id": id,
            "nama": fakultas.nama
        }
    )

    db.commit()

    if result.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Fakultas tidak ditemukan"
        )

    return {
        "message": "Data berhasil diperbarui"
    }


@app.delete("/fakultas/{id}")
def delete_fakultas(
    id: str,
    db: Session = Depends(get_db)
):

    query = text(
        "DELETE FROM fakultas WHERE id=:id"
    )

    result = db.execute(
        query,
        {"id": id}
    )

    db.commit()

    if result.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Fakultas tidak ditemukan"
        )

    return {
        "message": "Data berhasil dihapus"
    }