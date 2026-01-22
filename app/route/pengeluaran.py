from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from decimal import Decimal
from app.database.database import get_db
from app.model.pengeluaran import Pengeluaran
from app.model.laporan import Laporan
from app.schemas.pengeluaran import PengeluaranCreate, PengeluaranResponse

router = APIRouter()


@router.post(
    "/{id_laporan}",
    response_model=PengeluaranResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_pengeluaran(
    id_laporan: int, pengeluaran: PengeluaranCreate, db: Session = Depends(get_db)
):
    """
    Create a new expense for a report
    """
    # Verify laporan exists
    laporan = db.query(Laporan).filter(Laporan.id == id_laporan).first()
    if not laporan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Laporan tidak ditemukan"
        )

    # Create new expense
    new_pengeluaran = Pengeluaran(
        id_laporan=id_laporan,
        id_kategori=pengeluaran.id_kategori,
        jumlah=pengeluaran.jumlah,
        keterangan=pengeluaran.keterangan,
        tanggal=pengeluaran.tanggal,
    )

    db.add(new_pengeluaran)

    # Update total pengeluaran in laporan
    laporan.total_pengeluaran += Decimal(str(pengeluaran.jumlah))

    db.commit()
    db.refresh(new_pengeluaran)

    return new_pengeluaran


@router.get("/{id_laporan}", response_model=List[PengeluaranResponse])
def get_pengeluaran(id_laporan: int, db: Session = Depends(get_db)):
    """
    Get all expenses for a report
    """
    pengeluaran = (
        db.query(Pengeluaran).filter(Pengeluaran.id_laporan == id_laporan).all()
    )
    return pengeluaran


@router.get("/detail/{id_pengeluaran}", response_model=PengeluaranResponse)
def get_pengeluaran_detail(id_pengeluaran: int, db: Session = Depends(get_db)):
    """
    Get expense by ID
    """
    pengeluaran = db.query(Pengeluaran).filter(Pengeluaran.id == id_pengeluaran).first()

    if not pengeluaran:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Pengeluaran tidak ditemukan"
        )

    return pengeluaran


@router.put("/{id_pengeluaran}", response_model=PengeluaranResponse)
def update_pengeluaran(
    id_pengeluaran: int,
    pengeluaran_update: PengeluaranCreate,
    db: Session = Depends(get_db),
):
    """
    Update expense
    """
    pengeluaran = db.query(Pengeluaran).filter(Pengeluaran.id == id_pengeluaran).first()

    if not pengeluaran:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Pengeluaran tidak ditemukan"
        )

    # Update laporan total
    laporan = db.query(Laporan).filter(Laporan.id == pengeluaran.id_laporan).first()
    laporan.total_pengeluaran -= pengeluaran.jumlah
    laporan.total_pengeluaran += Decimal(str(pengeluaran_update.jumlah))

    # Update pengeluaran
    pengeluaran.id_kategori = pengeluaran_update.id_kategori
    pengeluaran.jumlah = pengeluaran_update.jumlah
    pengeluaran.keterangan = pengeluaran_update.keterangan
    pengeluaran.tanggal = pengeluaran_update.tanggal

    db.commit()
    db.refresh(pengeluaran)

    return pengeluaran


@router.delete("/{id_pengeluaran}")
def delete_pengeluaran(id_pengeluaran: int, db: Session = Depends(get_db)):
    """
    Delete expense
    """
    pengeluaran = db.query(Pengeluaran).filter(Pengeluaran.id == id_pengeluaran).first()

    if not pengeluaran:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Pengeluaran tidak ditemukan"
        )

    # Update laporan total
    laporan = db.query(Laporan).filter(Laporan.id == pengeluaran.id_laporan).first()
    laporan.total_pengeluaran -= pengeluaran.jumlah

    db.delete(pengeluaran)
    db.commit()

    return {"message": "Pengeluaran berhasil dihapus"}
