"""
MCP Server with Policy-Aware Analysis
"""

from typing import Dict
from core.team_policy import TeamPolicy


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
        try:
            with open(filepath, 'r') as f:
                content = f.read()
            lines = content.split('\n')
            return {
                "success": True,
                "filepath": filepath,
                "content": content,
                "lines": len(lines),
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def analyze_code(self, content: str) -> Dict:
        """Tool: Analyze code structure"""
        lines = content.split('\n')
        analysis = {
            "functions": content.count("def "),
            "classes": content.count("class "),
            "imports": content.count("import "),
            "comments": content.count("#"),
            "total_lines": len(lines),
            "avg_line_length": sum(len(line) for line in lines) / len(lines) if lines else 0,
        }
        return {"success": True, "analysis": analysis}
    
    def check_policy_compliance(self, filepath: str, content: str) -> Dict:
        """Tool: Check if code meets team policy standards"""
        lines = content.split('\n')
        issues = []
        
        # Check file length
        if len(lines) > self.team_policy.max_file_lines:
            issues.append({
                "severity": "warning",
                "rule": "max_file_lines",
                "message": f"File has {len(lines)} lines, exceeds max of {self.team_policy.max_file_lines}"
            })
        
        # Check line length
        long_lines = [i for i, line in enumerate(lines) if len(line) > self.team_policy.max_line_length]
        if long_lines:
            issues.append({
                "severity": "info",
                "rule": "max_line_length",
                "message": f"{len(long_lines)} lines exceed max length of {self.team_policy.max_line_length}"
            })
        
        # Check for docstrings
        if self.team_policy.required_docstrings and '"""' not in content:
            issues.append({
                "severity": "warning",
                "rule": "required_docstrings",
                "message": "Missing docstrings (required by team policy)"
            })
        
        # Check for type hints
        if self.team_policy.required_type_hints and "->" not in content:
            issues.append({
                "severity": "info",
                "rule": "required_type_hints",
                "message": "Missing type hints (recommended by team policy)"
            })
        
        return {
            "success": True,
            "filepath": filepath,
            "policy": self.team_policy.to_dict(),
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
                
                # Check for unused variables
                if 'temp' in line and '=' in line and not any('temp' in lines[j] for j in range(i, len(lines)) if j != i-1):
                    issues.append({
                        "line": i,
                        "column": line.find('temp'),
                        "severity": "warning",
                        "rule": "unused-variable",
                        "message": "unused variable 'temp'",
                        "code_snippet": line.strip(),
                        "code_context": self.extract_code_snippet(content, i),
                        "suggestion": "Remove unused variable or use it in your code"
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
                
                # Check for undefined variables
                if 'config' in line and '=' not in line and 'import' not in line:
                    # Check if config is defined earlier
                    config_defined = False
                    for j in range(i):
                        if 'config' in lines[j] and '=' in lines[j]:
                            config_defined = True
                            break
                    if not config_defined:
                        issues.append({
                            "line": i,
                            "column": line.find('config'),
                            "severity": "error",
                            "rule": "undefined-variable",
                            "message": "undefined variable 'config'",
                            "code_snippet": line.strip(),
                            "code_context": self.extract_code_snippet(content, i),
                            "suggestion": "Define the variable 'config' before using it"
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
