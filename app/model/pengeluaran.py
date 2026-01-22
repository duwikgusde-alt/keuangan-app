from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base


class Pengeluaran(Base):
    __tablename__ = "pengeluaran"

    id = Column(Integer, primary_key=True, index=True)
    id_laporan = Column(Integer, ForeignKey("laporan.id", ondelete="CASCADE"))
    id_kategori = Column(Integer, ForeignKey("kategori.id", ondelete="CASCADE"))
    jumlah = Column(Numeric(10, 2), nullable=False)
    keterangan = Column(String)
    tanggal = Column(Date, nullable=False)

    # Relationships
    laporan = relationship("Laporan", back_populates="pengeluaran")
    kategori = relationship("Kategori", back_populates="pengeluaran")
