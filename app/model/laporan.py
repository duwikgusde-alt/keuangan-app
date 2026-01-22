from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base


class Laporan(Base):
    __tablename__ = "laporan"

    id = Column(Integer, primary_key=True, index=True)
    id_pengguna = Column(Integer, ForeignKey("pengguna.id", ondelete="CASCADE"))
    periode_awal = Column(String, nullable=False)
    periode_akhir = Column(Date, nullable=False)
    total_pengeluaran = Column(Numeric(10, 2), default=0)

    # Relationships
    pengguna = relationship("Pengguna", back_populates="laporan")
    pengeluaran = relationship(
        "Pengeluaran", back_populates="laporan", cascade="all, delete-orphan"
    )
