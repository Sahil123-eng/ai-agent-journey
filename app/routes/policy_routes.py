
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Optional
import re

from app.services.policy_service import (
    parse_manual_input,
    parse_excel_file,
    generate_xml_from_records
)

router = APIRouter(
    prefix="/formatter",
    tags=["Input XML Formatter"]
)


def validate_tag(tag):
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.-]*", tag):
        raise ValueError("Invalid XML tag name")


@router.post("/generate-xml")
async def generate_xml(

    input_type: str = Form(...),

    manual_input: Optional[str] = Form(None),

    file: Optional[UploadFile] = File(None),

    root_tag: str = Form("CSAES"),

    record_tag: str = Form("POLICY"),

    column_name: str = Form("POLICY")

):

    try:

        validate_tag(root_tag)
        validate_tag(record_tag)

        if file and manual_input and manual_input.strip():
            raise ValueError(
                "Use either manual input or file upload"
            )

        if file:

            filename = (file.filename or "").lower()

            if not filename.endswith(".xlsx"):
                raise ValueError("Please upload an .xlsx file")

            if file.size and file.size > 10 * 1024 * 1024:
                raise ValueError("Maximum file size is 10 MB")

            file_bytes = await file.read()

            if len(file_bytes) > 10 * 1024 * 1024:
                raise ValueError("Maximum file size is 10 MB")

            records = parse_excel_file(
                file_bytes,
                column_name
            )

            input_type = "excel"

        else:

            if not manual_input:
                raise ValueError("Please provide manual input")

            records = parse_manual_input(
                input_type,
                manual_input
            )

        records = [
            str(value).strip()
            for value in records
            if value is not None and str(value).strip()
        ]

        if not records:
            raise ValueError("No records found")

        xml_output = generate_xml_from_records(
            records,
            root_tag,
            record_tag
        )

        return {
            "success": True,
            "input_type": input_type,
            "total_records": len(records),
            "xml": xml_output
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
