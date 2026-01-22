from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id = Column(Integer, primary_key=True, index=True)
    id_pengguna = Column(Integer, ForeignKey("pengguna.id", ondelete="CASCADE"))
    kategori = Column(String, nullable=False)
    deskripsi = Column(String)

    # Relationships
    pengguna = relationship("Pengguna", back_populates="kategori")
    pengeluaran = relationship(
        "Pengeluaran", back_populates="kategori", cascade="all, delete-orphan"
    )
