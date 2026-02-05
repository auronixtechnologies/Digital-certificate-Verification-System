from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from app.database import create_tables
from app.routes import institutions, certificates, recipients

# Create FastAPI app
app = FastAPI(
    title="Digital Certificate Verification System",
    description="Professional certificate verification and management system",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables on startup
@app.on_event("startup")
async def startup():
    create_tables()
    print("✓ Database tables created")


# Include routes
app.include_router(institutions.router)
app.include_router(certificates.router)
app.include_router(recipients.router)


@app.get("/")
async def root():
    """API Root endpoint"""
    return {
        "message": "Welcome to Digital Certificate Verification System",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Digital Certificate Verification System"
    }


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
