from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def root():
    return {
        "message": "Welcome to AI Knowledge Base Assistant"
    }


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AI Knowledge Base Assistant",
        "version": "0.1.0"
    }
