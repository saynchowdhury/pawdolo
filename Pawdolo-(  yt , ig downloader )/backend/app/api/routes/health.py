from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "pawdolo-api"
    }


@router.get("/ready")
async def readiness_check():
    """Readiness check endpoint"""
    return {"ready": True}
