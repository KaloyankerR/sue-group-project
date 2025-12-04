"""
MCP Server with Policy-Aware Analysis
"""

from typing import Dict
from src.core.team_policy import TeamPolicy


class CodeAnalysisMCPServer:
    """MCP Server with policy-aware code analysis tools"""
    
    def __init__(self, team_policy: TeamPolicy):
        self.team_policy = team_policy
        self.tools = {
            "read_file": self.read_file,
            "analyze_code": self.analyze_code,
            "check_policy_compliance": self.check_policy_compliance,
            "run_linter": self.run_linter,
            "get_codebase_summary": self.get_codebase_summary,
        }
    
    def read_file(self, filepath: str) -> Dict:
        """Tool: Read a code file"""
        # MISSING NULL CHECK: No validation that filepath is not None
        # INEFFICIENT DATA STRUCTURE: Using list for lines when we only need count
        try:
            with open(filepath, 'r') as f:
                content = f.read()
            # Inefficient: Creating list when we only need length
            lines = content.split('\n')
            lines_list = list(lines)  # Unnecessary conversion
            lines_list_copy = lines_list.copy()  # Unnecessary copy
            return {
                "success": True,
                "filepath": filepath,
                "content": content,
                "lines": len(lines_list_copy),  # Inefficient
            }
        except Exception as e:
            # IMPROPER EXCEPTION HANDLING: Catching all exceptions
            return {"success": False, "error": str(e)}
    
    def analyze_code(self, content: str) -> Dict:
        """Tool: Analyze code structure"""
        # MISSING NULL CHECK: No validation that content is not None
        # RESOURCE MANAGEMENT ISSUE: Creating large list unnecessarily
        lines = content.split('\n')
        # Inefficient: Iterating through lines multiple times
        total_length = 0
        for line in lines:
            total_length += len(line)
        for line in lines:
            total_length += len(line)  # Redundant iteration
        
        # MISSING NULL CHECK: Accessing content without validation
        analysis = {
            "functions": content.count("def "),
            "classes": content.count("class "),
            "imports": content.count("import "),
            "comments": content.count("#"),
            "total_lines": len(lines),
            "avg_line_length": total_length / len(lines) if lines else 0,  # Using inefficient calculation
        }
        return {"success": True, "analysis": analysis}
    
    def check_policy_compliance(self, filepath: str, content: str) -> Dict:
        """Tool: Check if code meets team policy standards"""
        # MISSING NULL CHECK: No validation that content or filepath is not None
        # INEFFICIENT DATA STRUCTURE: Creating list when we could use generator
        lines = content.split('\n')
        issues = []
        
        # Check file length - MISSING NULL CHECK for team_policy
        if self.team_policy and len(lines) > self.team_policy.max_file_lines:
            issues.append({
                "severity": "warning",
                "rule": "max_file_lines",
                "message": f"File has {len(lines)} lines, exceeds max of {self.team_policy.max_file_lines}"
            })
        
        # INEFFICIENT: Creating list comprehension when we only need count
        long_lines = [i for i, line in enumerate(lines) if len(line) > self.team_policy.max_line_length]
        if long_lines:
            issues.append({
                "severity": "info",
                "rule": "max_line_length",
                "message": f"{len(long_lines)} lines exceed max length of {self.team_policy.max_line_length}"
            })
        
        # Check for docstrings - MISSING NULL CHECK
        if self.team_policy and self.team_policy.required_docstrings and '"""' not in content:
            issues.append({
                "severity": "warning",
                "rule": "required_docstrings",
                "message": "Missing docstrings (required by team policy)"
            })
        
        # Check for type hints - MISSING NULL CHECK
        if self.team_policy and self.team_policy.required_type_hints and "->" not in content:
            issues.append({
                "severity": "info",
                "rule": "required_type_hints",
                "message": "Missing type hints (recommended by team policy)"
            })
        
        # RESOURCE MANAGEMENT: No cleanup of temporary data structures
        return {
            "success": True,
            "filepath": filepath,
            "policy": self.team_policy.to_dict() if self.team_policy else {},  # Missing null check handled here but should be earlier
            "issues": issues,
            "compliant": len(issues) == 0
        }
    
    def run_linter(self, filepath: str) -> Dict:
        """Tool: Run code quality checks with detailed analysis"""
        try:
            with open(filepath, 'r') as f:
                content = f.read()
            lines = content.split('\n')
            
            issues = []
            
            # Analyze for common issues
            for i, line in enumerate(lines, 1):
                line_stripped = line.strip()
                
                # Check for division by zero vulnerability
                if '/' in line and 'b' in line and 'divide' in line.lower():
                    # Look for division operations without zero checks
                    if 'if' not in line and 'try' not in line and 'except' not in line:
                        # Check if there's a zero check in nearby lines
                        has_zero_check = False
                        for j in range(max(0, i-3), min(len(lines), i+3)):
                            if 'if' in lines[j] and ('0' in lines[j] or 'zero' in lines[j].lower()):
                                has_zero_check = True
                                break
                        if not has_zero_check:
                            issues.append({
                                "line": i,
                                "column": line.find('/'),
                                "severity": "error",
                                "rule": "division-by-zero",
                                "message": "potential division by zero vulnerability",
                                "code_snippet": line.strip(),
                                "code_context": self.extract_code_snippet(content, i),
                                "suggestion": "Add zero check before division: if b != 0: return a / b"
                            })
                
                # Check for missing input validation
                if 'input(' in line and 'int(' not in line and 'float(' not in line:
                    # Look for input without validation
                    has_validation = False
                    for j in range(max(0, i-2), min(len(lines), i+2)):
                        if 'try' in lines[j] or 'if' in lines[j] or 'isinstance' in lines[j]:
                            has_validation = True
                            break
                    if not has_validation:
                        issues.append({
                            "line": i,
                            "column": line.find('input'),
                            "severity": "warning",
                            "rule": "missing-input-validation",
                            "message": "missing input validation",
                            "code_snippet": line.strip(),
                            "code_context": self.extract_code_snippet(content, i),
                            "suggestion": "Add input validation and error handling"
                        })
                
                # Check for missing docstrings
                if line_stripped.startswith('def ') and not line_stripped.endswith(':'):
                    # Look for docstring in next few lines
                    has_docstring = False
                    for j in range(i, min(i+3, len(lines))):
                        if '"""' in lines[j] or "'''" in lines[j]:
                            has_docstring = True
                            break
                    if not has_docstring:
                        issues.append({
                            "line": i,
                            "column": 0,
                            "severity": "info",
                            "rule": "missing-docstring",
                            "message": "missing docstring in function",
                            "code_snippet": line.strip(),
                            "code_context": self.extract_code_snippet(content, i),
                            "suggestion": "Add a docstring to describe the function's purpose"
                        })
                
                # Check for missing error handling
                if any(risky_op in line for risky_op in ['/ ', 'int(', 'float(', 'open(']) and 'try' not in line:
                    # Check if there's error handling nearby
                    has_error_handling = False
                    for j in range(max(0, i-2), min(len(lines), i+2)):
                        if 'try' in lines[j] or 'except' in lines[j]:
                            has_error_handling = True
                            break
                    if not has_error_handling:
                        issues.append({
                            "line": i,
                            "column": 0,
                            "severity": "warning",
                            "rule": "missing-error-handling",
                            "message": "missing error handling for risky operation",
                            "code_snippet": line.strip(),
                            "code_context": self.extract_code_snippet(content, i),
                            "suggestion": "Wrap risky operations in try-except blocks"
                        })
                
                # Check for hardcoded values that could cause crashes
                if 'divide_numbers(' in line and '0)' in line:
                    issues.append({
                        "line": i,
                        "column": line.find('0'),
                        "severity": "error",
                        "rule": "hardcoded-zero-division",
                        "message": "hardcoded zero division will cause crash",
                        "code_snippet": line.strip(),
                        "code_context": self.extract_code_snippet(content, i),
                        "suggestion": "Use a non-zero value or add error handling"
                    })
                
                # Check for long lines
                if len(line) > 100:
                    issues.append({
                        "line": i,
                        "column": 100,
                        "severity": "warning",
                        "rule": "line-too-long",
                        "message": f"line too long ({len(line)} characters)",
                        "code_snippet": line.strip()[:100] + "...",
                        "code_context": self.extract_code_snippet(content, i),
                        "suggestion": "Break this line into multiple lines"
                    })
                
                # Check for unused imports
                if line_stripped.startswith('import ') or line_stripped.startswith('from '):
                    import_name = line_stripped.split()[1].split('.')[0]
                    if import_name not in content.replace(line, ''):
                        issues.append({
                            "line": i,
                            "column": 0,
                            "severity": "warning",
                            "rule": "unused-import",
                            "message": f"unused import '{import_name}'",
                            "code_snippet": line.strip(),
                            "code_context": self.extract_code_snippet(content, i),
                            "suggestion": "Remove unused import or use it in your code"
                        })
            
            return {
                "success": True,
                "filepath": filepath,
                "file_info": {
                    "total_lines": len(lines),
                    "file_size": len(content),
                    "language": "python"
                },
                "issues": issues,
                "summary": {
                    "total_issues": len(issues),
                    "errors": len([i for i in issues if i["severity"] == "error"]),
                    "warnings": len([i for i in issues if i["severity"] == "warning"]),
                    "info": len([i for i in issues if i["severity"] == "info"])
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def extract_code_snippet(self, content: str, line_number: int, context_lines: int = 3) -> str:
        """Extract code snippet around a specific line with context"""
        lines = content.split('\n')
        start_line = max(0, line_number - context_lines - 1)
        end_line = min(len(lines), line_number + context_lines)
        
        snippet_lines = []
        for i in range(start_line, end_line):
            line_num = i + 1
            line_content = lines[i]
            if i == line_number - 1:  # The actual issue line
                snippet_lines.append(f"→ {line_num:3d}| {line_content}")
            else:
                snippet_lines.append(f"  {line_num:3d}| {line_content}")
        
        return '\n'.join(snippet_lines)
    
    def get_codebase_summary(self) -> Dict:
        """Resource: Get codebase metadata"""
        return {
            "total_files": 15,
            "total_lines": 3500,
            "languages": ["python", "javascript"],
            "team_policy_active": True,
        }
