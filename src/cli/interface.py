"""
Enhanced CLI Interface
"""

import os
from typing import Optional

# Enhanced CLI dependencies
try:
    from prompt_toolkit import prompt, PromptSession
    from prompt_toolkit.styles import Style
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    ENHANCED_CLI = True
except ImportError:
    ENHANCED_CLI = False

from src.core.team_policy import TeamPolicy
from src.llm.ollama_client import OllamaLLMClient
from src.mcp.server import CodeAnalysisMCPServer
from src.core.agent import CodeAnalysisAgent

# LangChain integration
try:
    import langchain
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
from src.core.colors import (
    Colors, colored_print, print_header, print_success, 
    print_warning, print_error, print_info, print_highlight, print_separator
)
from src.cli.completers import (
    CommandCompleter, InteractiveCommandCompleter, 
    AnalysisQueryCompleter, FileCompleter
)


def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


class CodeAnalysisCLI:
    """Enhanced command-line interface for code analysis with auto-completion"""
    
    def __init__(self):
        self.team_policy = TeamPolicy.load_from_file()
        self.llm_client = OllamaLLMClient()
        self.mcp_server = CodeAnalysisMCPServer(self.team_policy)
        self.agent = CodeAnalysisAgent(self.mcp_server, self.llm_client)
        self.running = True
        
        # LangChain integration setup
        self.use_langchain = self._check_langchain_availability()
        
        if self.use_langchain:
            self._setup_langchain_agents()
        else:
            # Use existing v3 architecture
            self._setup_legacy_agents()
        
        # Enhanced CLI setup
        if ENHANCED_CLI:
            self.console = Console()
            self.session = PromptSession()
            self.style = Style.from_dict({
                'prompt': 'ansiblue bold',
                'suggestion': 'ansigreen',
                'completion-menu.completion': 'ansiblue',
                'completion-menu.completion.current': 'ansigreen',
            })
            self.commands = [
                "analyze", "compliance", "quality", "policy", "history", "help", "exit"
            ]
            self.interactive_completer = InteractiveCommandCompleter()
    
    def _check_langchain_availability(self) -> bool:
        """Check if LangChain is available and properly configured"""
        return LANGCHAIN_AVAILABLE
    
    def _setup_langchain_agents(self):
        """Setup LangChain multi-agent system"""
        try:
            from langchain.tools import create_file_tools, create_quality_tools, create_policy_tools
            from langchain.agents import MultiAgentCoordinator
            
            # Create tools
            file_tools = create_file_tools(self.mcp_server)
            quality_tools = create_quality_tools(self.mcp_server)
            policy_tools = create_policy_tools(self.mcp_server)
            all_tools = file_tools + quality_tools + policy_tools
            
            # Create coordinator
            self.coordinator = MultiAgentCoordinator(self.llm_client, all_tools)
            print_success("LangChain multi-agent system initialized")
        except Exception as e:
            print_warning(f"LangChain setup failed: {e}")
            self.use_langchain = False
            self._setup_legacy_agents()
    
    def _setup_legacy_agents(self):
        """Setup legacy v3 agents"""
        # This is already done in __init__, but we can add any legacy-specific setup here
        pass
    
    def analyze_file_langchain(self, filepath: str, query: str):
        """Analyze file using LangChain multi-agent system"""
        if not self.use_langchain:
            return self.agent.run(query, filepath)  # Fallback to v3
        
        try:
            # Use LangChain coordinator
            result = self.coordinator.comprehensive_analysis(filepath)
            return self._format_langchain_result(result)
        except Exception as e:
            print_warning(f"LangChain analysis failed: {e}")
            return self.agent.run(query, filepath)  # Fallback to v3
    
    def _format_langchain_result(self, result: dict) -> str:
        """Format LangChain result for display"""
        output = "🤖 LangChain Multi-Agent Analysis Results\n"
        output += "=" * 50 + "\n\n"
        
        # Security analysis
        if "security" in result:
            output += "🔒 Security Analysis:\n"
            if "error" in result["security"]:
                output += f"Error: {result['security']['error']}\n"
            else:
                output += str(result["security"].get("output", "No security analysis available"))
            output += "\n\n"
        
        # Quality analysis
        if "quality" in result:
            output += "📊 Quality Analysis:\n"
            if "error" in result["quality"]:
                output += f"Error: {result['quality']['error']}\n"
            else:
                output += str(result["quality"].get("output", "No quality analysis available"))
            output += "\n\n"
        
        # Synthesis
        if "synthesis" in result:
            output += "🧠 Synthesis:\n"
            if "error" in result["synthesis"]:
                output += f"Error: {result['synthesis']['error']}\n"
            else:
                output += str(result["synthesis"].get("output", "No synthesis available"))
        
        return output
    
    def enhanced_input(self, message: str, completer=None):
        """Enhanced input with auto-completion (no default values)"""
        if ENHANCED_CLI and completer:
            return prompt(
                message,
                completer=completer,
                style=self.style
            )
        else:
            return input(message).strip()
    
    def print_header(self):
        print_header("🚀 Code Analysis Tool (Self-Hosted with Ollama)")
        if ENHANCED_CLI:
            colored_print("✨ Enhanced CLI with auto-completion", Colors.HIGHLIGHT)
            colored_print("💡 Type '/' to see interactive commands", Colors.INFO)
    
    def print_menu(self):
        colored_print("\n📋 Options:", Colors.HEADER)
        colored_print("  1. Analyze code file", Colors.INFO)
        colored_print("  2. Check policy compliance", Colors.INFO)
        colored_print("  3. Run code quality check", Colors.INFO)
        colored_print("  4. View team policy", Colors.INFO)
        colored_print("  5. Edit team policy", Colors.INFO)
        colored_print("  6. View conversation history", Colors.INFO)
        colored_print("  7. Toggle streaming", Colors.INFO)
        colored_print("  8. Exit", Colors.INFO)
        print()
    
    def refresh_display(self):
        """Clear screen and show the main interface"""
        clear_screen()
        self.print_header()
        
        # Show status information
        if not self.llm_client.available:
            print_warning("Ollama not detected. Make sure it's running on http://localhost:11434")
            colored_print("   Download from: https://ollama.ai", Colors.MUTED)
        else:
            streaming_status = "enabled" if self.llm_client.enable_streaming else "disabled"
            print_success(f"Ollama available (model: {self.llm_client.model}, streaming: {streaming_status})")
            if self.llm_client.installed_models:
                print_info(f"Available models: {', '.join(self.llm_client.installed_models)}")
        
        print_success("Team policy loaded from config/team-policy.json")
        
        # Show LangChain status
        if self.use_langchain:
            print_success("LangChain multi-agent system available")
        else:
            print_info("Using legacy v3 architecture (LangChain not available)")
        
        print_separator()
    
    def analyze_file(self):
        print_header("📁 File Analysis")
        
        # Enhanced file path input with auto-completion
        if ENHANCED_CLI:
            filepath = self.enhanced_input(
                "📁 Enter file path: ",
                completer=FileCompleter()
            )
            colored_print("\n💡 Interactive Commands Available:", Colors.HIGHLIGHT)
            colored_print("   Type '/' to see available analysis types", Colors.INFO)
            query = self.enhanced_input(
                "🔍 What would you like to analyze? (or type '/' for options): ",
                completer=self.interactive_completer
            )
        else:
            filepath = input("📁 Enter file path: ").strip()
            query = input("🔍 What would you like to analyze? ").strip()
        
        if filepath and query:
            # Handle slash commands
            if query.startswith('/'):
                self.handle_slash_command(query, filepath)
            else:
                # Use LangChain if available, otherwise fallback to v3
                if self.use_langchain:
                    response = self.analyze_file_langchain(filepath, query)
                    print_header("🤖 LangChain Multi-Agent Analysis Result")
                else:
                    response = self.agent.run(query, filepath)
                    print_header("📊 Analysis Result")
                
                if ENHANCED_CLI:
                    # Enhanced display with detailed formatting
                    self.display_detailed_analysis(response, filepath)
                else:
                    print(response)
                input("\nPress Enter to continue...")
        else:
            print_error("Both file path and analysis query are required")
            input("Press Enter to continue...")
    
    def handle_slash_command(self, command: str, filepath: str):
        """Handle interactive slash commands"""
        cmd = command[1:].strip().lower()
        
        if cmd == "":
            # Show all available commands
            self.show_available_commands(filepath)
        elif cmd in self.interactive_completer.commands:
            # Execute specific command
            cmd_info = self.interactive_completer.commands[cmd]
            print_info(f"Running {cmd} analysis: {cmd_info['description']}")
            response = self.agent.run(f"{cmd} analysis", filepath)
            print_header(f"📊 {cmd.title()} Analysis Results")
            if ENHANCED_CLI:
                self.display_detailed_analysis(response, filepath)
            else:
                print(response)
            input("\nPress Enter to continue...")
        else:
            print_error(f"Unknown command: {cmd}")
            print_info("Type '/' to see available commands")
            input("Press Enter to continue...")
    
    def show_available_commands(self, filepath: str):
        """Show all available interactive commands"""
        print_header("🎯 Available Analysis Commands")
        
        if ENHANCED_CLI:
            table = Table(title="Interactive Commands", show_header=True, header_style="bold magenta")
            table.add_column("Command", style="cyan", no_wrap=True)
            table.add_column("Description", style="white")
            table.add_column("Examples", style="dim")
            
            for cmd, info in self.interactive_completer.commands.items():
                table.add_row(
                    f"/{cmd}",
                    info["description"],
                    ", ".join(info["examples"][:2])
                )
            
            self.console.print(table)
        else:
            for cmd, info in self.interactive_completer.commands.items():
                colored_print(f"  /{cmd}", Colors.CYAN)
                colored_print(f"    {info['description']}", Colors.INFO)
                colored_print(f"    Examples: {', '.join(info['examples'][:2])}", Colors.MUTED)
                print()
        
        colored_print("💡 Type '/command_name' to run a specific analysis", Colors.HIGHLIGHT)
        input("\nPress Enter to continue...")
    
    def check_compliance(self):
        print_header("📋 Policy Compliance Check")
        
        # CODE DUPLICATION: Same file input logic repeated
        if ENHANCED_CLI:
            filepath = self.enhanced_input(
                "📁 Enter file path: ",
                completer=FileCompleter()
            )
        else:
            filepath = input("📁 Enter file path: ").strip()
        
        # MISSING VALIDATION: No validation of filepath format
        if not filepath:
            print_error("File path is required")
            input("Press Enter to continue...")
            return
        
        file_result = self.mcp_server.read_file(filepath)
        
        if not file_result["success"]:
            print_error(f"Error: {file_result['error']}")
            input("Press Enter to continue...")
            return
        
        compliance = self.mcp_server.check_policy_compliance(
            filepath, 
            file_result["content"]
        )
        
        print_header("✅ Policy Compliance Report")
        colored_print(f"File: {filepath}", Colors.INFO)
        
        # OVERLY COMPLEX CONDITIONAL LOGIC
        if compliance['compliant']:
            print_success("Compliant - No issues found!")
        else:
            print_error(f"Issues Found ({len(compliance['issues'])})")
            
            # INCONSISTENT NAMING: Using 'ENHANCED_CLI' here but 'self.console' elsewhere
            if ENHANCED_CLI:
                table = Table(title="Compliance Issues", show_header=True, header_style="bold red")
                table.add_column("Severity", style="red", no_wrap=True)
                table.add_column("Rule", style="cyan")
                table.add_column("Message", style="white")
                
                for issue in compliance["issues"]:
                    # COMPLEX CONDITIONAL: Nested ternary operators
                    severity_color = "red" if issue['severity'] == 'error' else "yellow" if issue['severity'] == 'warning' else "blue"
                    table.add_row(
                        f"[{severity_color}]{issue['severity'].upper()}[/{severity_color}]",
                        issue['rule'],
                        issue['message']
                    )
                
                self.console.print(table)
            else:
                for issue in compliance["issues"]:
                    # CODE DUPLICATION: Similar logic as above but different implementation
                    severity_color = Colors.ERROR if issue['severity'] == 'error' else Colors.WARNING if issue['severity'] == 'warning' else Colors.INFO
                    colored_print(f"  [{issue['severity'].upper()}] {issue['rule']}: {issue['message']}", severity_color)
        
        input("\nPress Enter to continue...")
    
    def check_compliance_duplicate(self):
        """DEAD CODE: Duplicate function that's never called"""
        # This function is never called - dead code
        print_header("📋 Policy Compliance Check")
        
        if ENHANCED_CLI:
            filepath = self.enhanced_input(
                "📁 Enter file path: ",
                completer=FileCompleter()
            )
        else:
            filepath = input("📁 Enter file path: ").strip()
        
        if not filepath:
            print_error("File path is required")
            input("Press Enter to continue...")
            return
    
    def view_policy(self):
        print_header("📋 Current Team Policy")
        policy = self.team_policy.to_dict()
        
        # DEAD CODE: Unreachable code path
        if False:  # This condition is always False - dead code
            print("This will never execute")
            return
        
        if ENHANCED_CLI:
            table = Table(title="Team Policy Settings", show_header=True, header_style="bold cyan")
            table.add_column("Setting", style="cyan", no_wrap=True)
            table.add_column("Value", style="white")
            
            for key, value in policy.items():
                table.add_row(key.replace('_', ' ').title(), str(value))
            
            self.console.print(table)
        else:
            for key, value in policy.items():
                colored_print(f"  {key}: {value}", Colors.INFO)
        
        input("\nPress Enter to continue...")
    
    def edit_policy(self):
        print_header("✏️  Edit Team Policy")
        
        try:
            colored_print(f"Max file lines (current: {self.team_policy.max_file_lines})", Colors.INFO)
            new_value = input("  New value (or Enter to skip): ").strip()
            if new_value:
                self.team_policy.max_file_lines = int(new_value)
            
            colored_print(f"Max function lines (current: {self.team_policy.max_function_lines})", Colors.INFO)
            new_value = input("  New value (or Enter to skip): ").strip()
            if new_value:
                self.team_policy.max_function_lines = int(new_value)
            
            colored_print(f"Naming convention (current: {self.team_policy.naming_convention})", Colors.INFO)
            convention = input("  New value [snake_case/camelCase/PascalCase] (or Enter to skip): ").strip()
            if convention:
                self.team_policy.naming_convention = convention
            
            self.team_policy.save_to_file()
            print_success("Policy updated successfully!")
        except ValueError:
            print_error("Invalid input")
        
        input("Press Enter to continue...")
    
    def view_history(self):
        print_header("📚 Conversation History")
        
        if not self.agent.memory:
            colored_print("No analysis history yet", Colors.MUTED)
        else:
            if ENHANCED_CLI:
                table = Table(title="Analysis History", show_header=True, header_style="bold green")
                table.add_column("#", style="cyan", no_wrap=True)
                table.add_column("Query", style="white")
                table.add_column("Tools Used", style="dim")
                
                for i, entry in enumerate(self.agent.memory, 1):
                    table.add_row(
                        str(i),
                        entry['query'],
                        ", ".join(entry['tools_used'])
                    )
                
                self.console.print(table)
            else:
                for i, entry in enumerate(self.agent.memory, 1):
                    colored_print(f"\n{i}. Query: {entry['query']}", Colors.INFO)
                    colored_print(f"   Tools: {', '.join(entry['tools_used'])}", Colors.MUTED)
        
        input("\nPress Enter to continue...")
    
    def display_detailed_analysis(self, response: str, filepath: str):
        """Display detailed analysis with enhanced formatting"""
        try:
            # Try to parse the response for structured display
            if "File Information:" in response:
                # Extract file info
                lines = response.split('\n')
                file_info_section = []
                in_file_info = False
                
                for line in lines:
                    if "File Information:" in line:
                        in_file_info = True
                        continue
                    elif in_file_info and line.strip() and not line.startswith('-'):
                        break
                    elif in_file_info:
                        file_info_section.append(line)
                
                # Display file information
                if file_info_section:
                    file_panel = Panel(
                        '\n'.join(file_info_section),
                        title="📁 File Information",
                        border_style="blue"
                    )
                    self.console.print(file_panel)
                    print()
            
            # Check if response contains code context blocks
            if "Context:" in response:
                # Enhanced display for responses with code context
                self.display_analysis_with_code_blocks(response)
            else:
                # Standard display
                analysis_panel = Panel(
                    response,
                    title="📊 Analysis Results",
                    border_style="green"
                )
                self.console.print(analysis_panel)
            
        except Exception as e:
            # Fallback to simple display
            self.console.print(Panel(response, title="Analysis Results", border_style="green"))
    
    def display_analysis_with_code_blocks(self, response: str):
        """Display analysis with highlighted code blocks"""
        lines = response.split('\n')
        current_section = []
        in_code_block = False
        
        for line in lines:
            if "Context:" in line:
                # Start of a code context block
                if current_section:
                    # Display previous section
                    section_text = '\n'.join(current_section)
                    if "Issues:" in section_text or "Summary:" in section_text:
                        self.console.print(Panel(section_text, title="📋 Analysis Details", border_style="yellow"))
                    else:
                        self.console.print(section_text)
                    current_section = []
                
                # Display code context in a special format
                self.console.print("\n[bold cyan]Code Context:[/bold cyan]")
                in_code_block = True
                continue
            elif in_code_block and line.strip() and not line.startswith('  '):
                # End of code block
                if current_section:
                    code_text = '\n'.join(current_section)
                    self.console.print(Panel(code_text, title="💻 Code Snippet", border_style="red"))
                    current_section = []
                in_code_block = False
            
            if in_code_block:
                # Format code lines with syntax highlighting
                if line.strip().startswith('→'):
                    # Highlight the issue line
                    self.console.print(f"[bold red]{line}[/bold red]")
                else:
                    self.console.print(f"[dim]{line}[/dim]")
            else:
                current_section.append(line)
        
        # Display any remaining content
        if current_section:
            section_text = '\n'.join(current_section)
            if section_text.strip():
                self.console.print(Panel(section_text, title="📊 Analysis Results", border_style="green"))
    
    def run_quality_check(self):
        """Run code quality check"""
        print_header("🔍 Code Quality Check")
        
        # CODE DUPLICATION: Same file input pattern repeated again
        if ENHANCED_CLI:
            filepath = self.enhanced_input(
                "📁 Enter file path: ",
                completer=FileCompleter()
            )
        else:
            filepath = input("📁 Enter file path: ").strip()
        
        # MISSING VALIDATION: No check if file exists before processing
        if not filepath:
            print_error("File path is required")
            input("Press Enter to continue...")
            return
        
        query = "Run code quality check and linting"
        response = self.agent.run(query, filepath)
        print_header("📊 Quality Check Result")
        
        # OVERLY COMPLEX CONDITIONAL: Could be simplified
        if ENHANCED_CLI:
            self.display_detailed_analysis(response, filepath)
        else:
            print(response)
        
        input("\nPress Enter to continue...")
    
    def runQualityCheck(self):
        """INCONSISTENT NAMING: camelCase instead of snake_case"""
        # Inconsistent naming convention - should be run_quality_check
        self.run_quality_check()
    
    def toggle_streaming(self):
        """Toggle streaming on/off"""
        print_header("🔄 Toggle Streaming")
        
        current_status = "enabled" if self.llm_client.enable_streaming else "disabled"
        colored_print(f"Current streaming status: {current_status}", Colors.INFO)
        
        new_status = self.llm_client.toggle_streaming()
        status_text = "enabled" if new_status else "disabled"
        
        if new_status:
            print_success(f"Streaming {status_text}! Responses will now stream in real-time.")
        else:
            print_info(f"Streaming {status_text}! Responses will be generated all at once.")
        
        input("\nPress Enter to continue...")
    
    def run(self):
        """Main CLI loop with refreshing menu"""
        # Initial setup
        self.refresh_display()
        
        while self.running:
            self.print_menu()
            choice = input("👉 Select option (1-8): ").strip()
            
            if choice == "1":
                self.analyze_file()
                self.refresh_display()
            elif choice == "2":
                self.check_compliance()
                self.refresh_display()
            elif choice == "3":
                self.run_quality_check()
                self.refresh_display()
            elif choice == "4":
                self.view_policy()
                self.refresh_display()
            elif choice == "5":
                self.edit_policy()
                self.refresh_display()
            elif choice == "6":
                self.view_history()
                self.refresh_display()
            elif choice == "7":
                self.toggle_streaming()
                self.refresh_display()
            elif choice == "8":
                colored_print("\n👋 Goodbye!", Colors.HIGHLIGHT)
                self.running = False
            else:
                print_error("Invalid option. Please select 1-8.")
                input("Press Enter to continue...")
                self.refresh_display()
