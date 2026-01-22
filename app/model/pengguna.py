from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database.database import Base


class Pengguna(Base):
    __tablename__ = "pengguna"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    password = Column(String, nullable=False)

    # Relationships
    laporan = relationship(
        "Laporan", back_populates="pengguna", cascade="all, delete-orphan"
    )
    kategori = relationship(
        "Kategori", back_populates="pengguna", cascade="all, delete-orphan"
    )
