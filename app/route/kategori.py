from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database.database import get_db
from app.model.kategori import Kategori
from app.schemas.kategori import KategoriCreate, KategoriResponse

router = APIRouter()


@router.post(
    "/{id_pengguna}",
    response_model=KategoriResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_kategori(
    id_pengguna: int, kategori: KategoriCreate, db: Session = Depends(get_db)
):
    """
    Create a new category for a user
    """
    new_kategori = Kategori(
        id_pengguna=id_pengguna,
        kategori=kategori.kategori,
        deskripsi=kategori.deskripsi,
    )

    db.add(new_kategori)
    db.commit()
    db.refresh(new_kategori)

    return new_kategori


@router.get("/{id_pengguna}", response_model=List[KategoriResponse])
def get_kategori(id_pengguna: int, db: Session = Depends(get_db)):
    """
    Get all categories for a user
    """
    kategori = db.query(Kategori).filter(Kategori.id_pengguna == id_pengguna).all()
    return kategori


@router.get("/detail/{id_kategori}", response_model=KategoriResponse)
def get_kategori_detail(id_kategori: int, db: Session = Depends(get_db)):
    """
    Get category by ID
    """
    kategori = db.query(Kategori).filter(Kategori.id == id_kategori).first()

    if not kategori:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Kategori tidak ditemukan"
        )

    return kategori


@router.put("/{id_kategori}", response_model=KategoriResponse)
def update_kategori(
    id_kategori: int, kategori_update: KategoriCreate, db: Session = Depends(get_db)
):
    """
    Update category
    """
    kategori = db.query(Kategori).filter(Kategori.id == id_kategori).first()

    if not kategori:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Kategori tidak ditemukan"
        )

    kategori.kategori = kategori_update.kategori
    kategori.deskripsi = kategori_update.deskripsi

    db.commit()
    db.refresh(kategori)

    return kategori


@router.delete("/{id_kategori}")
def delete_kategori(id_kategori: int, db: Session = Depends(get_db)):
    """
    Delete category
    """
    kategori = db.query(Kategori).filter(Kategori.id == id_kategori).first()

    if not kategori:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Kategori tidak ditemukan"
        )

    db.delete(kategori)
    db.commit()

    return {"message": "Kategori berhasil dihapus"}
