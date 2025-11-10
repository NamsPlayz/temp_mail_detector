from fastapi import APIRouter, Query, HTTPException
from ..detectors.disposable_check import is_disposable_email

router = APIRouter()

@router.get("/check_email")
async def check_email(email: str = Query(..., description="Email address to verify")):
    is_temp, reason = is_disposable_email(email)
    return {
        "email": email,
        "is_temp": is_temp,
        "reason": reason
    }
