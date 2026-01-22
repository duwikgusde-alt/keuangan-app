from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.database.database import engine, Base
from app.route import auth, kategori, laporan, pengeluaran

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Sistem Manajemen Keuangan",
    description="API untuk mengelola keuangan pribadi",
    version="1.0.0",
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(kategori.router, prefix="/api/kategori", tags=["Kategori"])
app.include_router(laporan.router, prefix="/api/laporan", tags=["Laporan"])
app.include_router(pengeluaran.router, prefix="/api/pengeluaran", tags=["Pengeluaran"])

# Mount static files
app.mount("/public", StaticFiles(directory="public"), name="public")


# Root endpoint - serve index.html
@app.get("/")
async def read_root():
    return FileResponse("public/index.html")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
