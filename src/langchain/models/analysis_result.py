"""
Pydantic models for structured analysis results
"""

from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum


class SeverityLevel(str, Enum):
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


class CodeIssue(BaseModel):
    line: int = Field(description="Line number where issue occurs")
    severity: SeverityLevel = Field(description="Issue severity level")
    message: str = Field(description="Description of the issue")
    suggestion: str = Field(description="Recommended fix")
    code_snippet: str = Field(description="Relevant code snippet")


class AnalysisResult(BaseModel):
    filepath: str = Field(description="Path to analyzed file")
    quality_score: float = Field(description="Overall quality score 0-100")
    issues: List[CodeIssue] = Field(description="List of issues found")
    recommendations: List[str] = Field(description="General recommendations")
    tools_used: List[str] = Field(description="Tools used in analysis")



