from pydantic import BaseModel


class CodeGeneratorRequest(BaseModel):
    requirement: str
    technology: str
    additional_requirements: str = ""


class GeneratedFile(BaseModel):
    path: str
    content: str


class CodeGeneratorResponse(BaseModel):
    project_name: str
    architecture: str
    folder_structure: str
    files: list[GeneratedFile]
    explanation: str
    setup_instructions: str