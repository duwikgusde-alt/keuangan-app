from pydantic import BaseModel
from datetime import date
from decimal import Decimal
from typing import Optional


class PengeluaranBase(BaseModel):
    id_kategori: int
    jumlah: Decimal
    keterangan: Optional[str] = None
    tanggal: date


class PengeluaranCreate(PengeluaranBase):
    pass


class PengeluaranResponse(PengeluaranBase):
    id: int
    id_laporan: int

    class Config:
        from_attributes = True
