from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.model.pengguna import Pengguna
from app.schemas.pengguna import PenggunaCreate, PenggunaLogin, PenggunaResponse
from app.utils.security import hash_password, verify_password

router = APIRouter()


@router.post("/register", response_model=PenggunaResponse)
def register(pengguna: PenggunaCreate, db: Session = Depends(get_db)):
    """
    Register a new user
    """
    # Check if email already exists
    db_pengguna = db.query(Pengguna).filter(Pengguna.email == pengguna.email).first()
    if db_pengguna:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Email sudah terdaftar"
        )

    # Create new user
    new_pengguna = Pengguna(
        nama=pengguna.nama,
        email=pengguna.email,
        password=hash_password(pengguna.password),
    )

    db.add(new_pengguna)
    db.commit()
    db.refresh(new_pengguna)

    return new_pengguna


@router.post("/login", response_model=PenggunaResponse)
def login(credentials: PenggunaLogin, db: Session = Depends(get_db)):
    """
    Login user
    """
    # Find user by email
    pengguna = db.query(Pengguna).filter(Pengguna.email == credentials.email).first()

    if not pengguna or not verify_password(credentials.password, pengguna.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Email atau password salah"
        )

    return pengguna


@router.get("/users/{user_id}", response_model=PenggunaResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """
    Get user by ID
    """
    pengguna = db.query(Pengguna).filter(Pengguna.id == user_id).first()

    if not pengguna:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Pengguna tidak ditemukan"
        )

    return pengguna
