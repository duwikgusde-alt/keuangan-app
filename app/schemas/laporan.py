from pydantic import BaseModel
from datetime import date
from decimal import Decimal


class LaporanBase(BaseModel):
    periode_awal: str
    periode_akhir: date


class LaporanCreate(LaporanBase):
    pass


class LaporanResponse(LaporanBase):
    id: int
    id_pengguna: int
    total_pengeluaran: Decimal

    class Config:
        from_attributes = True
