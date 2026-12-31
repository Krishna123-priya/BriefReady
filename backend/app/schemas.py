from typing import Literal, Optional
from pydantic import BaseModel, Field


class Requirement(BaseModel):
    requirement: str
    label: Literal["Confirmed", "Unclear", "Missing"]
    polarity: Literal["include", "exclude"] = "include"
    evidence: Optional[str] = None
    reason: str


class ClientQuestion(BaseModel):
    question: str
    priority: Literal["High", "Medium", "Low"]
    reason: str


class AnalysisRequest(BaseModel):
    request_text: str = Field(min_length=10)


class AnalysisResponse(BaseModel):
    confirmed: list[Requirement]
    unclear: list[Requirement]
    missing: list[Requirement]
    deliverables: list[str]
    client_questions: list[ClientQuestion]
    editable_brief: dict