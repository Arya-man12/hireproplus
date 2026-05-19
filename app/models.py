from pydantic import BaseModel
from typing import List

class JDRequest(BaseModel):
    jd: str

class ResumeRequest(BaseModel):
    resumes: List[str]

class EvaluationRequest(BaseModel):
    answers: str