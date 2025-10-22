#!/usr/bin/env python3
"""
Test the improved linter functionality
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))

def test_improved_linter():
    """Test the improved linter on the buggy calculator file"""
    print("🧪 Testing improved linter on basic_calculator_with_bugs.py")
    
    try:
        from mcp.server import CodeAnalysisMCPServer
        from core.team_policy import TeamPolicy
        
        # Create MCP server
        team_policy = TeamPolicy()
        mcp_server = CodeAnalysisMCPServer(team_policy)
        
        # Test file path
        test_file = "../test_cases/code_quality/basic_calculator_with_bugs.py"
        
        # Run linter
        result = mcp_server.run_linter(test_file)
        
        if result.get("success"):
            issues = result.get("issues", [])
            summary = result.get("summary", {})
            
            print(f"✅ Linter executed successfully")
            print(f"📊 Found {summary.get('total_issues', 0)} issues:")
            print(f"   - Errors: {summary.get('errors', 0)}")
            print(f"   - Warnings: {summary.get('warnings', 0)}")
            print(f"   - Info: {summary.get('info', 0)}")
            
            if issues:
                print("\n🔍 Issues found:")
                for issue in issues:
                    print(f"  Line {issue.get('line', '?')}: [{issue.get('severity', 'unknown').upper()}] {issue.get('message', 'No message')}")
                    print(f"    Rule: {issue.get('rule', 'unknown')}")
                    print(f"    Suggestion: {issue.get('suggestion', 'No suggestion')}")
                    print()
            else:
                print("❌ No issues found - this is incorrect for a file with bugs!")
                return False
                
            return True
        else:
            print(f"❌ Linter failed: {result.get('error', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_improved_linter()
    if success:
        print("🎉 Improved linter is working correctly!")
    else:
        print("⚠️  Linter still has issues")
    sys.exit(0 if success else 1)
