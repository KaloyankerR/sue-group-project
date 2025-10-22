"""
Output Parser for LangChain Analysis Results
"""

from typing import Dict, Any
from .analysis_result import AnalysisResult, CodeIssue, SeverityLevel


class AnalysisOutputParser:
    """Parse LLM output into structured data"""
    
    def __init__(self):
        self.parser = None
        try:
            from langchain.output_parsers import PydanticOutputParser
            self.parser = PydanticOutputParser(pydantic_object=AnalysisResult)
        except ImportError:
            # Fallback to basic parsing
            self.parser = None
    
    def parse_analysis(self, raw_output: str, filepath: str = "unknown") -> AnalysisResult:
        """Parse raw LLM output into structured result"""
        if self.parser:
            try:
                return self.parser.parse(raw_output)
            except Exception as e:
                print(f"Structured parsing failed: {e}")
                return self._fallback_parse(raw_output, filepath)
        else:
            return self._fallback_parse(raw_output, filepath)
    
    def _fallback_parse(self, raw_output: str, filepath: str) -> AnalysisResult:
        """Fallback parsing when structured parsing fails"""
        # Basic parsing logic
        issues = []
        recommendations = []
        
        # Try to extract issues from the output
        lines = raw_output.split('\n')
        for line in lines:
            if 'line' in line.lower() and ('error' in line.lower() or 'warning' in line.lower() or 'info' in line.lower()):
                # Try to parse line number
                line_num = 1
                severity = SeverityLevel.INFO
                
                if 'error' in line.lower():
                    severity = SeverityLevel.ERROR
                elif 'warning' in line.lower():
                    severity = SeverityLevel.WARNING
                
                issue = CodeIssue(
                    line=line_num,
                    severity=severity,
                    message=line.strip(),
                    suggestion="Review the code for improvements",
                    code_snippet=line.strip()
                )
                issues.append(issue)
            
            if 'recommendation' in line.lower() or 'suggestion' in line.lower():
                recommendations.append(line.strip())
        
        # Calculate basic quality score
        quality_score = max(0, 100 - len(issues) * 10)
        
        return AnalysisResult(
            filepath=filepath,
            quality_score=quality_score,
            issues=issues,
            recommendations=recommendations,
            tools_used=["fallback_parser"]
        )



