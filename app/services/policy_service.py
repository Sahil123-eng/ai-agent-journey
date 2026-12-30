
import json
import csv
import io
import xml.etree.ElementTree as ET
import pandas as pd


def generate_xml_from_records(
    records,
    root_tag="CSAES",
    record_tag="POLICY"
):
    root = ET.Element(root_tag)

    for value in records:
        record = ET.SubElement(root, record_tag)
        record.text = str(value)

    ET.indent(root, space="    ")

    return ET.tostring(
        root,
        encoding="unicode",
        xml_declaration=True
    )


def parse_manual_input(input_type, data):

    input_type = input_type.lower()

    if input_type == "json":
        parsed = json.loads(data)

        if isinstance(parsed, list):
            return parsed

        if isinstance(parsed, dict):
            return list(parsed.values())

        raise ValueError("Invalid JSON input")

    elif input_type == "csv":
        reader = csv.reader(io.StringIO(data))
        rows = list(reader)

        if not rows:
            raise ValueError("CSV is empty")

        return [
            row[0]
            for row in rows[1:]
            if row and row[0].strip()
        ]

    elif input_type == "xml":
        root = ET.fromstring(data)

        return [
            element.text
            for element in root.iter()
            if element.tag.split("}")[-1].upper() == "POLICY"
            and element.text
        ]

    elif input_type == "text":
        return [
            line.strip()
            for line in data.splitlines()
            if line.strip()
        ]

    raise ValueError("Unsupported input type")


def parse_excel_file(file_bytes, column_name):

    df = pd.read_excel(
        io.BytesIO(file_bytes),
        dtype=str
    )

    if column_name not in df.columns:
        raise ValueError(
            f"Column '{column_name}' not found in Excel"
        )

    return [
        value.strip()
        for value in df[column_name].dropna()
        if value.strip()
    ]
