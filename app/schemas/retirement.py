from pydantic import BaseModel

class RetirementInput(BaseModel):
    current_age: int
    retirement_age: int
    phase1_end_age: int
    life_expectancy: int
    phase1_monthly: float
    phase2_monthly: float
    inflation: float
    pre_ret_return: float
    post_ret_return: float
    current_corpus: float = 0
    # sip_mode: str = "target"   # "target" or "gap"