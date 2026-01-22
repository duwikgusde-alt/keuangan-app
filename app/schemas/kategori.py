from pydantic import BaseModel
from typing import Optional


class KategoriBase(BaseModel):
    kategori: str
    deskripsi: Optional[str] = None


class KategoriCreate(KategoriBase):
    pass


class KategoriResponse(KategoriBase):
    id: int
    id_pengguna: int

    class Config:
        from_attributes = True
