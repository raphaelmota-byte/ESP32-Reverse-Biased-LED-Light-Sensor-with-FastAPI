from fastapi import APIRouter
from app.services.luminosity_service import process_luminosity
from app.models.schemas import LuminosityInput, LuminosityResult

router = APIRouter(prefix="/luminosity" , tags=["luminosity"])

@router.post("/" , response_model=LuminosityResult)
def teste(payload: LuminosityInput):
    return process_luminosity(payload.raw_value , payload.threshold)

@router.get("/teste")
def teste_2():
    return ("hahah")