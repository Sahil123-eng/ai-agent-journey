
from pydantic import BaseModel, Field
from typing import List, Optional


class PolicyRequest(BaseModel):
    policy_numbers: List[str] = Field(
        min_length=1,
        description="List of policy numbers"
    )

    input_type: str = "json"


class PolicyResponse(BaseModel):
    success: bool
    input_type: str
    total_records: int
    xml: str
