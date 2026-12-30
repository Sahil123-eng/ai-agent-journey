
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Optional

from app.services.policy_service import (
    parse_json,
    parse_csv,
    parse_xml,
    parse_excel,
    generate_policy_xml
)

router = APIRouter(
    prefix="/policy",
    tags=["Policy XML Formatter"]
)


@router.post("/generate-xml")
async def generate_xml(
    input_type: str = Form(...),
    manual_input: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None)
):

    try:

        allowed_types = ["json", "csv", "excel", "xml"]

        input_type = input_type.lower().strip()

        if input_type not in allowed_types:
            raise ValueError("Unsupported input type")

        if file and manual_input and manual_input.strip():
            raise ValueError(
                "Provide either manual input or a file, not both"
            )

        if not file and not manual_input:
            raise ValueError(
                "Please enter data or upload a file"
            )

        if file:

            filename = (file.filename or "").lower()

            if input_type == "excel":
                if not filename.endswith((".xlsx", ".xls")):
                    raise ValueError("Upload an Excel file")

            elif not filename.endswith("." + input_type):
                raise ValueError(
                    f"File extension must match {input_type}"
                )

            file_bytes = await file.read()

            if not file_bytes:
                raise ValueError("Uploaded file is empty")

            if len(file_bytes) > 5 * 1024 * 1024:
                raise ValueError("File size exceeds 5 MB")

            if input_type == "excel":
                policy_numbers = parse_excel(file_bytes)

            else:
                content = file_bytes.decode("utf-8-sig")

                if input_type == "json":
                    policy_numbers = parse_json(content)

                elif input_type == "csv":
                    policy_numbers = parse_csv(content)

                else:
                    policy_numbers = parse_xml(content)

        else:

            if input_type == "excel":
                raise ValueError(
                    "Excel input requires a file upload"
                )

            if input_type == "json":
                policy_numbers = parse_json(manual_input)

            elif input_type == "csv":
                policy_numbers = parse_csv(manual_input)

            else:
                policy_numbers = parse_xml(manual_input)

        xml_result = generate_policy_xml(
            policy_numbers,
            input_type
        )

        return {
            "success": True,
            "input_type": input_type,
            "total_records": len(policy_numbers),
            "xml": xml_result
        }

    except (ValueError, UnicodeDecodeError) as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Unable to generate XML: {str(e)}"
        )
