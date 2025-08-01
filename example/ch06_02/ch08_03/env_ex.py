from typing import Annotated
from fastapi import APIRouter, Depends
from config import Settings, get_settings

router = APIRouter(prefix="/env-test")

@router.get("")
async def info(Settings: Annotated[Settings, Depends(get_settings)]):
    return { 
        "database_username": Settings.database_username,
        "database_password": settings.databasea_password,
        "jwt_secret": settings.jwt_secret
    }
