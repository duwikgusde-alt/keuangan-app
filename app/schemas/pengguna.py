from pydantic import BaseModel, EmailStr


class PenggunaBase(BaseModel):
    nama: str
    email: EmailStr


class PenggunaCreate(PenggunaBase):
    password: str


class PenggunaLogin(BaseModel):
    email: EmailStr
    password: str


class PenggunaResponse(PenggunaBase):
    id: int

    class Config:
        from_attributes = True
