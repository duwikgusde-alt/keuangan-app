from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database.database import get_db
from app.model.laporan import Laporan
from app.schemas.laporan import LaporanCreate, LaporanResponse

router = APIRouter()


@router.post(
    "/{id_pengguna}",
    response_model=LaporanResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_laporan(
    id_pengguna: int, laporan: LaporanCreate, db: Session = Depends(get_db)
):
    """
    Create a new report for a user
    """
    new_laporan = Laporan(
        id_pengguna=id_pengguna,
        periode_awal=laporan.periode_awal,
        periode_akhir=laporan.periode_akhir,
        total_pengeluaran=0,
    )

    db.add(new_laporan)
    db.commit()
    db.refresh(new_laporan)

    return new_laporan


@router.get("/{id_pengguna}", response_model=List[LaporanResponse])
def get_laporan(id_pengguna: int, db: Session = Depends(get_db)):
    """
    Get all reports for a user
    """
    laporan = db.query(Laporan).filter(Laporan.id_pengguna == id_pengguna).all()
    return laporan


@router.get("/detail/{id_laporan}", response_model=LaporanResponse)
def get_laporan_detail(id_laporan: int, db: Session = Depends(get_db)):
    """
    Get report by ID
    """
    laporan = db.query(Laporan).filter(Laporan.id == id_laporan).first()

    if not laporan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Laporan tidak ditemukan"
        )

    return laporan


@router.put("/{id_laporan}", response_model=LaporanResponse)
def update_laporan(
    id_laporan: int, laporan_update: LaporanCreate, db: Session = Depends(get_db)
):
    """
    Update report
    """
    laporan = db.query(Laporan).filter(Laporan.id == id_laporan).first()

    if not laporan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Laporan tidak ditemukan"
        )

    laporan.periode_awal = laporan_update.periode_awal
    laporan.periode_akhir = laporan_update.periode_akhir

    db.commit()
    db.refresh(laporan)

    return laporan


@router.delete("/{id_laporan}")
def delete_laporan(id_laporan: int, db: Session = Depends(get_db)):
    """
    Delete report
    """
    laporan = db.query(Laporan).filter(Laporan.id == id_laporan).first()

    if not laporan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Laporan tidak ditemukan"
        )

    db.delete(laporan)
    db.commit()

    return {"message": "Laporan berhasil dihapus"}
