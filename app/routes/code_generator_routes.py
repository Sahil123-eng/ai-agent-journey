from fastapi import APIRouter, HTTPException

from app.schemas.code_generator import (
    CodeGeneratorRequest,
    CodeGeneratorResponse
)

from app.services.code_generator_service import generate_code

router = APIRouter(
    prefix="/ai",
    tags=["AI Code Generator"]
)


@router.post("/generate-code", response_model=CodeGeneratorResponse)
def generate_project(request: CodeGeneratorRequest):

    try:
        result = generate_code(
            requirement=request.requirement,
            technology=request.technology,
            additional_requirements=request.additional_requirements
        )

        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )