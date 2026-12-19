from pydantic import BaseModel


class ReflectionResult(BaseModel):
    is_sufficient: bool
    missing_information: list[str]
    feedback: str
