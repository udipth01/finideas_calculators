from fastapi import APIRouter
from app.schemas.retirement import RetirementInput
from app.calculators.retirement import retirement_corpus

router = APIRouter()

@router.post("/calculate")
def calculate(data: RetirementInput):
    return retirement_corpus(**data.dict())