from pydantic import BaseModel
from typing import List, Optional


class FieldData(BaseModel):
    value: Optional[str]
    confidence: float


class SubjectData(BaseModel):
    subject_name: FieldData
    obtained_marks: FieldData
    max_marks: FieldData
    grade: FieldData


class MarksheetResponse(BaseModel):
    candidate_name: FieldData
    father_name: FieldData
    mother_name: FieldData
    roll_no: FieldData
    registration_no: FieldData
    dob: FieldData
    exam_year: FieldData
    board_university: FieldData
    institution: FieldData
    overall_result: FieldData
    grade: FieldData
    division: FieldData
    subjects: List[SubjectData]